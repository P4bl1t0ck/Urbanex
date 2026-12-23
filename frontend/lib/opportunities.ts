// Llamadas a /api/opportunities/ (HU-27, HU-34; lote 4: HU-15, HU-16, HU-29, HU-30). Usa
// apiFetch y authFetch de lib/api.ts sin modificarlos.

import { ApiError, apiFetch, authFetch } from "@/lib/api";
import type {
  AdminReasonPayload,
  AgentOption,
  CommissionPayload,
  ConfirmClosingPayload,
  DocumentAlertsResponse,
  DocumentReviewPayload,
  EligibleProperty,
  Interaction,
  InteractionCreatePayload,
  MarkLostPayload,
  OpportunityDetail,
  OpportunityFilters,
  OpportunityOpenPayload,
  OpportunityOpenResponse,
  OpportunityPage,
  ReservedInterestPayload,
  ReservationPayload,
  StatusChangePayload,
  TransactionDocType,
  TransactionDocument,
  WebInterestPayload,
  WebInterestResponse,
  WhatsAppContactResponse,
} from "@/types/opportunity";

const BASE = "/api/opportunities/";

export function listOpportunities(filters: OpportunityFilters, page = 1) {
  const params = new URLSearchParams();
  for (const [key, value] of Object.entries(filters)) {
    if (value) params.set(key, value);
  }
  if (page > 1) params.set("page", String(page));
  const query = params.toString();
  return authFetch<OpportunityPage>(query ? `${BASE}?${query}` : BASE);
}

export function openOpportunity(payload: OpportunityOpenPayload) {
  return authFetch<OpportunityOpenResponse>(BASE, { method: "POST", body: JSON.stringify(payload) });
}

// mine: HU-23 (DS-52), el asesor solo ve las propiedades que atiende (el admin, todas).
export function getEligibleProperties(mine = false) {
  return authFetch<EligibleProperty[]>(`${BASE}eligible-properties/${mine ? "?mine=1" : ""}`);
}

// Solo el admin: el servidor responde 403 a un asesor.
export function getAgents() {
  return authFetch<AgentOption[]>(`${BASE}agents/`);
}

// HU-15 (P-07): público, sin token. 404 si la propiedad no está Disponible; 429 por exceso.
export function getWhatsAppContact(propertyId: number) {
  return apiFetch<WhatsAppContactResponse>(`${BASE}public/properties/${propertyId}/whatsapp/`, {
    cache: "no-store",
  });
}

// HU-16 y HU-13 (P-07): público, sin token. 400 datos, 404 ni Disponible ni Reservada o sin
// asesor, 429 por exceso.
export function registerInterest(propertyId: number, payload: WebInterestPayload | ReservedInterestPayload) {
  return apiFetch<WebInterestResponse>(`${BASE}public/properties/${propertyId}/interest/`, {
    method: "POST",
    body: JSON.stringify(payload),
    cache: "no-store",
  });
}

// I-06A. 404 si la oportunidad no es del asesor (o no existe).
export function getOpportunity(id: number | string) {
  return authFetch<OpportunityDetail>(`${BASE}${id}/`);
}

