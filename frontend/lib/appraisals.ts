// Utilidades puras para la pantalla de supervisión de historial de avalúos (/dashboard/appraisals).
// Solo usa `import type` para que `npm test` (node --test) lo ejecute directamente sin compilar.

import type {
  AppraisalHistoryFilters,
  AppraisalOriginFilter,
  AppraisalPropertyType,
  ConfidenceLevel,
} from "../types/appraisal";

export const APPRAISAL_HISTORY_PAGE_SIZE = 20;

export const EMPTY_APPRAISAL_HISTORY_FILTERS: AppraisalHistoryFilters = {
  agent: "",
  property_type: "",
  confidence_level: "",
  origin: "",
  date_from: "",
  date_to: "",
};

export const APPRAISAL_PROPERTY_TYPE_OPTIONS: { value: AppraisalPropertyType; label: string }[] = [
  { value: "casa", label: "Casa" },
  { value: "departamento", label: "Departamento" },
  { value: "local", label: "Local comercial" },
  { value: "terreno", label: "Terreno" },
];

export const APPRAISAL_CONFIDENCE_OPTIONS: { value: ConfidenceLevel; label: string }[] = [
  { value: "ALTO", label: "Alto" },
  { value: "MEDIO", label: "Medio" },
  { value: "BAJO", label: "Bajo" },
];

export const APPRAISAL_ORIGIN_OPTIONS: { value: AppraisalOriginFilter; label: string }[] = [
  { value: "motor", label: "Motor paramétrico" },
  { value: "manual", label: "Registro manual" },
];

export const APPRAISAL_HISTORY_COPY = {
  eyebrow: "Supervisión administrativa",
  title: "Historial de avalúos",
  description:
    "Consulta en solo lectura los avalúos aprobados e inmutables, compara el valor sugerido del motor frente al valor calibrado por cada asesor y exporta el corte activo a CSV.",
  restrictedTitle: "Acceso exclusivo para administradores",
  restrictedBody:
    "Solo una cuenta con rol Administrador puede supervisar el historial global de avalúos y exportar reportes CSV.",
  emptyNoFilters: "Aún no existen avalúos aprobados en el historial.",
  emptyWithFilters: "No se encontraron avalúos aprobados que coincidan con los filtros aplicados.",
};

export function formatPropertyCode(propertyId: number): string {
  const safeId = Math.max(0, Math.trunc(propertyId));
  return `INM-${String(safeId).padStart(4, "0")}`;
}

export function hasActiveHistoryFilters(filters: AppraisalHistoryFilters): boolean {
  return Object.values(filters).some((value) => value.trim() !== "");
}

export function validateHistoryFilters(filters: AppraisalHistoryFilters): string | null {
  const from = filters.date_from.trim();
  const to = filters.date_to.trim();
  if (from && !/^\d{4}-\d{2}-\d{2}$/.test(from)) {
    return "Ingresa una fecha inicial válida (AAAA-MM-DD).";
  }
  if (to && !/^\d{4}-\d{2}-\d{2}$/.test(to)) {
    return "Ingresa una fecha final válida (AAAA-MM-DD).";
  }
  if (from && to && from > to) {
    return "La fecha final no puede ser anterior a la fecha inicial.";
  }
  return null;
}

export function buildAppraisalHistoryQuery(filters: AppraisalHistoryFilters, page = 1): string {
  const params = new URLSearchParams();
  const entries: [keyof AppraisalHistoryFilters, string][] = [
    ["agent", filters.agent],
    ["property_type", filters.property_type],
    ["confidence_level", filters.confidence_level],
    ["origin", filters.origin],
    ["date_from", filters.date_from],
    ["date_to", filters.date_to],
  ];
  for (const [key, raw] of entries) {
    const clean = raw.trim();
    if (clean !== "") {
      params.set(key, clean);
    }
  }
  if (page > 1) {
    params.set("page", String(page));
  }
  return params.toString();
}

