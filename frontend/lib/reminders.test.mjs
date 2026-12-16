// Lote 10 (DS-58): panel de recordatorios. Ejecutar desde frontend/: npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  DOCUMENT_ALERTS_PATH,
  REMINDER_TONES,
  attendErrorText,
  counterText,
  extraLink,
  formatReminderDate,
  opportunityCounterText,
  withoutReminder,
} from "./reminders.ts";

test("counterText cuenta en singular y plural", () => {
  assert.equal(counterText(0), "No tienes recordatorios pendientes.");
  assert.equal(counterText(1), "1 recordatorio pendiente");
  assert.equal(counterText(4), "4 recordatorios pendientes");
  assert.equal(opportunityCounterText(2), "2 recordatorios pendientes en esta oportunidad");
});

test("withoutReminder quita solo el atendido", () => {
  const list = [{ id: 1 }, { id: 2 }, { id: 3 }];
  assert.deepEqual(withoutReminder(list, 2).map((r) => r.id), [1, 3]);
  assert.equal(withoutReminder(list, 9).length, 3);
});

test("extraLink solo para documentos por vencer", () => {
  assert.deepEqual(extraLink("DOC_POR_VENCER"), { href: DOCUMENT_ALERTS_PATH, label: "Ver alertas de documentos" });
  for (const type of ["INACTIVIDAD", "VISITA_MANANA", "NUEVA_ASIGNACION"]) {
    assert.equal(extraLink(type), null);
  }
});

test("hay un color para cada uno de los 4 tipos", () => {
  assert.deepEqual(Object.keys(REMINDER_TONES).sort(), ["DOC_POR_VENCER", "INACTIVIDAD", "NUEVA_ASIGNACION", "VISITA_MANANA"]);
});

test("formatReminderDate usa la hora de Ecuador, no la de UTC", () => {
  // 17-dic 01:30 UTC = 16-dic 20:30 en Ecuador.
  const text = formatReminderDate("2026-12-17T01:30:00Z");
  assert.match(text, /16/);
  assert.match(text, /20:30|8:30/);
});

test("attendErrorText explica el 404 y muestra el 400 del servidor", () => {
  assert.equal(attendErrorText(404, ""), "Este recordatorio ya no está disponible. Actualiza la lista.");
  assert.equal(attendErrorText(400, "Este recordatorio ya fue atendido."), "Este recordatorio ya fue atendido.");
  assert.equal(attendErrorText(500, "x"), "No se pudo marcar como atendido. Intenta de nuevo.");
  assert.equal(attendErrorText(null, ""), "No se pudo marcar como atendido. Intenta de nuevo.");
});

test("los textos no muestran códigos de historias ni requisitos", () => {
  const texts = [counterText(0), counterText(3), opportunityCounterText(0), attendErrorText(404, ""), extraLink("DOC_POR_VENCER").label];
  for (const text of texts) assert.doesNotMatch(text, /\b(HU|RF|DS|DT)-\d+/);
});
