// Lote 10, ampliación (DS-59): Lista de interesados de un inmueble Reservado. Lógica pura del
// formulario de la ficha pública (HU-13) y del bloque del aviso en I-06A (HU-14, D5).
// Ejecutar desde frontend/: npm test

import type { ReservedInterestPayload } from "../types/opportunity";

export const RESERVED_STATUS = "reservador"; // Reservado (errata DT-16)

export const RESERVED_FORM_TITLE = "Este inmueble está reservado";
export const RESERVED_FORM_INTRO =
  "Puedes quedar en la lista de interesados. Si el inmueble vuelve a estar disponible, el asesor se comunicará contigo.";
export const RELEASE_NOTICE_LABEL = "Avísame por correo si se libera.";
export const RELEASE_NOTICE_EMAIL_REQUIRED = "Para recibir el aviso por correo, indica tu correo.";

export type ReservedFieldErrors = Partial<Record<keyof ReservedInterestPayload | "general", string>>;

export function emptyReservedInterest(contact: Partial<Pick<ReservedInterestPayload, "full_name" | "phone" | "email">> = {}): ReservedInterestPayload {
  return {
    full_name: contact.full_name || "",
    phone: contact.phone || "",
    email: contact.email || "",
    message: "",
    privacy_accepted: false,
    release_notice: false,
  };
}

// Revisión antes de enviar. El celular lo revisa contactPhoneError (lib/propertyDetail.ts).
export function reservedRequiredErrors(form: ReservedInterestPayload): ReservedFieldErrors {
  const errors: ReservedFieldErrors = {};
  if (!form.full_name.trim()) errors.full_name = "Indica tu nombre.";
  if (form.release_notice && !form.email.trim()) errors.email = RELEASE_NOTICE_EMAIL_REQUIRED;
  if (!form.privacy_accepted) errors.privacy_accepted = "Debes aceptar la política de privacidad (LOPDP).";
  return errors;
}

function firstMessage(value: unknown): string | undefined {
  if (typeof value === "string") return value;
  if (Array.isArray(value) && typeof value[0] === "string") return value[0];
  return undefined;
}

// Respuesta de error del servidor -> mensajes por campo. status 0 = sin respuesta.
export function reservedErrorsFrom(status: number, body: unknown, fallback: string): ReservedFieldErrors {
  if (status === 0) return { general: "No se pudo enviar tu interés. Intenta nuevamente." };
  if (status === 429) return { general: "Enviaste varias solicitudes seguidas. Espera un momento y vuelve a intentar." };
  if (status === 404) return { general: "Este inmueble ya no recibe solicitudes por este medio." };
  const data = (body && typeof body === "object" ? body : {}) as Record<string, unknown>;
  const errors: ReservedFieldErrors = {};
  for (const key of ["full_name", "phone", "email", "message", "privacy_accepted"] as const) {
    const message = firstMessage(data[key]);
    if (message) errors[key] = message;
  }
  if (Object.keys(errors).length === 0) errors.general = fallback;
  return errors;
}

// I-06A (D5): a quién avisar y a quién llamar. null si no aplica.
export function releaseNoticeSummary(detail: {
  status: string;
  release_notice_email: string;
  release_notified_at: string | null;
}, formatDate: (iso: string) => string): string | null {
  if (detail.release_notified_at && detail.release_notice_email) {
    return `Se le avisó por correo (${detail.release_notice_email}) el ${formatDate(detail.release_notified_at)} que el inmueble se liberó.`;
  }
  if (detail.release_notice_email) {
    return `Pidió aviso por correo si el inmueble se libera: ${detail.release_notice_email}.`;
  }
  if (detail.status === "LISTA_INTERESADOS") {
    return "No dejó correo para el aviso: llámalo cuando el inmueble se libere.";
  }
  return null;
}

export const INTEREST_LIST_STATUS_TEXT =
  "Está en la lista de interesados porque el inmueble está reservado. No avanza desde aquí: cuando se revierta la reserva pasa sola a Contacto inicial.";
