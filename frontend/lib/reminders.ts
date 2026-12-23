// Lote 10 (DS-58): lógica pura del panel de recordatorios (I-03 e I-06A), sin React ni red, para
// probarla con npm test. Solo `import type`.

import type { Reminder, ReminderType } from "../types/reminder";

export const DOCUMENT_ALERTS_PATH = "/dashboard/documents/alerts";

// Color por tipo; el texto del tipo lo envía el servidor (reminder_type_display).
export const REMINDER_TONES: Record<ReminderType, string> = {
  INACTIVIDAD: "border-amber-200 bg-amber-50 text-amber-800",
  VISITA_MANANA: "border-blue-200 bg-blue-50 text-blue-800",
  DOC_POR_VENCER: "border-red-200 bg-red-50 text-red-800",
  NUEVA_ASIGNACION: "border-green-200 bg-green-50 text-green-800",
};

export function counterText(count: number) {
  if (count === 0) return "No tienes recordatorios pendientes.";
  if (count === 1) return "1 recordatorio pendiente";
  return `${count} recordatorios pendientes`;
}

export function opportunityCounterText(count: number) {
  if (count === 0) return "Esta oportunidad no tiene recordatorios pendientes.";
  if (count === 1) return "1 recordatorio pendiente en esta oportunidad";
  return `${count} recordatorios pendientes en esta oportunidad`;
}

// Al atender, el recordatorio sale de la lista sin volver a pedirla.
export function withoutReminder(reminders: Reminder[], id: number) {
  return reminders.filter((reminder) => reminder.id !== id);
}

// Los de documentos llevan además a la página de alertas, que tiene el detalle.
export function extraLink(type: ReminderType) {
  return type === "DOC_POR_VENCER" ? { href: DOCUMENT_ALERTS_PATH, label: "Ver alertas de documentos" } : null;
}

// Fecha y hora en Ecuador, como el resto del panel (DT-01: el servidor guarda en UTC).
export function formatReminderDate(iso: string) {
  return new Date(iso).toLocaleString("es-EC", {
    timeZone: "America/Guayaquil",
    dateStyle: "medium",
    timeStyle: "short",
  });
}

// 404: ya no está a la vista (otro lo atendió o cambió el asesor); 400: el mensaje del servidor.
export function attendErrorText(status: number | null, serverMessage: string) {
  if (status === 404) return "Este recordatorio ya no está disponible. Actualiza la lista.";
  if (status === 400 && serverMessage) return serverMessage;
  return "No se pudo marcar como atendido. Intenta de nuevo.";
}