export function buildAppraisalHistoryUrl(filters: AppraisalHistoryFilters, page = 1): string {
  const query = buildAppraisalHistoryQuery(filters, page);
  return query ? `/api/appraisals/history/?${query}` : "/api/appraisals/history/";
}

export function buildAppraisalExportCsvUrl(filters: AppraisalHistoryFilters): string {
  const query = buildAppraisalHistoryQuery(filters, 1);
  return query ? `/api/appraisals/export-csv/?${query}` : "/api/appraisals/export-csv/";
}

export function formatUsd(value: string | null): string {
  if (value == null || value.trim() === "") return "—";
  const numeric = Number(value);
  if (!Number.isFinite(numeric)) return "—";
  return numeric.toLocaleString("es-EC", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
}

export function formatSignedUsd(value: string | null): string {
  if (value == null || value.trim() === "") return "No aplica";
  const numeric = Number(value);
  if (!Number.isFinite(numeric)) return "No aplica";
  const formatted = Math.abs(numeric).toLocaleString("es-EC", {
    style: "currency",
    currency: "USD",
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
  if (numeric > 0) return `+${formatted}`;
  if (numeric < 0) return `-${formatted}`;
  return formatted;
}

export function formatSignedPercent(value: string | null): string {
  if (value == null || value.trim() === "") return "No aplica";
  const numeric = Number(value);
  if (!Number.isFinite(numeric)) return "No aplica";
  const fixed = Math.abs(numeric).toLocaleString("es-EC", {
    minimumFractionDigits: 2,
    maximumFractionDigits: 2,
  });
  if (numeric > 0) return `+${fixed} %`;
  if (numeric < 0) return `-${fixed} %`;
  return `${fixed} %`;
}

export type VarianceTone = "neutral" | "low" | "moderate" | "high";

export function varianceTone(percentage: string | null): VarianceTone {
  if (percentage == null || percentage.trim() === "") return "neutral";
  const abs = Math.abs(Number(percentage));
  if (!Number.isFinite(abs)) return "neutral";
  if (abs <= 5) return "low";
  if (abs <= 15) return "moderate";
  return "high";
}

export function formatEcuadorDateTime(iso: string | null): string {
  if (!iso) return "—";
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) return "—";
  return date.toLocaleString("es-EC", {
    timeZone: "America/Guayaquil",
    dateStyle: "medium",
    timeStyle: "short",
  });
}

export function buildCsvFilename(now = new Date()): string {
  const parts = new Intl.DateTimeFormat("en-CA", {
    timeZone: "America/Guayaquil",
    year: "numeric",
    month: "2-digit",
    day: "2-digit",
  }).formatToParts(now);
  const pick = (type: string) => parts.find((part) => part.type === type)?.value ?? "";
  return `historial-avaluos-${pick("year")}${pick("month")}${pick("day")}.csv`;
}

export function formatHistoryErrorMessage(
  status: number | null,
  rawMessage: string,
  context: "history" | "export" = "history",
): string {
  const normalized = rawMessage.trim().toLowerCase();
  if (normalized === "invalid page." || normalized === "invalid page") {
    return "La página solicitada no existe. Vuelve a la primera página de resultados.";
  }
  if (status === 404 || normalized === "not found." || normalized === "not found") {
    return "No se encontró el servicio de historial de avalúos. Verifica que el servidor local esté ejecutándose desde la rama actual.";
  }
  if (status === 403 || normalized.includes("permission")) {
    return APPRAISAL_HISTORY_COPY.restrictedBody;
  }
  if (normalized.includes("failed to fetch") || normalized.includes("networkerror")) {
    return "No se pudo conectar con el servidor. Verifica tu conexión e inténtalo nuevamente.";
  }
  if (rawMessage.trim()) {
    return rawMessage.trim();
  }
  return context === "export"
    ? "No se pudo exportar el archivo CSV."
    : "No se pudo cargar el historial de avalúos.";
}
