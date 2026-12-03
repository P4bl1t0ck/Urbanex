// Contrato de /api/opportunities/ (HU-27, HU-34). Debe coincidir con OpportunitySerializer,
// OpportunityOpenSerializer, EligiblePropertySerializer y AgentOptionSerializer en
// backend/apps/opportunities/serializers.py.

export type OpportunityStatus =
  | "CONTACTO_INICIAL"
  | "LISTA_INTERESADOS"
  | "VISITA_PROGRAMADA"
  | "EN_NEGOCIACION"
  | "RESERVADA"
  | "EVALUACION_DOCUMENTAL"
  | "PENDIENTE_CIERRE"
  | "PENDIENTE_COMISION"
  | "CIERRE"
  | "PERDIDA";

export const OPPORTUNITY_STATUS_LABELS: Record<OpportunityStatus, string> = {
  CONTACTO_INICIAL: "Contacto inicial",
  LISTA_INTERESADOS: "Lista de interesados",
  VISITA_PROGRAMADA: "Visita programada",
  EN_NEGOCIACION: "En negociación",
  RESERVADA: "Reservada",
  EVALUACION_DOCUMENTAL: "Evaluación documental",
  PENDIENTE_CIERRE: "Pendiente de cierre",
  PENDIENTE_COMISION: "Pendiente de comisión",
  CIERRE: "Cierre",
  PERDIDA: "Perdida",
};

export type OriginChannel =
  | "CATALOGO_WEB"
  | "WHATSAPP"
  | "MESSENGER"
  | "CAMPANA"
  | "INTERES_RESERVADA"
  | "MANUAL";

export type ContactSummary = {
  id: number;
  full_name: string;
  phone: string; // Normalizado: +5939XXXXXXXX (DS-28)
  email: string;
};

export type Opportunity = {
  id: number;
  status: OpportunityStatus;
  status_display: string;
  origin_channel: OriginChannel;
  origin_channel_display: string;
  contact: ContactSummary;
  property: { id: number; title: string; sector: string; property_type: string };
  assigned_agent: { id: number; name: string };
  last_activity_at: string; // ISO 8601 (UTC)
  created_at: string; // ISO 8601 (UTC)
};

// Respuesta paginada de GET /api/opportunities/ (PageNumberPagination, 20 por página).
export type OpportunityPage = {
  count: number;
  next: string | null;
  previous: string | null;
  results: Opportunity[];
};

export type OpportunityFilters = {
  assigned_agent?: string;
  property?: string;
  status?: OpportunityStatus | "";
  created_from?: string; // AAAA-MM-DD, hora de Ecuador
  created_to?: string;
};

export type OpportunityOpenPayload = {
  full_name: string;
  phone: string;
  email?: string;
  property: number;
  privacy_accepted: boolean;
  assigned_agent?: number | null; // Solo el admin (DS-28)
};

export type OpportunityOpenResponse = {
  opportunity: Opportunity;
  contact_reused: boolean;
};

// 409 de POST /api/opportunities/: ya hay una oportunidad activa para el contacto y el inmueble.
export type OpportunityConflictBody = {
  detail: string;
  existing_opportunity_id: number | null;
};

// Selector de I-07: solo datos públicos del catálogo (DS-28, DT-39, SEC-03).
export type EligibleProperty = {
  id: number;
  title: string;
  sector: string;
  property_type: string;
  property_type_display: string;
  price: string; // DecimalField llega como string
  photo: string | null;
};

export type AgentOption = {
  id: number;
  name: string;
};

// ---------------------------------------------------------------------------------------------
// Lote 4 (DS-50). Debe coincidir con OpportunityDetailSerializer, StatusHistorySerializer,
// InteractionSerializer, StatusChangeSerializer, InteractionCreateSerializer y las vistas
// PropertyWhatsAppView y PropertyInterestView de backend/apps/opportunities/.
// ---------------------------------------------------------------------------------------------

