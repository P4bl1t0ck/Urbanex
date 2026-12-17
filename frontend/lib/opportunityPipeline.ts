// Lote 4 (DS-50): lógica pura de P-07 (HU-15) e I-06A (HU-29, HU-30), sin React ni red, para
// probarla con npm test. Solo `import type`: Node los borra al ejecutar las pruebas.

import type {
  Interaction,
  OpportunityDocument,
  OpportunityStatus,
  StatusHistoryEntry,
  TransactionDocument,
} from "../types/opportunity";

// HU-29 + HU-35 (lote 7, DS-53): secuencia completa de RF-06 hasta el tope del asesor. A
// Reservada solo se llega registrando el abono; Perdida es una salida aparte (HU-31).
export const PIPELINE_STEPS: { status: OpportunityStatus; label: string }[] = [
  { status: "CONTACTO_INICIAL", label: "Contacto inicial" },
  { status: "VISITA_PROGRAMADA", label: "Visita programada" },
  { status: "EN_NEGOCIACION", label: "En negociación" },
  { status: "RESERVADA", label: "Reservada" },
  { status: "EVALUACION_DOCUMENTAL", label: "Evaluación documental" },
  { status: "PENDIENTE_CIERRE", label: "Pendiente de cierre" },
];

export type StepState = "done" | "current" | "upcoming";

// Estado de cada etapa de la barra. Si el estado actual no está en la secuencia (por ejemplo
// Cierre o Lista de interesados), inPipeline es false y ninguna etapa se marca.
export function pipelineSteps(status: OpportunityStatus) {
  const index = PIPELINE_STEPS.findIndex((step) => step.status === status);
  return {
    inPipeline: index >= 0,
    steps: PIPELINE_STEPS.map((step, position) => ({
      ...step,
      state: (index < 0 || position > index
        ? "upcoming"
        : position === index
          ? "current"
          : "done") as StepState,
    })),
  };
}

// HU-15: enlace wa.me con el mensaje prellenado (título, código y enlace de la ficha).
export function buildWhatsAppLink(
  phone: string,
  title: string,
  propertyId: number,
  propertyUrl?: string,
) {
  const digits = phone.replace(/\D/g, "");
  const baseMessage = `Hola, me interesa la propiedad "${title}" (código #${propertyId}) que vi en Urbanex.`;
  const message = propertyUrl ? `${baseMessage} ${propertyUrl}` : baseMessage;
  return `https://wa.me/${digits}?text=${encodeURIComponent(message)}`;
}

// HU-16: largo máximo del mensaje del formulario (igual que el backend).
export const MAX_INTEREST_MESSAGE = 1000;
// HU-30: largo máximo de las observaciones (igual que InteractionCreateSerializer).
export const MAX_INTERACTION_NOTES = 2000;

// Monto en dólares con hasta 2 decimales y mayor que 0 (precio final o contraoferta). El
// backend vuelve a validarlo; esto solo evita enviar un valor que seguro será rechazado.
export function isPositiveAmount(text: string) {
  const value = text.trim();
  return /^\d{1,10}(\.\d{1,2})?$/.test(value) && Number(value) > 0;
}

export type TimelineItem =
  | { kind: "status"; key: string; createdAt: string; entry: StatusHistoryEntry }
  | { kind: "interaction"; key: string; createdAt: string; entry: Interaction }
  | { kind: "document"; key: string; createdAt: string; entry: OpportunityDocument };

// Con la misma hora: primero el cambio de estado, luego la interacción y al final el documento.
const KIND_ORDER: Record<TimelineItem["kind"], number> = { status: 0, interaction: 1, document: 2 };

// I-06A: historial de estados, interacciones y (HU-33, DS-52) documentos de la propiedad en una
// sola línea de tiempo, de la más reciente a la más antigua.
export function buildTimeline(
  history: StatusHistoryEntry[],
  interactions: Interaction[],
  documents: OpportunityDocument[] = [],
) {
  const items: TimelineItem[] = [
    ...history.map((entry) => ({
      kind: "status" as const, key: `s-${entry.id}`, createdAt: entry.created_at, entry,
    })),
    ...interactions.map((entry) => ({
      kind: "interaction" as const, key: `i-${entry.id}`, createdAt: entry.created_at, entry,
    })),
    ...documents.map((entry) => ({
      kind: "document" as const, key: `d-${entry.id}`, createdAt: entry.created_at, entry,
    })),
  ];
  return items.sort((a, b) => {
    const byTime = Date.parse(b.createdAt) - Date.parse(a.createdAt);
    if (byTime !== 0) return byTime;
    return KIND_ORDER[a.kind] - KIND_ORDER[b.kind];
  });
}

