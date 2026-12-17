// Lote 4 (P-07 e I-06A): lógica pura de HU-15, HU-29 y HU-30. Ejecutar desde frontend/:
// npm test   (equivale a: node --test "lib/**/*.test.mjs")
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  buildTimeline,
  buildWhatsAppLink,
  documentFileProblem,
  ecuadorToday,
  groupDocumentVersions,
  isNotFutureDate,
  isPositiveAmount,
  pipelineSteps,
} from "./opportunityPipeline.ts";

test("pipelineSteps marca las etapas hechas, la actual y las siguientes", () => {
  // Lote 7 (DS-53): secuencia completa de RF-06, con Reservada y Evaluación documental.
  const { inPipeline, steps } = pipelineSteps("EN_NEGOCIACION");
  assert.equal(inPipeline, true);
  assert.deepEqual(steps.map((step) => step.state), ["done", "done", "current", "upcoming", "upcoming", "upcoming"]);
  assert.deepEqual(
    steps.map((step) => step.status),
    ["CONTACTO_INICIAL", "VISITA_PROGRAMADA", "EN_NEGOCIACION", "RESERVADA", "EVALUACION_DOCUMENTAL", "PENDIENTE_CIERRE"],
  );
  assert.deepEqual(
    pipelineSteps("RESERVADA").steps.map((step) => step.state),
    ["done", "done", "done", "current", "upcoming", "upcoming"],
  );
});

test("pipelineSteps no marca etapas si el estado está fuera de la secuencia", () => {
  for (const status of ["CIERRE", "LISTA_INTERESADOS", "PERDIDA"]) {
    const { inPipeline, steps } = pipelineSteps(status);
    assert.equal(inPipeline, false);
    assert.ok(steps.every((step) => step.state === "upcoming"));
  }
});

test("buildWhatsAppLink usa solo dígitos y prellena título, código y enlace", () => {
  const link = buildWhatsAppLink(
    "593997654321",
    "Casa en Cumbayá",
    12,
    "https://urbanex.test/properties/12",
  );
  assert.ok(link.startsWith("https://wa.me/593997654321?text="));
  const text = decodeURIComponent(link.split("?text=")[1]);
  assert.equal(
    text,
    'Hola, me interesa la propiedad "Casa en Cumbayá" (código #12) que vi en Urbanex. https://urbanex.test/properties/12',
  );
  const withoutUrl = decodeURIComponent(
    buildWhatsAppLink("+593 99 765 4321", "X", 1).split("?text=")[1],
  );
  assert.equal(withoutUrl, 'Hola, me interesa la propiedad "X" (código #1) que vi en Urbanex.');
});

test("isPositiveAmount acepta montos mayores que 0 con hasta 2 decimales", () => {
  for (const ok of ["1", "142500", "142500.5", "142500.50", " 99.99 "]) {
    assert.equal(isPositiveAmount(ok), true, ok);
  }
  for (const bad of ["", "0", "0.00", "-5", "1.234", "abc", "1e5", "12,50"]) {
    assert.equal(isPositiveAmount(bad), false, bad);
  }
});

test("buildTimeline mezcla estados e interacciones, de la más reciente a la más antigua", () => {
  const history = [
    { id: 1, created_at: "2026-11-09T10:00:00Z" },
    { id: 2, created_at: "2026-11-09T12:00:00Z" },
  ];
  const interactions = [
    { id: 7, created_at: "2026-11-09T11:00:00Z" },
    { id: 8, created_at: "2026-11-09T12:00:00Z" },
  ];
  const keys = buildTimeline(history, interactions).map((item) => item.key);
  assert.deepEqual(keys, ["s-2", "i-8", "i-7", "s-1"]);
});

test("buildTimeline suma los documentos de la propiedad en orden cronológico (HU-33)", () => {
  const history = [{ id: 1, created_at: "2026-11-09T10:00:00Z" }];
  const interactions = [{ id: 7, created_at: "2026-11-09T12:00:00Z" }];
  const documents = [
    { id: "a", created_at: "2026-11-09T09:00:00Z" },
    { id: "b", created_at: "2026-11-09T12:00:00Z" },
  ];
  const keys = buildTimeline(history, interactions, documents).map((item) => item.key);
  // Con la misma hora, la interacción va antes que el documento.
  assert.deepEqual(keys, ["i-7", "d-b", "s-1", "d-a"]);
});

// Lote 7 (DS-53): HU-35 y HU-36.
test("ecuadorToday usa el día de Ecuador aunque en UTC ya sea mañana", () => {
  // 2026-11-29 03:00 UTC = 2026-11-28 22:00 en Ecuador (UTC-5).
  assert.equal(ecuadorToday(new Date("2026-11-29T03:00:00Z")), "2026-11-28");
});