// HU-15 (P-07): público. null = asesor inactivo o sin celular válido: el botón se oculta.
export type WhatsAppContactResponse = {
  property: number;
  whatsapp_phone: string | null; // Solo dígitos: 5939XXXXXXXX
};

// HU-16 (P-07): público. La respuesta es siempre la misma, exista o no el contacto.
export type WebInterestPayload = {
  full_name: string;
  phone: string;
  email: string;
  email_opt_in: boolean;
  message: string; // Opcional, máximo 1000 caracteres
  privacy_accepted: boolean;
};

export type WebInterestResponse = { detail: string };

export type UserSummary = { id: number; name: string };

export type StatusHistoryEntry = {
  id: number;
  previous_status: OpportunityStatus | "";
  previous_status_display: string;
  new_status: OpportunityStatus;
  new_status_display: string;
  changed_by: UserSummary | null; // null: cambio del sistema o del cliente desde el portal
  reason: string;
  created_at: string;
};

export type InteractionType = "NOTA" | "CONTRAOFERTA" | "SISTEMA";

export type Interaction = {
  id: number;
  interaction_type: InteractionType;
  interaction_type_display: string;
  notes: string;
  offered_price: string | null; // DecimalField llega como string
  visit: number | null;
  author: UserSummary | null; // null en las de tipo SISTEMA
  created_at: string;
};

export type OpportunityVisit = {
  id: number;
  scheduled_start: string;
  scheduled_end: string;
  status: "PROGRAMADA" | "REALIZADA" | "NO_ASISTIDA" | "CANCELADA";
  status_display: string;
};

// HU-33 (DS-52): documento de la línea de tiempo, solo datos (sin archivo ni enlace).
// HU-36 (DS-53, cierra DT-31): scope dice si es del expediente de la propiedad o de la transacción.
export type OpportunityDocument = {
  id: string; // UUID
  scope: "property" | "opportunity";
  doc_type: string;
  doc_type_display: string;
  version: number;
  is_current_version: boolean;
  validation_status: "PENDIENTE" | "APROBADO" | "RECHAZADO";
  validation_status_display: string;
  uploaded_by: UserSummary | null;
  created_at: string;
};

// I-06A: GET /api/opportunities/<id>/
export type OpportunityDetail = Opportunity & {
  agreed_final_price: string | null;
  next_status: OpportunityStatus | null;
  next_status_display: string;
  advance_blocked_reason: string; // "" si la visita requerida ya existe
  accepts_interactions: boolean; // false en CIERRE
  status_history: StatusHistoryEntry[];
  interactions: Interaction[];
  visits: OpportunityVisit[];
  documents: OpportunityDocument[]; // HU-33, en orden de carga
  can_mark_lost: boolean; // HU-31: activo y sin reserva (DS-53, DT-158)
  mark_lost_blocked_reason: string; // DS-53: de Reservada en adelante, "requiere la reversión…"
  loss_or_reversion_reason: string; // HU-31: "Motivo. Observación: ..." o ""
  // Lote 7 (DS-53): HU-35 y HU-36
  is_frozen: boolean; // Inmueble Reservado por otra oportunidad: no avanza ni recibe abono
  property_status: string; // "reservador" = Reservado (errata DT-16)
  reservation: ReservationDeposit | null; // Abono vigente
  can_register_reservation: boolean; // En negociación con el inmueble Disponible
  accepts_transaction_documents: boolean; // Reservada, Evaluación documental o Pendiente de cierre
};

// ---------------------------------------------------------------------------------------------
// Lote 7 (DS-53). Debe coincidir con ReservationDepositSerializer y ReservationCreateSerializer
// (backend/apps/opportunities/serializers.py) y con DocumentSerializer (apps/documents).
// ---------------------------------------------------------------------------------------------

export const RESERVATION_METHODS = [
  { value: "TRANSFERENCIA", label: "Transferencia" },
  { value: "DEPOSITO", label: "Depósito" },
  { value: "EFECTIVO", label: "Efectivo" },
  { value: "CHEQUE", label: "Cheque" },
] as const;

