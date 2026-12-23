from decimal import Decimal

from django.core.exceptions import ValidationError as DjangoValidationError
from rest_framework import serializers

from apps.documents.serializers import user_can_access_property
from apps.users.models import Property
from .engine import round_to_hundreds
from .models import Appraisal


def format_property_code(property_id: int) -> str:
    '''Codigo comercial de inmueble acordado (Contexto Maestro §9): INM-0001.'''
    return f'INM-{int(property_id):04d}'


def user_display_name(user) -> str:
    return f'{user.first_name} {user.last_name}'.strip() or user.username or user.email


def to_drf_error(error):
    return serializers.ValidationError(
        error.message_dict if hasattr(error, 'error_dict') else error.messages
    )


class AppraisalSerializer(serializers.ModelSerializer):
    '''Lectura del avaluo. Todos los campos son de solo lectura.'''
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    confidence_level_display = serializers.CharField(source='get_confidence_level_display', read_only=True)
    agent_name = serializers.SerializerMethodField()
    # Se guarda exacto; la interfaz lo muestra redondeado a cientos (DS-21, ajuste de Pablo).
    suggested_value_display = serializers.SerializerMethodField()
    engine_parameters_version = serializers.IntegerField(
        source='engine_parameters.version', read_only=True, allow_null=True, default=None,
    )
    # DT-80 (b): los avaluos anteriores al cambio guardan solo el id del comparable. Se leen el
    # titulo y la ubicacion actuales, sin reescribir el snapshot (es inmutable).
    comparables_current_info = serializers.SerializerMethodField()

    class Meta:
        model = Appraisal
        fields = [
            'id', 'folio', 'property', 'agent', 'agent_name', 'status', 'status_display',
            'suggested_value', 'suggested_value_display', 'confidence_level',
            'confidence_level_display', 'is_manual_fallback', 'engine_parameters_version',
            'comparables_snapshot', 'comparables_current_info', 'ai_draft_justification',
            'calibrated_value', 'final_justification',
            'difference_amount', 'difference_percentage',
            'created_at', 'approved_at',
        ]
        read_only_fields = fields

    def get_agent_name(self, obj):
        return user_display_name(obj.agent)

    def get_comparables_current_info(self, obj):
        snapshot = obj.comparables_snapshot
        if not isinstance(snapshot, dict):
            return []
        missing = [row['id'] for row in snapshot.get('comparables', []) if 'title' not in row]
        if not missing:
            return []
        return list(Property.objects.filter(pk__in=missing)
                    .order_by('pk').values('id', 'title', 'location'))

    def get_suggested_value_display(self, obj):
        if obj.suggested_value is None:
            return None
        return f'{round_to_hundreds(obj.suggested_value):.2f}'


class AppraisalCreateSerializer(serializers.Serializer):
    '''
    HU-08: inicia un avaluo en borrador para una propiedad propia.
    Sin "comparables" es un registro manual; con la lista confirmada en I-11 (HU-04)
    calcula el motor (HU-06). El servidor vuelve a validar cada comparable.
    '''
    property = serializers.PrimaryKeyRelatedField(queryset=Property.objects.all())
    # El maximo de 5 (HU-04) lo aplica el motor con su propio mensaje.
    comparables = serializers.PrimaryKeyRelatedField(
        queryset=Property.objects.all(), many=True, required=False,
    )

    def validate_property(self, property_obj):
        if not user_can_access_property(self.context['request'].user, property_obj):
            raise serializers.ValidationError('No tienes permiso sobre esta propiedad.')
        return property_obj

    def create(self, validated_data):
        try:
            return Appraisal.create_draft(agent=self.context['request'].user, **validated_data)
        except DjangoValidationError as error:
            raise to_drf_error(error)

    def to_representation(self, instance):
        return AppraisalSerializer(instance, context=self.context).data


