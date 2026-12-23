from rest_framework import serializers

from .models import (
    CommissionAgreement,
    Contact,
    Opportunity,
    OpportunityInteraction,
    OpportunityStatusHistory,
    Reminder,
    ReservationDeposit,
)
from .services import (
    LOSS_REASONS,
    MAX_ADMIN_REASON_LENGTH,
    MAX_LOSS_NOTES_LENGTH,
    MAX_RESERVATION_REFERENCE_LENGTH,
    accepts_interactions,
    accepts_transaction_documents,
    advance_blocker,
    assignable_agents,
    can_register_reservation,
    closing_actions,
    closing_documents_status,
    eligible_properties,
    is_admin,
    is_frozen,
    lost_blocker,
    next_status,
    operation_of,
)


def user_display_name(user):
    return user.get_full_name() or user.username or user.email


class ContactSummarySerializer(serializers.ModelSerializer):
    class Meta:
        model = Contact
        fields = ['id', 'full_name', 'phone', 'email']
        read_only_fields = fields


class OpportunitySerializer(serializers.ModelSerializer):
    '''Lectura de la cartera (HU-34, I-06). Todos los campos son de solo lectura.'''
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    origin_channel_display = serializers.CharField(source='get_origin_channel_display', read_only=True)
    contact = ContactSummarySerializer(read_only=True)
    property = serializers.SerializerMethodField()
    assigned_agent = serializers.SerializerMethodField()

    class Meta:
        model = Opportunity
        fields = [
            'id', 'status', 'status_display', 'origin_channel', 'origin_channel_display',
            'contact', 'property', 'assigned_agent', 'last_activity_at', 'created_at',
        ]
        read_only_fields = fields

    def get_property(self, obj):
        return {
            'id': obj.property_id,
            'title': obj.property.title,
            'sector': obj.property.location,
            'property_type': obj.property.property_type,
        }

    def get_assigned_agent(self, obj):
        return {'id': obj.assigned_agent_id, 'name': user_display_name(obj.assigned_agent)}


class OpportunityOpenSerializer(serializers.Serializer):
    '''Entrada de la apertura manual (HU-27, I-07). Las reglas de negocio estan en el servicio.'''
    full_name = serializers.CharField(max_length=150)
    phone = serializers.CharField(max_length=32)
    email = serializers.EmailField(required=False, allow_blank=True, default='')
    privacy_accepted = serializers.BooleanField(default=False)
    # Solo propiedades y asesores elegibles: un id ajeno o inexistente da el mismo error (DT-67).
    property = serializers.PrimaryKeyRelatedField(
        queryset=eligible_properties(),
        error_messages={'does_not_exist': 'Elija una propiedad disponible.'},
    )
    assigned_agent = serializers.PrimaryKeyRelatedField(
        queryset=assignable_agents(), required=False, allow_null=True, default=None,
        error_messages={'does_not_exist': 'El responsable debe ser un asesor activo.'},
    )


class EligiblePropertySerializer(serializers.Serializer):
    '''
    Propiedades para el selector de I-07: solo los datos publicos del catalogo (titulo, sector,
    tipo, precio y foto), nunca el asesor ni datos internos (DS-28, DT-39, SEC-03). El sector es
    `location` hasta que exista Property.zone (N-03).
    '''
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(read_only=True)
    sector = serializers.CharField(source='location', read_only=True)
    property_type = serializers.CharField(read_only=True)
    property_type_display = serializers.CharField(source='get_property_type_display', read_only=True)
    price = serializers.DecimalField(max_digits=12, decimal_places=2, read_only=True)
    photo = serializers.SerializerMethodField()

    def get_photo(self, obj):
        image = next(iter(obj.images.all()), None)
        if image is None or not image.image:
            return None
        request = self.context.get('request')
        return request.build_absolute_uri(image.image.url) if request else image.image.url


class WebInterestSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''
    Entrada de HU-16 y HU-13 (P-07). Solo forma: las reglas (celular DS-28, LOPDP, correo, largo del
    mensaje) las aplica services.validate_web_interest().
    '''
    full_name = serializers.CharField(required=False, allow_blank=True, max_length=300)
    phone = serializers.CharField(required=False, allow_blank=True, max_length=40)
    email = serializers.CharField(required=False, allow_blank=True, max_length=254)
    email_opt_in = serializers.BooleanField(required=False, default=False)
    message = serializers.CharField(required=False, allow_blank=True, max_length=2000)
    privacy_accepted = serializers.BooleanField(required=False, default=False)
    # HU-13 (DS-59): casilla "Avisame por correo si se libera"; solo cuenta con el inmueble
    # Reservado.
    release_notice = serializers.BooleanField(required=False, default=False)


def user_summary(user):
    return {'id': user.pk, 'name': user_display_name(user)} if user else None


class StatusHistorySerializer(serializers.ModelSerializer):
    '''Historial de estados de I-06A. changed_by es null en los cambios del sistema o del portal.'''
    previous_status_display = serializers.SerializerMethodField()
    new_status_display = serializers.CharField(source='get_new_status_display', read_only=True)
    changed_by = serializers.SerializerMethodField()

    class Meta:
        model = OpportunityStatusHistory
        fields = ['id', 'previous_status', 'previous_status_display', 'new_status',
                  'new_status_display', 'changed_by', 'reason', 'created_at']
        read_only_fields = fields

    def get_previous_status_display(self, obj):
        return obj.get_previous_status_display() if obj.previous_status else ''

    def get_changed_by(self, obj):
        return user_summary(obj.changed_by)


class InteractionSerializer(serializers.ModelSerializer):
    '''Interacciones de I-06A (HU-30). author es null en las de tipo SISTEMA.'''
    interaction_type_display = serializers.CharField(source='get_interaction_type_display',
                                                     read_only=True)
    author = serializers.SerializerMethodField()

    class Meta:
        model = OpportunityInteraction
        fields = ['id', 'interaction_type', 'interaction_type_display', 'notes', 'offered_price',
                  'visit', 'author', 'created_at']
        read_only_fields = fields

    def get_author(self, obj):
        return user_summary(obj.author)


def document_summary(document):
    '''
    HU-33 (DS-52): un documento, solo datos. Sin archivo, sin nombre original y sin enlace: la
    descarga sigue en el expediente o en la seccion de documentos de la transaccion (RF-10).
    HU-36 (DS-53): scope dice si es del expediente de la propiedad o de la transaccion.
    HU-37 (DS-57, H5): tambien la vigencia (dia de Ecuador), el motivo del rechazo y quien y
    cuando lo decidio, para que el asesor sepa que reemplazar.
    '''
    datetime_field = serializers.DateTimeField()
    return {
        'id': str(document.pk),
        'scope': 'opportunity' if document.opportunity_id else 'property',
        'doc_type': document.doc_type,
        'doc_type_display': document.get_doc_type_display(),
        'version': document.version,
        'is_current_version': document.is_current_version,
        'validation_status': document.validation_status,
        'validation_status_display': document.get_validation_status_display(),
        'rejection_reason': document.rejection_reason,
        'issue_date': document.issue_date.isoformat(),
        'expiration_date': document.expiration_date.isoformat(),
        'is_expired': document.is_expired,
        'is_expiring_soon': document.is_expiring_soon,
        'days_to_expiration': document.days_to_expiration,
        'validated_by': user_summary(document.validated_by),
        'validated_at': (datetime_field.to_representation(document.validated_at)
                         if document.validated_at else None),
        'uploaded_by': user_summary(document.uploaded_by),
        'created_at': datetime_field.to_representation(document.created_at),
    }


class OpportunityDetailSerializer(OpportunitySerializer):
    '''
    Detalle de la oportunidad (I-06A, HU-29 y HU-30): datos de la cartera mas el precio final
    acordado, el siguiente estado permitido, el historial, las interacciones y las visitas.
    HU-33 (DS-52): tambien los documentos de la propiedad (todas las versiones, en orden de
    carga). HU-36 (DS-53, cierra DT-31): mas los de la transaccion (Document.opportunity).
    HU-35 (DS-53): el abono vigente, si la oportunidad esta congelada y que acciones admite.
    Lote 8 (DS-54): `closing` (captador, precio confirmado, acuerdo de comision vigente y
    acciones del admin) solo se envia al admin, con context={'request': request}; al asesor le
    llega null. El historial del cierre lo ven los dos.
    Lote 9 (DS-57): `closing_documents` (los 5 documentos de la venta y que falta, para los dos
    roles) y `can_validate_documents` (solo el admin ve los botones de aprobar y rechazar).
    HU-13 y HU-14 (DS-59): `release_notice_email` (correo para el aviso de disponibilidad o "")
    y `release_notified_at` (cuando salio): el asesor ve a quien llamar (D5).
    '''
    next_status = serializers.SerializerMethodField()
    next_status_display = serializers.SerializerMethodField()
    advance_blocked_reason = serializers.SerializerMethodField()
    accepts_interactions = serializers.SerializerMethodField()
    status_history = StatusHistorySerializer(many=True, read_only=True)
    interactions = InteractionSerializer(many=True, read_only=True)
    visits = serializers.SerializerMethodField()
    documents = serializers.SerializerMethodField()
    can_mark_lost = serializers.SerializerMethodField()
    mark_lost_blocked_reason = serializers.SerializerMethodField()
    is_frozen = serializers.SerializerMethodField()
    property_status = serializers.CharField(source='property.status', read_only=True)
    reservation = serializers.SerializerMethodField()
    can_register_reservation = serializers.SerializerMethodField()
    accepts_transaction_documents = serializers.SerializerMethodField()
    closing = serializers.SerializerMethodField()
    closing_documents = serializers.SerializerMethodField()
    can_validate_documents = serializers.SerializerMethodField()

    class Meta(OpportunitySerializer.Meta):
        fields = OpportunitySerializer.Meta.fields + [
            'agreed_final_price', 'next_status', 'next_status_display', 'advance_blocked_reason',
            'accepts_interactions', 'status_history', 'interactions', 'visits', 'documents',
            'can_mark_lost', 'mark_lost_blocked_reason', 'loss_or_reversion_reason',
            'is_frozen', 'property_status', 'reservation', 'can_register_reservation',
            'accepts_transaction_documents', 'closed_at', 'closing', 'closing_documents',
            'can_validate_documents', 'release_notice_email', 'release_notified_at',
        ]
        read_only_fields = fields

    def get_closing_documents(self, obj):
        return closing_documents_status(obj)

    def get_can_validate_documents(self, obj):
        request = self.context.get('request')
        return request is not None and is_admin(request.user)

    def get_closing(self, obj):
        request = self.context.get('request')
        if request is None or not is_admin(request.user):
            return None
        listing_agent = obj.property.agent
        agreement = obj.commission_agreements.order_by('-created_at', '-id').first()
        return {
            'operation': operation_of(obj.property),
            'listing_agent': ({'id': listing_agent.pk, 'name': user_display_name(listing_agent),
                               'is_active': listing_agent.is_active}
                              if listing_agent else None),
            'is_co_brokerage': (listing_agent is not None
                                and listing_agent.pk != obj.assigned_agent_id),
            'admin_confirmed_price': (str(obj.admin_confirmed_price)
                                      if obj.admin_confirmed_price is not None else None),
            'price_adjustment_reason': obj.price_adjustment_reason,
            'commission_agreement': (CommissionAgreementSerializer(agreement).data
                                     if agreement else None),
            **closing_actions(obj),
        }

    def get_documents(self, obj):
        documents = sorted(list(obj.property.documents.all()) + list(obj.documents.all()),
                           key=lambda doc: (doc.created_at, doc.version))
        return [document_summary(document) for document in documents]

    def get_is_frozen(self, obj):
        return is_frozen(obj)

    def get_reservation(self, obj):
        deposit = next((d for d in obj.reservation_deposits.all() if d.is_current), None)
        return ReservationDepositSerializer(deposit).data if deposit else None

    def get_can_register_reservation(self, obj):
        return can_register_reservation(obj)

    def get_accepts_transaction_documents(self, obj):
        return accepts_transaction_documents(obj)

    def get_mark_lost_blocked_reason(self, obj):
        return lost_blocker(obj) if obj.is_active else ''

    def get_next_status(self, obj):
        return next_status(obj)

    def get_advance_blocked_reason(self, obj):
        # Mismo criterio que la API (advance_status): el boton se deshabilita con este texto.
        return advance_blocker(obj) if next_status(obj) else ''

    def get_accepts_interactions(self, obj):
        return accepts_interactions(obj)

    def get_can_mark_lost(self, obj):
        # HU-31 (DS-52): desde cualquier estado activo, salvo con reserva (DS-53, DT-158).
        return obj.is_active and not lost_blocker(obj)

    def get_next_status_display(self, obj):
        target = next_status(obj)
        return Opportunity.Status(target).label if target else ''

    def get_visits(self, obj):
        return [
            {'id': visit.pk, 'scheduled_start': visit.scheduled_start,
             'scheduled_end': visit.scheduled_end, 'status': visit.status,
             'status_display': visit.get_status_display()}
            for visit in obj.visits.all()
        ]


class StatusChangeSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Entrada de HU-29. Las reglas de la secuencia las aplica services.advance_status().'''
    status = serializers.ChoiceField(choices=Opportunity.Status.choices)
    agreed_final_price = serializers.DecimalField(
        max_digits=12, decimal_places=2, required=False, allow_null=True, default=None,
    )


