import { test } from "node:test";
import assert from "node:assert/strict";
import {
  NO_APPROVED_APPRAISAL_TAG,
  PUBLISHED_WITHOUT_APPRAISAL_LINE,
  propertiesWithApprovedAppraisal,
  showsNoAppraisalTag,
} from "./appraisalReference.ts";

test("solo cuentan los avalúos aprobados", () => {
  const ids = propertiesWithApprovedAppraisal([
    { property: 1, status: "APROBADO" },
    { property: 1, status: "BORRADOR" },
    { property: 2, status: "BORRADOR" },
    { property: 3, status: "APROBADO" },
  ]);
  assert.deepEqual([...ids].sort(), [1, 3]);
});

test("la etiqueta aparece en captación y en el catálogo si no hay avalúo aprobado", () => {
  const approved = new Set([1]);
  assert.equal(showsNoAppraisalTag(2, "captacion", approved), true);
  assert.equal(showsNoAppraisalTag(2, "disponible", approved), true);
  assert.equal(showsNoAppraisalTag(2, "reservador", approved), true);
  assert.equal(showsNoAppraisalTag(1, "captacion", approved), false);
});

test("sin etiqueta en vendido, arrendado o no disponible, ni mientras no se sabe", () => {
  const approved = new Set();
  for (const status of ["vendido", "arrendado", "no_disponible"]) {
    assert.equal(showsNoAppraisalTag(2, status, approved), false);
  }
  assert.equal(showsNoAppraisalTag(2, "captacion", null), false);
});

test("los textos no llevan códigos de HU ni de decisiones", () => {
  for (const text of [NO_APPROVED_APPRAISAL_TAG, PUBLISHED_WITHOUT_APPRAISAL_LINE]) {
    assert.doesNotMatch(text, /\b(HU|RF|DS|DT|N|C)-\d+/);
  }
  assert.match(PUBLISHED_WITHOUT_APPRAISAL_LINE, /no fija el precio publicado/);
});
