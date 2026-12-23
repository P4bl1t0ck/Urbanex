// Contrato de /api/appraisals/ (HU-04, HU-06, HU-08). Debe coincidir con AppraisalSerializer,
// AppraisalCreateSerializer, AppraisalCalibrateSerializer y la acción candidates/ en
// backend/apps/appraisals/.

import type { PropertyStatus } from "./property";

export type AppraisalStatus = "BORRADOR" | "APROBADO";

export type ConfidenceLevel = "ALTO" | "MEDIO" | "BAJO";

export type Appraisal = {
  id: string; // UUID
  folio: string; // AV-AAAAMMDD-XXXXXX (formato por confirmar, DT-42)
  property: number;
  agent: number;
  agent_name: string;
  status: AppraisalStatus;
  status_display: string;
  // Valor exacto del motor (DS-21); null en los registros manuales (DS-02).
  suggested_value: string | null; // DecimalField llega como string
  // El mismo valor redondeado a cientos: es el que se muestra (ajuste de Pablo, DS-21).
  suggested_value_display: string | null;
  confidence_level: ConfidenceLevel;
  confidence_level_display: string;
  is_manual_fallback: boolean;
  engine_parameters_version: number | null; // Versión de theta usada (HU-08)
  // [] en los avalúos anteriores al motor; objeto con la traza desde DS-21.
  comparables_snapshot: AppraisalSnapshot | [];
  // DT-80 (b): título y ubicación actuales de los comparables de avalúos antiguos, cuyo
  // snapshot solo guarda el id. [] cuando el snapshot ya trae los datos.
  comparables_current_info: ComparableCurrentInfo[];
  ai_draft_justification: string; // Lo llenará HU-07
  calibrated_value: string | null;
  final_justification: string;
  // Solo se calculan al aprobar y si existe suggested_value.
  difference_amount: string | null;
  difference_percentage: string | null;
  created_at: string;
  approved_at: string | null;
};

// comparables_snapshot (apps/appraisals/engine/calculator.py). Los números llegan como texto.
export type SnapshotFactor = { key: string; value: string; detail: string };

export type SnapshotComparable = {
  id: number;
  property_type: string;
  status: string;
  price: string;
  area_m2: string;
  unit_price: string;
  // DT-80 (a): solo en los avalúos nuevos, copiados al calcular.
  title?: string;
  location?: string;
  distance_km?: string;
  // Solo cuando el motor calculó (no en la referencia manual anterior a DS-55).
  factors?: SnapshotFactor[];
  total_factor?: string;
  adjusted_unit_price?: string;
  weight?: string;
  deviation?: string;
  discarded?: boolean;
};

export type AppraisalSnapshot = {
  engine: string;
  parameters_version: number | null;
  comparables: SnapshotComparable[];
  manual_reason?: string;
  weighted_unit_price?: string;
  cv?: string | null; // null con 1 comparable (DS-55)
  // DS-55, solo en los avalúos nuevos: motivo de la confianza y rango orientativo.
  sample_size?: number;
  confidence_reason?: ConfidenceReason;
  range_pct?: string;
  range_low?: string;
  range_high?: string;
};

export type ConfidenceReason = "baja_dispersion" | "alta_dispersion" | "pocos_comparables";

export type ComparableCurrentInfo = { id: number; title: string; location: string };

// GET /api/appraisals/candidates/?property=<id> (HU-04, pantalla I-11)
export type ComparableCandidate = {
  id: number;
  title: string;
  property_type: string;
  status: PropertyStatus;
  location: string;
  price: string;
  area_m2: number;
  unit_price: string;
  distance_km: number;
};

export type CandidatesResponse = {
  property: { id: number; title: string; property_type: string; price: string; area_m2: number; has_coordinates: boolean };
  can_calculate: boolean;
  blocker: string | null;
  notice: string | null; // DS-55: aviso cuando solo hay 1 o 2 candidatos
  parameters_version: number | null;
  min_comparables: number; // mínimo para confianza alta (3)
  min_selectable: number; // mínimo que se puede elegir: 1 si solo hay 1-2 candidatos, si no 3
  max_comparables: number;
  candidates: ComparableCandidate[];
  suggested_ids: number[];
};

// POST /api/appraisals/: sin comparables = registro manual (DS-02); con 1 a 5 calcula el motor
// (1-2 solo si no hay 3 candidatos, DS-55).
export type AppraisalCreatePayload = {
  property: number;
  comparables?: number[];
};

// PATCH /api/appraisals/<id>/ (solo en BORRADOR)
export type AppraisalCalibratePayload = {
  calibrated_value?: string;
  final_justification?: string;
};

// 400 de POST /api/auth/properties/<id>/publish/ (get_missing_publication_requirements).
// Desde DS-56 (2026-12-11) el avalúo aprobado no es requisito: es una alerta (PublicationWarning).
export type MissingRequirementCode = "image" | "brokerage_contract";

export type MissingRequirement = {
  code: MissingRequirementCode;
  message: string;
};

export type PublishErrorResponse = {
  detail: string;
  missing_requirements?: MissingRequirement[];
};

// Alertas que no impiden publicar (get_publication_warnings, DS-56).
export type PublicationWarning = {
  code: "no_approved_appraisal";
  message: string;
};

// 200 de POST /api/auth/properties/<id>/publish/.
export type PublishSuccessResponse = {
  detail: string;
  status: PropertyStatus;
  warnings: PublicationWarning[];
};

// GET /api/auth/properties/<id>/publication-requirements/ (DS-15): misma regla que el 400.
export type PublicationRequirementsResponse = {
  status: PropertyStatus;
  can_publish: boolean;
  missing_requirements: MissingRequirement[];
  warnings: PublicationWarning[];
};

// Supervisión administrativa del historial de avalúos aprobados (pantalla A-05).
// Coincide con AppraisalHistoryFilterSerializer, AppraisalHistoryItemSerializer y las acciones
// history/ y export-csv/ en backend/apps/appraisals/.
export type AppraisalPropertyType = "casa" | "departamento" | "local" | "terreno";

export type AppraisalOriginFilter = "motor" | "manual";

export type AppraisalHistoryFilters = {
  agent: string;
  property_type: "" | AppraisalPropertyType;
  confidence_level: "" | ConfidenceLevel;
  origin: "" | AppraisalOriginFilter;
  date_from: string;
  date_to: string;
};

export type AppraisalHistoryItem = {
  id: string;
  folio: string;
  property: number;
  property_code: string; // INM-0001
  property_title: string;
  property_type: AppraisalPropertyType;
  property_type_display: string;
  property_location: string;
  agent: number;
  agent_name: string;
  confidence_level: ConfidenceLevel;
  confidence_level_display: string;
  is_manual_fallback: boolean;
  engine_parameters_version: number | null;
  suggested_value: string | null;
  suggested_value_display: string | null;
  calibrated_value: string | null;
  difference_amount: string | null;
  difference_percentage: string | null;
  final_justification: string;
  created_at: string;
  approved_at: string | null;
};

export type AppraisalHistorySummary = {
  total_count: number;
  motor_count: number;
  manual_count: number;
  avg_abs_variance_pct: string | null;
};

export type AppraisalHistoryAgent = {
  id: number;
  name: string;
  is_active: boolean;
};

export type AppraisalHistoryResponse = {
  count: number;
  next: string | null;
  previous: string | null;
  results: AppraisalHistoryItem[];
  summary: AppraisalHistorySummary;
  agents: AppraisalHistoryAgent[];
};
