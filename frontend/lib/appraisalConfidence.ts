// Textos y cálculos de presentación del avalúo (I-11 e I-12). Sin red ni React, para probarlos
// con `npm test`. Los textos que ve el asesor no llevan códigos de HU, RF ni decisiones (DT-176).
// Reglas: DS-55 (1-2 comparables con confianza media y rango más amplio) y DT-80 (comparables
// legibles en I-12).
import type {
  AppraisalSnapshot,
  ComparableCurrentInfo,
  ConfidenceLevel,
  SnapshotComparable,
} from "../types/appraisal";

// Ayuda breve por columna de la tabla de comparables de I-12 (DT-80).
export const COLUMN_HELP: { label: string; help: string }[] = [
  { label: "USD/m²", help: "precio dividido para la superficie, sin ajustes." },
  {
    label: "Factor",
    help: "corrige las diferencias con tu propiedad (por ahora, la superficie); 1,00 = sin ajuste, menos de 1 baja el precio y más de 1 lo sube.",
  },
  {
    label: "USD/m² ajustado",
    help: "lo que valdría el m² si el comparable fuera como tu propiedad (USD/m² × factor).",
  },
  { label: "Peso", help: "cuánto influye en el resultado, de 0 a 1; pesa más el que necesita menos ajuste." },
];

// Diálogo de confirmación de I-11. El aviso de 1-2 candidatos lo envía la API (`notice`).
export function engineDialogText(count: number, minForHighConfidence: number): string {
  if (count > 0 && count < minForHighConfidence) {
    return `El motor calculará un valor orientativo con ${count} comparable(s), con confianza media y un margen más amplio, y creará un borrador.`;
  }
  return `El motor calculará el valor sugerido con ${count} comparable(s) y creará un borrador.`;
}

// Aviso de I-12 junto al nivel de confianza. Los avalúos anteriores a DS-55 no guardan el
// motivo: si son de confianza media, fue por dispersión (antes no se calculaba con 1-2).
export function confidenceNotice(level: ConfidenceLevel, snapshot: AppraisalSnapshot | null): string | null {
  if (level !== "MEDIO" || !snapshot) return null;
  if (snapshot.confidence_reason === "pocos_comparables") {
    const count = snapshot.sample_size ?? snapshot.comparables.length;
    return `Confianza media: el valor se calculó con solo ${count} comparable(s). Tómalo como referencia; el valor final lo defines tú al calibrar.`;
  }
  return "Confianza media: los precios de los comparables son muy distintos entre sí.";
}

export type ValueRange = { low: number; high: number; percent: number };

export function valueRange(snapshot: AppraisalSnapshot | null): ValueRange | null {
  if (!snapshot?.range_low || !snapshot.range_high || !snapshot.range_pct) return null;
  return {
    low: Number(snapshot.range_low),
    high: Number(snapshot.range_high),
    percent: Math.round(Number(snapshot.range_pct) * 100),
  };
}

// Aviso suave (no bloquea): el valor calibrado queda fuera del rango orientativo.
export function isOutsideRange(calibrated: string, range: ValueRange | null): boolean {
  const value = Number(calibrated.trim());
  if (!range || !calibrated.trim() || !Number.isFinite(value) || value <= 0) return false;
  return value < range.low || value > range.high;
}

export type ComparableLabel = { title: string; location: string | null; isCurrentData: boolean };

// DT-80: título y ubicación del comparable. Primero lo guardado en el snapshot (avalúos nuevos);
// si no, el dato actual que entrega la API (avalúos antiguos); si tampoco, el id.
export function comparableLabel(row: SnapshotComparable, currentInfo: ComparableCurrentInfo[]): ComparableLabel {
  if (row.title) return { title: row.title, location: row.location ?? null, isCurrentData: false };
  const current = currentInfo.find((info) => info.id === row.id);
  if (current) return { title: current.title, location: current.location || null, isCurrentData: true };
  return { title: `Comparable #${row.id}`, location: null, isCurrentData: false };
}
