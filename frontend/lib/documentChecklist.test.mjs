// Lote 9 (DS-57): documentos para el cierre y alertas. Ejecutar desde frontend/: npm test
import { test } from "node:test";
import assert from "node:assert/strict";
import {
  MAX_REJECTION_REASON,
  countByKind,
  expirationText,
  filterAlerts,
  rejectionReasonProblem,
  reviewActions,
  stateTone,
} from "./documentChecklist.ts";

test("rejectionReasonProblem exige motivo y respeta el máximo", () => {
  assert.equal(rejectionReasonProblem("   "), "Indica el motivo del rechazo.");
  assert.equal(rejectionReasonProblem("x".repeat(MAX_REJECTION_REASON)), "");
  assert.equal(rejectionReasonProblem(` ${"x".repeat(MAX_REJECTION_REASON)} `), "");
  assert.equal(rejectionReasonProblem("x".repeat(MAX_REJECTION_REASON + 1)), "Hasta 1000 caracteres.");
});

test("reviewActions ofrece lo que todavía no es la decisión actual", () => {
  assert.deepEqual(reviewActions("PENDIENTE"), { canApprove: true, canReject: true });
  assert.deepEqual(reviewActions("APROBADO"), { canApprove: false, canReject: true });
  assert.deepEqual(reviewActions("RECHAZADO"), { canApprove: true, canReject: false });
  assert.deepEqual(reviewActions(null), { canApprove: false, canReject: false });
});

test("expirationText usa los días que calculó el servidor", () => {
  assert.equal(expirationText(null), "");
  assert.equal(expirationText(-3), "Venció hace 3 días");
  assert.equal(expirationText(-1), "Venció ayer");
  assert.equal(expirationText(0), "Vence hoy");
  assert.equal(expirationText(1), "Vence mañana");
  assert.equal(expirationText(30), "Vence en 30 días");
});

test("stateTone: rojo lo que bloquea por decisión o fecha, ámbar lo que espera", () => {
  assert.equal(stateTone("rejected"), "red");
  assert.equal(stateTone("expired"), "red");
  assert.equal(stateTone("pending"), "amber");
  assert.equal(stateTone("expiring"), "amber");
  assert.equal(stateTone("missing"), "slate");
  assert.equal(stateTone("ok"), "green");
});

test("countByKind y filterAlerts", () => {
  const alerts = [{ kind: "expired" }, { kind: "missing" }, { kind: "missing" }];
  assert.deepEqual(countByKind(alerts), { "": 3, expired: 1, missing: 2 });
  assert.equal(filterAlerts(alerts, "missing").length, 2);
  assert.equal(filterAlerts(alerts, "").length, 3);
  assert.equal(filterAlerts(alerts, "pending").length, 0);
});
