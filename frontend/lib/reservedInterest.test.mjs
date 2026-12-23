// Lote 10, ampliación (DS-59): Lista de interesados. Ejecutar desde frontend/: npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  RELEASE_NOTICE_EMAIL_REQUIRED,
  emptyReservedInterest,
  releaseNoticeSummary,
  reservedErrorsFrom,
  reservedRequiredErrors,
} from "./reservedInterest.ts";

const fullForm = () => ({ ...emptyReservedInterest({ full_name: "Rosa", phone: "0981112233" }), privacy_accepted: true });

test("emptyReservedInterest no trae casilla de novedades ni aviso marcado", () => {
  const form = emptyReservedInterest({ full_name: "Rosa", email: "rosa@correo.ec" });
  assert.equal(form.release_notice, false);
  assert.equal(form.privacy_accepted, false);
  assert.equal("email_opt_in" in form, false);
  assert.equal(form.email, "rosa@correo.ec");
});

test("reservedRequiredErrors pide nombre y LOPDP, y correo solo con la casilla de aviso", () => {
  assert.deepEqual(reservedRequiredErrors(fullForm()), {});
  assert.deepEqual(reservedRequiredErrors({ ...fullForm(), release_notice: true }), { email: RELEASE_NOTICE_EMAIL_REQUIRED });
  assert.deepEqual(reservedRequiredErrors({ ...fullForm(), release_notice: true, email: "rosa@correo.ec" }), {});
  const empty = reservedRequiredErrors(emptyReservedInterest());
  assert.ok(empty.full_name);
  assert.ok(empty.privacy_accepted);
});

test("reservedErrorsFrom traduce 404, 429, sin respuesta y errores por campo", () => {
  assert.match(reservedErrorsFrom(404, {}, "x").general, /ya no recibe/);
  assert.match(reservedErrorsFrom(429, {}, "x").general, /Espera un momento/);
  assert.match(reservedErrorsFrom(0, null, "x").general, /Intenta nuevamente/);
  assert.deepEqual(reservedErrorsFrom(400, { email: ["Ingresa un correo válido."] }, "x"), { email: "Ingresa un correo válido." });
  assert.deepEqual(reservedErrorsFrom(400, { otro: "?" }, "Error del servidor"), { general: "Error del servidor" });
});

test("releaseNoticeSummary dice a quién se avisó y a quién llamar", () => {
  const format = () => "21 dic 2026";
  assert.match(releaseNoticeSummary({ status: "LISTA_INTERESADOS", release_notice_email: "", release_notified_at: null }, format), /llámalo/);
  assert.match(releaseNoticeSummary({ status: "LISTA_INTERESADOS", release_notice_email: "rosa@correo.ec", release_notified_at: null }, format), /Pidió aviso.*rosa@correo\.ec/);
  assert.match(releaseNoticeSummary({ status: "CONTACTO_INICIAL", release_notice_email: "rosa@correo.ec", release_notified_at: "2026-12-21T15:00:00Z" }, format), /Se le avisó.*21 dic 2026/);
  assert.equal(releaseNoticeSummary({ status: "CONTACTO_INICIAL", release_notice_email: "", release_notified_at: null }, format), null);
});

test("los textos visibles no llevan códigos de HU ni RF (DT-168)", async () => {
  const texts = await import("./reservedInterest.ts");
  for (const value of Object.values(texts)) {
    if (typeof value === "string") assert.doesNotMatch(value, /\b(HU|RF|DS|DT)-\d/);
  }
});