class AppraisalCalibrateSerializer(serializers.Serializer):
    '''Calibracion HITL (PATCH). Solo sobre un borrador.'''
    calibrated_value = serializers.DecimalField(
        max_digits=12, decimal_places=2, min_value=Decimal('0.01'), required=False,
    )
    final_justification = serializers.CharField(required=False, allow_blank=False, trim_whitespace=True)

    def validate(self, attrs):
        if not attrs:
            raise serializers.ValidationError('Indique calibrated_value o final_justification.')
        return attrs

    def update(self, instance, validated_data):
        try:
            return instance.calibrate(**validated_data)
        except DjangoValidationError as error:
            raise to_drf_error(error)

    def to_representation(self, instance):
        return AppraisalSerializer(instance, context=self.context).data


def get_theta_version(appraisal):
    if appraisal.engine_parameters_id and appraisal.engine_parameters is not None:
        return appraisal.engine_parameters.version
    snapshot = appraisal.comparables_snapshot
    if isinstance(snapshot, dict) and snapshot.get('parameters_version') is not None:
        return snapshot['parameters_version']
    return None


class AppraisalHistoryFilterSerializer(serializers.Serializer):
    '''
    HU-50 (A-05, RF-11): validacion estricta de filtros combinables para historial y CSV.
    Devuelve HTTP 400 ante tipos, opciones o rangos de fechas invalidos.
    '''
    FILTER_KEYS = (
        'agent',
        'property_type',
        'confidence_level',
        'origin',
        'date_from',
        'date_to',
    )
    ORIGIN_CHOICES = (
        ('motor', 'Motor paramétrico'),
        ('manual', 'Registro manual'),
    )

    agent = serializers.IntegerField(min_value=1, required=False)
    property_type = serializers.ChoiceField(choices=Property.PROPERTY_TYPES, required=False)
    confidence_level = serializers.ChoiceField(
        choices=Appraisal.ConfidenceLevel.choices,
        required=False,
    )
    origin = serializers.ChoiceField(choices=ORIGIN_CHOICES, required=False)
    date_from = serializers.DateField(required=False)
    date_to = serializers.DateField(required=False)

    def validate(self, attrs):
        date_from = attrs.get('date_from')
        date_to = attrs.get('date_to')
        if date_from and date_to and date_from > date_to:
            raise serializers.ValidationError({
                'date_to': 'La fecha final no puede ser anterior a la fecha inicial.',
            })
        return attrs


class AppraisalHistoryItemSerializer(serializers.ModelSerializer):
    '''
    HU-50 (A-05, RF-11): fila de solo lectura del historial inmutable de avaluos aprobados.
    '''
    property_code = serializers.SerializerMethodField()
    property_title = serializers.CharField(source='property.title', read_only=True)
    property_type = serializers.CharField(source='property.property_type', read_only=True)
    property_type_display = serializers.CharField(
        source='property.get_property_type_display',
        read_only=True,
    )
    property_location = serializers.CharField(source='property.location', read_only=True)
    agent_name = serializers.SerializerMethodField()
    confidence_level_display = serializers.CharField(
        source='get_confidence_level_display',
        read_only=True,
    )
    suggested_value_display = serializers.SerializerMethodField()
    engine_parameters_version = serializers.SerializerMethodField()

    class Meta:
        model = Appraisal
        fields = [
            'id',
            'folio',
            'property',
            'property_code',
            'property_title',
            'property_type',
            'property_type_display',
            'property_location',
            'agent',
            'agent_name',
            'confidence_level',
            'confidence_level_display',
            'is_manual_fallback',
            'engine_parameters_version',
            'suggested_value',
            'suggested_value_display',
            'calibrated_value',
            'difference_amount',
            'difference_percentage',
            'final_justification',
            'created_at',
            'approved_at',
        ]
        read_only_fields = fields

    def get_property_code(self, obj) -> str:
        return format_property_code(obj.property_id)

    def get_agent_name(self, obj) -> str:
        return user_display_name(obj.agent)

    def get_suggested_value_display(self, obj):
        if obj.suggested_value is None:
            return None
        return f'{round_to_hundreds(obj.suggested_value):.2f}'

    def get_engine_parameters_version(self, obj):
        return get_theta_version(obj)