class ReservationDepositSerializer(serializers.ModelSerializer):
    '''Abono de reserva en I-06A (HU-35). Solo lectura: el abono es inmutable.'''
    method_display = serializers.CharField(source='get_method_display', read_only=True)
    registered_by = serializers.SerializerMethodField()

    class Meta:
        model = ReservationDeposit
        fields = ['id', 'amount', 'paid_on', 'method', 'method_display', 'reference',
                  'registered_by', 'created_at']
        read_only_fields = fields

    def get_registered_by(self, obj):
        return user_summary(obj.registered_by)


class ReservationCreateSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Entrada de HU-35. Las reglas las aplica services.register_reservation().'''
    amount = serializers.DecimalField(max_digits=12, decimal_places=2)
    paid_on = serializers.DateField()
    method = serializers.ChoiceField(
        choices=ReservationDeposit.Method.choices,
        error_messages={'invalid_choice': 'Elige el método del abono.'},
    )
    reference = serializers.CharField(required=False, allow_blank=True, default='',
                                      max_length=MAX_RESERVATION_REFERENCE_LENGTH,
                                      trim_whitespace=True)


class MarkLostSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Entrada de HU-31. Las reglas las aplica services.mark_lost().'''
    loss_reason = serializers.ChoiceField(
        choices=list(LOSS_REASONS.items()),
        error_messages={'invalid_choice': 'Elige el motivo de la pérdida.'},
    )
    notes = serializers.CharField(required=False, allow_blank=True, default='',
                                  max_length=MAX_LOSS_NOTES_LENGTH, trim_whitespace=True)


class InteractionCreateSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Entrada de HU-30. Las reglas las aplican services.add_interaction() y el modelo.'''
    interaction_type = serializers.ChoiceField(choices=OpportunityInteraction.Type.choices)
    notes = serializers.CharField(allow_blank=True, max_length=2000, trim_whitespace=True)
    offered_price = serializers.DecimalField(
        max_digits=12, decimal_places=2, required=False, allow_null=True, default=None,
    )
    visit = serializers.IntegerField(required=False, allow_null=True, default=None)


class AgentOptionSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.SerializerMethodField()

    def get_name(self, obj):
        return user_display_name(obj)


class CommissionAgreementSerializer(serializers.ModelSerializer):
    '''Acuerdo de comision en I-06A (HU-41). Solo lectura: el acuerdo es inmutable.'''
    listing_agent = serializers.SerializerMethodField()
    opportunity_agent = serializers.SerializerMethodField()
    registered_by = serializers.SerializerMethodField()

    class Meta:
        model = CommissionAgreement
        fields = ['id', 'listing_agent', 'opportunity_agent', 'base_price', 'commission_percent',
                  'listing_agent_percent', 'commission_amount', 'listing_agent_amount',
                  'opportunity_agent_amount', 'notes', 'registered_by', 'created_at']
        read_only_fields = fields

    def get_listing_agent(self, obj):
        return user_summary(obj.listing_agent)

    def get_opportunity_agent(self, obj):
        return user_summary(obj.opportunity_agent)

    def get_registered_by(self, obj):
        return user_summary(obj.registered_by)


class ConfirmClosingSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Entrada de HU-40 (confirmar cierre). Las reglas las aplica services.confirm_closing().'''
    confirmed_price = serializers.DecimalField(max_digits=12, decimal_places=2)
    correction_reason = serializers.CharField(required=False, allow_blank=True, default='',
                                              max_length=MAX_ADMIN_REASON_LENGTH,
                                              trim_whitespace=True)


class CommissionCreateSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Entrada de HU-41. Las reglas las aplica services.register_commission().'''
    commission_percent = serializers.DecimalField(max_digits=5, decimal_places=2)
    listing_agent_percent = serializers.DecimalField(max_digits=5, decimal_places=2)
    notes = serializers.CharField(required=False, allow_blank=True, default='',
                                  max_length=MAX_ADMIN_REASON_LENGTH, trim_whitespace=True)


class AdminReasonSerializer(serializers.Serializer):  # pylint: disable=abstract-method
    '''Motivo obligatorio de la devolucion, la reversion y la reapertura (DS-54).'''
    reason = serializers.CharField(max_length=MAX_ADMIN_REASON_LENGTH, trim_whitespace=True,
                                   error_messages={'blank': 'Indica el motivo.',
                                                   'required': 'Indica el motivo.'})


class ReminderSerializer(serializers.ModelSerializer):
    """Recordatorio (HU-32, DS-58): tipo en palabras y la oportunidad para enlazarla."""

    reminder_type_display = serializers.CharField(source='get_reminder_type_display',
                                                  read_only=True)
    agent = serializers.SerializerMethodField()
    attended_by = serializers.SerializerMethodField()
    opportunity = serializers.SerializerMethodField()

    class Meta:
        model = Reminder
        fields = (
            'id', 'reminder_type', 'reminder_type_display', 'message', 'agent', 'is_attended',
            'attended_at', 'attended_by', 'created_at', 'opportunity',
        )
        read_only_fields = fields

    def get_agent(self, obj):
        return user_display_name(obj.agent)

    def get_attended_by(self, obj):
        return user_display_name(obj.attended_by) if obj.attended_by else None

    def get_opportunity(self, obj):
        opportunity = obj.opportunity
        return {
            'id': opportunity.pk,
            'contact_name': opportunity.contact.full_name,
            'property_title': opportunity.property.title,
            'status': opportunity.status,
            'status_display': opportunity.get_status_display(),
        }
