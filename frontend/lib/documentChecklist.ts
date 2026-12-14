// Lote 9 (DS-57): lógica pura de "Documentos para el cierre" (I-06A) y de la página de alertas de
// documentos, sin React ni red, para probarla con npm test. Solo `import type`.

import type {
  ClosingDocumentState,
  DocumentAlert,
  DocumentAlertKind,
  OpportunityDocument,
} from "../types/opportunity";

// Igual que MAX_ADMIN_REASON_LENGTH del backend.
export const MAX_REJECTION_REASON = 1000;

export function rejectionReasonProblem(text: string) {
  const reason = text.trim();
  if (!reason) return "Indica el motivo del rechazo.";
  if (reason.length > MAX_REJECTION_REASON) return `Hasta ${MAX_REJECTION_REASON} caracteres.`;
  return "";
}

// Qué botones ve el admin sobre la versión vigente. Puede cambiar su decisión (Q10 a): se
// ofrece lo que todavía no es la decisión actual.
export function reviewActions(validationStatus: OpportunityDocument["validation_status"] | null) {
  if (!validationStatus) return { canApprove: false, canReject: false };
  return {
    canApprove: validationStatus !== "APROBADO",
    canReject: validationStatus !== "RECHAZADO",
  };
}

// Texto de la vigencia con el día de Ecuador que ya calculó el servidor.
export function expirationText(days: number | null) {
  if (days === null) return "";
  if (days < 0) return days === -1 ? "Venció ayer" : `Venció hace ${-days} días`;
  if (days === 0) return "Vence hoy";
  if (days === 1) return "Vence mañana";
  return `Vence en ${days} días`;
}

type Tone = "red" | "amber" | "slate" | "green";

const STATE_TONE: Record<ClosingDocumentState | DocumentAlertKind, Tone> = {
  missing: "slate",
  rejected: "red",
  expired: "red",
  pending: "amber",
  expiring: "amber",
  ok: "green",
};

export const TONE_CLASSES: Record<Tone, string> = {
  red: "border-red-200 bg-red-50 text-red-800",
  amber: "border-amber-200 bg-amber-50 text-amber-900",
  slate: "border-slate-200 bg-slate-100 text-slate-700",
  green: "border-green-200 bg-green-50 text-green-800",
};

export function stateTone(state: ClosingDocumentState | DocumentAlertKind): Tone {
  return STATE_TONE[state];
}

// Filtros de la página de alertas, en el orden en que llegan del servidor.
export const ALERT_FILTERS: { value: DocumentAlertKind | ""; label: string }[] = [
  { value: "", label: "Todas" },
  { value: "expired", label: "Vencidos" },
  { value: "rejected", label: "Rechazados" },
  { value: "missing", label: "Faltan" },
  { value: "pending", label: "Pendientes de aprobación" },
  { value: "expiring", label: "Por vencer" },
];

export function countByKind(alerts: DocumentAlert[]) {
  const counts: Record<string, number> = { "": alerts.length };
  for (const alert of alerts) counts[alert.kind] = (counts[alert.kind] ?? 0) + 1;
  return counts;
}

export function filterAlerts(alerts: DocumentAlert[], kind: DocumentAlertKind | "") {
  return kind ? alerts.filter((alert) => alert.kind === kind) : alerts;
}