export type ReservationMethod = (typeof RESERVATION_METHODS)[number]["value"];

// HU-35: abono inmutable (no se edita ni se borra).
export type ReservationDeposit = {
  id: number;
  amount: string; // DecimalField llega como string
  paid_on: string; // AAAA-MM-DD
  method: ReservationMethod;
  method_display: string;
  reference: string;
  registered_by: UserSummary | null;
  created_at: string;
};

// HU-35: POST /api/opportunities/<id>/reservation/ -> 201 con el detalle; 409 property_reserved.
export type ReservationPayload = {
  amount: string;
  paid_on: string; // No futura (día de Ecuador)
  method: ReservationMethod;
  reference?: string; // Opcional, hasta 100 caracteres
};

// 409 de la reserva, del avance de una congelada y de las visitas con el inmueble Reservado.
export type PropertyReservedBody = { code: "property_reserved"; detail: string };

// HU-36: tipos de la transacción (TRANSACTION_DOC_TYPES de apps/documents/models.py).
export const TRANSACTION_DOC_TYPES = [
  { value: "ESCRITURA", label: "Escrituras" },
  { value: "GRAVAMENES", label: "Certificado de gravámenes" },
  { value: "PREDIAL", label: "Comprobante predial / tributario" },
  { value: "CEDULA_CATASTRAL", label: "Cédula catastral" },
  { value: "CERT_LABORAL", label: "Certificado laboral" },
  { value: "CERT_BANCARIO", label: "Certificado bancario" },
  { value: "COMPROBANTE_ABONO", label: "Comprobante de abono" },
  { value: "OTRO", label: "Otro" },
] as const;

export type TransactionDocType = (typeof TRANSACTION_DOC_TYPES)[number]["value"];

// HU-36: GET /api/documents/?opportunity=<id>[&all_versions=1] (DocumentSerializer).
export type TransactionDocument = {
  id: string; // UUID
  property: number | null;
  opportunity: number | null;
  doc_type: string;
  doc_type_display: string;
  is_critical: boolean;
  original_filename: string;
  file_size_bytes: number;
  mime_type: string;
  version: number;
  is_current_version: boolean;
  issue_date: string;
  expiration_date: string;
  is_expired: boolean;
  is_expiring_soon: boolean;
  days_to_expiration: number;
  validation_status: "PENDIENTE" | "APROBADO" | "RECHAZADO";
  validation_status_display: string;
  rejection_reason: string;
  uploaded_by: number;
  uploaded_by_name: string;
  validated_by: number | null;
  validated_at: string | null;
  created_at: string;
};

// HU-31 (DS-52): lista cerrada; debe coincidir con LOSS_REASONS de services.py.
export const LOSS_REASONS = [
  { value: "PRECIO", label: "Precio" },
  { value: "OTRA_PROPIEDAD", label: "Eligió otra propiedad" },
  { value: "NO_RESPONDE", label: "No responde" },
  { value: "SIN_FINANCIAMIENTO", label: "Sin financiamiento" },
  { value: "DESISTIO", label: "Desistió" },
  { value: "OTRO", label: "Otro" },
] as const;

export type LossReason = (typeof LOSS_REASONS)[number]["value"];

// HU-31: POST /api/opportunities/<id>/lose/
export type MarkLostPayload = {
  loss_reason: LossReason;
  notes?: string; // Opcional, hasta 1000 caracteres
};

// HU-29: POST /api/opportunities/<id>/status/
export type StatusChangePayload = {
  status: OpportunityStatus;
  agreed_final_price?: string | null; // Solo al pasar a PENDIENTE_CIERRE
};

// HU-30: POST /api/opportunities/<id>/interactions/ (SISTEMA solo lo escribe el backend)
export type InteractionCreatePayload = {
  interaction_type: "NOTA" | "CONTRAOFERTA";
  notes: string;
  offered_price?: string | null; // Obligatorio y > 0 solo en CONTRAOFERTA
  visit?: number | null;
};