// ---------------------------------------------------------------------------------------------
// Lote 7 (DS-53): HU-35 abono de reserva y HU-36 documentos de la transacción
// ---------------------------------------------------------------------------------------------

// HU-35: igual que MAX_RESERVATION_REFERENCE_LENGTH del backend.
export const MAX_RESERVATION_REFERENCE = 100;

// Fecha AAAA-MM-DD del día en Ecuador (la fecha del abono no puede ser futura).
export function ecuadorToday(now: Date = new Date()) {
  return new Intl.DateTimeFormat("en-CA", { timeZone: "America/Guayaquil" }).format(now);
}

// Fecha válida AAAA-MM-DD que no sea posterior a hoy (en Ecuador). El backend la vuelve a validar.
export function isNotFutureDate(text: string, today: string = ecuadorToday()) {
  if (!/^\d{4}-\d{2}-\d{2}$/.test(text)) return false;
  const parsed = new Date(`${text}T00:00:00Z`);
  return !Number.isNaN(parsed.getTime()) && parsed.toISOString().slice(0, 10) === text && text <= today;
}

// HU-36 (RF-10): PDF o imagen de hasta 20 MB, como valida el backend por los primeros bytes.
export const MAX_DOCUMENT_BYTES = 20 * 1024 * 1024;
export const ALLOWED_DOCUMENT_TYPES = ["application/pdf", "image/jpeg", "image/png", "image/webp"];

export function documentFileProblem(file: { size: number; type: string } | null) {
  if (!file) return "Elige el archivo.";
  if (!ALLOWED_DOCUMENT_TYPES.includes(file.type)) return "Solo se admiten PDF o imágenes (JPG, PNG, WEBP).";
  if (file.size > MAX_DOCUMENT_BYTES) return "El archivo supera el máximo permitido de 20 MB.";
  return "";
}

export type DocumentGroup = { docType: string; label: string; current: TransactionDocument | null; previous: TransactionDocument[] };

// HU-36: agrupa todas las versiones por tipo; la vigente arriba y las anteriores de la más
// nueva a la más vieja. Los tipos salen en orden alfabético de su nombre.
export function groupDocumentVersions(documents: TransactionDocument[]): DocumentGroup[] {
  const groups = new Map<string, DocumentGroup>();
  for (const document of documents) {
    const group = groups.get(document.doc_type) ?? {
      docType: document.doc_type, label: document.doc_type_display, current: null, previous: [],
    };
    if (document.is_current_version) group.current = document;
    else group.previous.push(document);
    groups.set(document.doc_type, group);
  }
  for (const group of groups.values()) group.previous.sort((a, b) => b.version - a.version);
  return [...groups.values()].sort((a, b) => a.label.localeCompare(b.label, "es"));
}

// ---------------------------------------------------------------------------------------------
// Lote 8 (DS-54): cierre y acuerdo de comisión (panel del admin en I-06A)
// ---------------------------------------------------------------------------------------------

// Igual que MAX_ADMIN_REASON_LENGTH del backend (motivos de corrección, devolución, reversión y
// reapertura, y notas del acuerdo).
export const MAX_ADMIN_REASON = 1000;

// Porcentaje con hasta 2 decimales. Comisión total: > 0 y <= 100; captador: 0 a 100.
export function isPercent(text: string, { allowZero = false } = {}) {
  const value = text.trim();
  if (!/^\d{1,3}(\.\d{1,2})?$/.test(value)) return false;
  const number = Number(value);
  return number <= 100 && (allowZero ? number >= 0 : number > 0);
}

// El motivo de corrección solo es obligatorio si el precio del admin es distinto del del asesor.
export function priceDiffers(confirmed: string, agreed: string | null) {
  if (agreed === null || !isPositiveAmount(confirmed)) return false;
  return Math.round(Number(confirmed) * 100) !== Math.round(Number(agreed) * 100);
}

function toCents(text: string) {
  return Math.round(Number(text) * 100);
}

// Redondeo al centavo, la mitad hacia arriba (como ROUND_HALF_UP del backend).
function roundCents(value: number) {
  return Math.floor(value + 0.5 + 1e-9);
}

// Vista previa de los montos del acuerdo, en centavos. El servidor vuelve a calcularlos y su
// resultado es el que se guarda.
export function commissionPreview(base: string, commissionPercent: string, listingPercent: string) {
  if (!isPositiveAmount(base) || !isPercent(commissionPercent) || !isPercent(listingPercent, { allowZero: true })) {
    return null;
  }
  const total = roundCents((toCents(base) * toCents(commissionPercent)) / 10000);
  const listing = roundCents((total * toCents(listingPercent)) / 10000);
  return { total, listing, agent: total - listing };
}

export function centsToText(cents: number) {
  return (cents / 100).toFixed(2);
}