// HU-29: un solo paso; devuelve el detalle actualizado.
export function advanceOpportunity(id: number, payload: StatusChangePayload) {
  return authFetch<OpportunityDetail>(`${BASE}${id}/status/`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

// HU-30: NOTA o CONTRAOFERTA.
// HU-31 (DS-52): marca la oportunidad como Perdida; devuelve el detalle actualizado.
export function markOpportunityLost(id: number, payload: MarkLostPayload) {
  return authFetch<OpportunityDetail>(`${BASE}${id}/lose/`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function createInteraction(id: number, payload: InteractionCreatePayload) {
  return authFetch<Interaction>(`${BASE}${id}/interactions/`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

// ---------------------------------------------------------------------------------------------
// Lote 7 (DS-53): HU-35 abono de reserva y HU-36 documentos de la transacción
// ---------------------------------------------------------------------------------------------

// HU-35: 201 con el detalle; 400 por campo; 409 {code: "property_reserved"} si el inmueble ya
// está Reservado (otra reserva o la oportunidad está congelada).
export function registerReservation(id: number, payload: ReservationPayload) {
  return authFetch<OpportunityDetail>(`${BASE}${id}/reservation/`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

// ---------------------------------------------------------------------------------------------
// Lote 8 (DS-54): acciones del administrador. Devuelven el detalle actualizado. 403 al asesor,
// 404 si es ajena, 400 por campo o transición y 409 {code, detail} por el estado del inmueble.
// La cola de cierre es listOpportunities({ queue: "closing" }).
// ---------------------------------------------------------------------------------------------

function adminAction<T>(id: number, path: string, payload: T) {
  return authFetch<OpportunityDetail>(`${BASE}${id}/${path}/`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

export function confirmClosing(id: number, payload: ConfirmClosingPayload) {
  return adminAction(id, "close", payload);
}

export function registerCommission(id: number, payload: CommissionPayload) {
  return adminAction(id, "commission", payload);
}

export function returnToAgent(id: number, payload: AdminReasonPayload) {
  return adminAction(id, "return", payload);
}

export function revertReservation(id: number, payload: AdminReasonPayload) {
  return adminAction(id, "revert-reservation", payload);
}

export function reopenClosing(id: number, payload: AdminReasonPayload) {
  return adminAction(id, "reopen", payload);
}

const DOCUMENTS = "/api/documents/";
const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

// HU-36: todas las versiones (o solo las vigentes). Lo ajeno no aparece (lista vacía).
export function listTransactionDocuments(opportunityId: number, allVersions = true) {
  const query = new URLSearchParams({ opportunity: String(opportunityId) });
  if (allVersions) query.set("all_versions", "1");
  return authFetch<TransactionDocument[]>(`${DOCUMENTS}?${query}`);
}

export type TransactionDocumentUpload = {
  opportunityId: number;
  docType: TransactionDocType;
  file: File;
  issueDate: string; // AAAA-MM-DD
  expirationDate: string;
  isCritical: boolean;
};

// authFetch (lib/api.ts, compartido) siempre envía JSON y lee texto: no sirve para multipart ni
// para descargar un archivo. Estas dos llamadas usan fetch con el token de la pestaña, como el
// expediente de HU-03; no renuevan el token: un 401 lleva al login (DT-165).
function bearer(): HeadersInit | undefined {
  const token = sessionStorage.getItem("access");
  return token ? { Authorization: `Bearer ${token}` } : undefined;
}

async function failure(response: Response): Promise<ApiError> {
  const text = await response.text();
  let body: unknown = text || null;
  try {
    body = text ? JSON.parse(text) : null;
  } catch {
    // Respuesta que no es JSON: se conserva el texto
  }
  return new ApiError(response.status, body);
}

// HU-36: cada carga crea una versión nueva (n + 1) del tipo; 404 si la oportunidad es ajena.
export async function uploadTransactionDocument(upload: TransactionDocumentUpload) {
  const form = new FormData();
  form.append("opportunity", String(upload.opportunityId));
  form.append("doc_type", upload.docType);
  form.append("file", upload.file);
  form.append("issue_date", upload.issueDate);
  form.append("expiration_date", upload.expirationDate);
  form.append("is_critical", String(upload.isCritical));
  const response = await fetch(`${API_URL}${DOCUMENTS}`, {
    method: "POST",
    body: form,
    headers: bearer(),
    cache: "no-store",
  });
  if (!response.ok) throw await failure(response);
  return (await response.json()) as TransactionDocument;
}

// Descarga protegida que ya existe (GET /api/documents/<uuid>/file/), sin URL firmada (HU-38).
export async function downloadDocument(document: TransactionDocument) {
  const response = await fetch(`${API_URL}${DOCUMENTS}${document.id}/file/`, {
    headers: bearer(),
    cache: "no-store",
  });
  if (!response.ok) throw await failure(response);
  const url = URL.createObjectURL(await response.blob());
  const link = window.document.createElement("a");
  link.href = url;
  link.download = document.original_filename || `documento-v${document.version}`;
  link.click();
  // Se libera después del click: revocarla en el mismo instante puede cortar la descarga
  // en algunos navegadores (auditoría §11 del PR #29).
  window.setTimeout(() => URL.revokeObjectURL(url), 0);
}

// ---------------------------------------------------------------------------------------------
// Lote 9 (DS-57): aprobar o rechazar (solo el admin; 403 al asesor que lo ve, 404 si no lo ve,
// 400 sin motivo al rechazar o si la versión ya fue reemplazada) y alertas de documentos.
// ---------------------------------------------------------------------------------------------

export function reviewDocument(documentId: string, payload: DocumentReviewPayload) {
  return authFetch<TransactionDocument>(`${DOCUMENTS}${documentId}/validate/`, {
    method: "POST",
    body: JSON.stringify(payload),
  });
}

// El asesor ve las de sus oportunidades y sus inmuebles; el admin, todas.
export function getDocumentAlerts() {
  return authFetch<DocumentAlertsResponse>(`${BASE}document-alerts/`);
}
