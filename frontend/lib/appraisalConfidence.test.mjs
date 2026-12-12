import { test } from "node:test";
import assert from "node:assert/strict";
import {
  COLUMN_HELP,
  comparableLabel,
  confidenceNotice,
  engineDialogText,
  isOutsideRange,
  valueRange,
} from "./appraisalConfidence.ts";

const few = {
  engine: "DS-21",
  parameters_version: 1,
  comparables: [{ id: 7, property_type: "casa", status: "vendido", price: "1", area_m2: "1", unit_price: "1" }],
  sample_size: 1,
  confidence_reason: "pocos_comparables",
  range_pct: "0.20",
  range_low: "115400",
  range_high: "173200",
};

test("aviso de confianza: pocos comparables, dispersión y avalúos antiguos", () => {
  assert.match(confidenceNotice("MEDIO", few), /solo 1 comparable\(s\)/);
  assert.match(confidenceNotice("MEDIO", { ...few, confidence_reason: "alta_dispersion" }), /muy distintos/);
  // Antes de DS-55 no se guardaba el motivo: la confianza media era siempre por dispersión.
  const old = { engine: "DS-21", parameters_version: 1, comparables: [] };
  assert.match(confidenceNotice("MEDIO", old), /muy distintos/);
  assert.equal(confidenceNotice("ALTO", few), null);
  assert.equal(confidenceNotice("MEDIO", null), null);
});

test("rango orientativo y aviso suave fuera de rango", () => {
  const range = valueRange(few);
  assert.deepEqual(range, { low: 115400, high: 173200, percent: 20 });
  assert.equal(valueRange({ engine: "DS-21", parameters_version: 1, comparables: [] }), null);
  assert.equal(isOutsideRange("150000", range), false);
  assert.equal(isOutsideRange("115400", range), false);
  assert.equal(isOutsideRange("200000.50", range), true);
  assert.equal(isOutsideRange("100000", range), true);
  assert.equal(isOutsideRange("", range), false);
  assert.equal(isOutsideRange("abc", range), false);
  assert.equal(isOutsideRange("200000", null), false);
});

test("comparables legibles: snapshot, dato actual o id", () => {
  const info = [{ id: 7, title: "Casa vendida", location: "Conocoto, Quito" }];
  const fresh = { ...few.comparables[0], title: "Guardado", location: "Calderón, Quito" };
  assert.deepEqual(comparableLabel(fresh, info), { title: "Guardado", location: "Calderón, Quito", isCurrentData: false });
  assert.deepEqual(comparableLabel(few.comparables[0], info), { title: "Casa vendida", location: "Conocoto, Quito", isCurrentData: true });
  assert.deepEqual(comparableLabel({ ...few.comparables[0], id: 9 }, info), { title: "Comparable #9", location: null, isCurrentData: false });
});

test("textos del diálogo y de ayuda sin códigos de HU, RF ni decisiones", () => {
  assert.match(engineDialogText(2, 3), /confianza media/);
  assert.match(engineDialogText(4, 3), /valor sugerido con 4/);
  const texts = [engineDialogText(1, 3), confidenceNotice("MEDIO", few),
    ...COLUMN_HELP.map((c) => c.help)];
  for (const text of texts) assert.doesNotMatch(text, /\b(HU|RF|DS|DT|C)-\d/);
});
