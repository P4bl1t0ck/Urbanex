import { test } from "node:test";
import assert from "node:assert/strict";
import {
  APPRAISAL_CONFIDENCE_OPTIONS,
  APPRAISAL_HISTORY_COPY,
  APPRAISAL_ORIGIN_OPTIONS,
  APPRAISAL_PROPERTY_TYPE_OPTIONS,
  EMPTY_APPRAISAL_HISTORY_FILTERS,
  buildAppraisalExportCsvUrl,
  buildAppraisalHistoryUrl,
  buildCsvFilename,
  formatHistoryErrorMessage,
  formatPropertyCode,
  formatSignedPercent,
  formatSignedUsd,
  hasActiveHistoryFilters,
  validateHistoryFilters,
  varianceTone,
} from "./appraisals.ts";

test("formato de código comercial usa siempre INM-0001 y nunca URB", () => {
  assert.equal(formatPropertyCode(1), "INM-0001");
  assert.equal(formatPropertyCode(45), "INM-0045");
  assert.equal(formatPropertyCode(12345), "INM-12345");
  assert.doesNotMatch(formatPropertyCode(7), /^URB-/);
});

test("construcción de URLs de historial y CSV omite filtros vacíos y conserva los activos", () => {
  assert.equal(hasActiveHistoryFilters(EMPTY_APPRAISAL_HISTORY_FILTERS), false);
  assert.equal(
    buildAppraisalHistoryUrl(EMPTY_APPRAISAL_HISTORY_FILTERS, 1),
    "/api/appraisals/history/",
  );
  assert.equal(
    buildAppraisalExportCsvUrl(EMPTY_APPRAISAL_HISTORY_FILTERS),
    "/api/appraisals/export-csv/",
  );

  const active = {
    agent: " 12 ",
    property_type: "departamento",
    confidence_level: "ALTO",
    origin: "motor",
    date_from: "2026-12-01",
    date_to: "2026-12-21",
  };
  assert.equal(hasActiveHistoryFilters(active), true);
  assert.equal(
    buildAppraisalHistoryUrl(active, 2),
    "/api/appraisals/history/?agent=12&property_type=departamento&confidence_level=ALTO&origin=motor&date_from=2026-12-01&date_to=2026-12-21&page=2",
  );
  assert.equal(
    buildAppraisalExportCsvUrl(active),
    "/api/appraisals/export-csv/?agent=12&property_type=departamento&confidence_level=ALTO&origin=motor&date_from=2026-12-01&date_to=2026-12-21",
  );
});

test("validación de rango de fechas detecta fechas malformadas o invertidas", () => {
  assert.equal(validateHistoryFilters(EMPTY_APPRAISAL_HISTORY_FILTERS), null);
  assert.equal(
    validateHistoryFilters({
      ...EMPTY_APPRAISAL_HISTORY_FILTERS,
      date_from: "2026-12-10",
      date_to: "2026-12-10",
    }),
    null,
  );
  assert.match(
    validateHistoryFilters({
      ...EMPTY_APPRAISAL_HISTORY_FILTERS,
      date_from: "2026-12-25",
      date_to: "2026-12-20",
    }) ?? "",
    /anterior a la fecha inicial/,
  );
  assert.match(
    validateHistoryFilters({
      ...EMPTY_APPRAISAL_HISTORY_FILTERS,
      date_from: "25/12/2026",
    }) ?? "",
    /fecha inicial válida/,
  );
});

test("brecha USD, varianza porcentual y semáforo clasifican signos y umbrales", () => {
  assert.equal(formatSignedUsd(null), "No aplica");
  assert.equal(formatSignedPercent(null), "No aplica");
  assert.match(formatSignedUsd("4138.65"), /^\+/);
  assert.match(formatSignedUsd("-5000.00"), /^-/);
  assert.match(formatSignedPercent("2.88"), /^\+2[.,]88 %$/);
  assert.match(formatSignedPercent("-3.33"), /^-3[.,]33 %$/);

  assert.equal(varianceTone(null), "neutral");
  assert.equal(varianceTone("2.88"), "low");
  assert.equal(varianceTone("-10.50"), "moderate");
  assert.equal(varianceTone("18.20"), "high");
});

test("nombre de archivo CSV usa la fecha local de Ecuador y textos sin códigos internos", () => {
  // 2026-12-22T03:30:00Z sigue siendo 2026-12-21 en America/Guayaquil (-05:00)
  assert.equal(
    buildCsvFilename(new Date("2026-12-22T03:30:00Z")),
    "historial-avaluos-20261221.csv",
  );

  const visibleTexts = [
    ...Object.values(APPRAISAL_HISTORY_COPY),
    ...APPRAISAL_PROPERTY_TYPE_OPTIONS.map((item) => item.label),
    ...APPRAISAL_CONFIDENCE_OPTIONS.map((item) => item.label),
    ...APPRAISAL_ORIGIN_OPTIONS.map((item) => item.label),
  ];
  for (const text of visibleTexts) {
    assert.doesNotMatch(text, /\b(HU|RF|RNF|DS|DT|URB)-\d+/);
  }
});

test("mensajes de error HTTP se traducen a español claro", () => {
  assert.match(formatHistoryErrorMessage(404, "Not found."), /No se encontró el servicio/);
  assert.match(formatHistoryErrorMessage(403, "Forbidden"), /Solo una cuenta con rol Administrador/);
  assert.match(formatHistoryErrorMessage(404, "Invalid page."), /página solicitada no existe/);
  assert.match(formatHistoryErrorMessage(null, "Failed to fetch"), /No se pudo conectar/);
  assert.equal(formatHistoryErrorMessage(500, "", "export"), "No se pudo exportar el archivo CSV.");
});