test("isNotFutureDate acepta hoy y fechas pasadas, y rechaza futuras o inválidas (HU-35)", () => {
  const today = "2026-11-28";
  for (const ok of ["2026-11-28", "2026-11-01", "2025-02-28"]) {
    assert.equal(isNotFutureDate(ok, today), true, ok);
  }
  for (const bad of ["2026-11-29", "2027-01-01", "", "28/11/2026", "2026-02-30", "2026-13-01"]) {
    assert.equal(isNotFutureDate(bad, today), false, bad);
  }
});

test("documentFileProblem acepta PDF o imagen hasta 20 MB (HU-36, RF-10)", () => {
  assert.equal(documentFileProblem({ size: 1024, type: "application/pdf" }), "");
  assert.equal(documentFileProblem({ size: 20 * 1024 * 1024, type: "image/png" }), "");
  assert.match(documentFileProblem(null), /archivo/);
  assert.match(documentFileProblem({ size: 10, type: "application/msword" }), /PDF/);
  assert.match(documentFileProblem({ size: 20 * 1024 * 1024 + 1, type: "image/jpeg" }), /20 MB/);
});

test("groupDocumentVersions deja la vigente arriba y las anteriores de la más nueva a la más vieja", () => {
  const doc = (id, doc_type, doc_type_display, version, is_current_version) => ({
    id, doc_type, doc_type_display, version, is_current_version,
  });
  const groups = groupDocumentVersions([
    doc("e1", "ESCRITURA", "Escrituras", 1, false),
    doc("g1", "GRAVAMENES", "Certificado de gravámenes", 1, true),
    doc("e3", "ESCRITURA", "Escrituras", 3, true),
    doc("e2", "ESCRITURA", "Escrituras", 2, false),
  ]);
  assert.deepEqual(groups.map((group) => group.docType), ["GRAVAMENES", "ESCRITURA"]);
  const deeds = groups[1];
  assert.equal(deeds.current.id, "e3");
  assert.deepEqual(deeds.previous.map((row) => row.version), [2, 1]);
  assert.deepEqual(groups[0].previous, []);
});

// Lote 8 (DS-54): validaciones y vista previa del recuadro de cierre del admin.
// Se importan aquí, al final, para no tocar el bloque de imports de arriba.
const { MAX_ADMIN_REASON, centsToText, commissionPreview, isPercent, priceDiffers } = await import(
  "./opportunityPipeline.ts"
);

test("isPercent: comisión total > 0 y hasta 100; captador de 0 a 100; hasta 2 decimales", () => {
  for (const ok of ["3", "2.5", "0.01", "100", " 50 "]) {
    assert.equal(isPercent(ok), true, ok);
  }
  for (const bad of ["0", "100.01", "101", "abc", "3.555", "", "-1", "1e2"]) {
    assert.equal(isPercent(bad), false, bad);
  }
  assert.equal(isPercent("0", { allowZero: true }), true);
  assert.equal(isPercent("150", { allowZero: true }), false);
});

test("priceDiffers pide motivo solo si el precio confirmado cambia", () => {
  assert.equal(priceDiffers("182000", "182000.00"), false);
  assert.equal(priceDiffers("182000.00", "182000.00"), false);
  assert.equal(priceDiffers("180000", "182000.00"), true);
  assert.equal(priceDiffers("182000.01", "182000.00"), true);
  assert.equal(priceDiffers("abc", "182000.00"), false);
  assert.equal(priceDiffers("0", "182000.00"), false);
  assert.equal(priceDiffers("180000", null), false);
});

test("commissionPreview calcula en centavos y redondea la mitad hacia arriba, como el backend", () => {
  // 3 % de 140.000 = 4.200; el captador 50 % = 2.100; el asesor recibe el resto.
  assert.deepEqual(commissionPreview("140000", "3", "50"), { total: 420000, listing: 210000, agent: 210000 });
  // 1.000,50 × 3,33 % = 33,31665 → 33,32; la mitad de 33,32 es 16,66.
  assert.deepEqual(commissionPreview("1000.50", "3.33", "50"), { total: 3332, listing: 1666, agent: 1666 });
  // 3 % de 1.111 = 33,33; la mitad es 16,665 → 16,67 para el captador y 16,66 para el asesor.
  assert.deepEqual(commissionPreview("1111", "3", "50"), { total: 3333, listing: 1667, agent: 1666 });
  assert.equal(commissionPreview("1000", "3.333", "50"), null); // más de 2 decimales: no se calcula
  assert.deepEqual(commissionPreview("100", "10", "0"), { total: 1000, listing: 0, agent: 1000 });
  assert.equal(commissionPreview("0", "3", "50"), null);
  assert.equal(commissionPreview("140000", "0", "50"), null);
  assert.equal(commissionPreview("140000", "3", "101"), null);
});

test("centsToText y el límite del motivo", () => {
  assert.equal(centsToText(420000), "4200.00");
  assert.equal(centsToText(1667), "16.67");
  assert.equal(centsToText(0), "0.00");
  assert.equal(MAX_ADMIN_REASON, 1000);
});
