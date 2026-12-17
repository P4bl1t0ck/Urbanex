"use client";

// Lote 8 (DS-54), A-03 dentro de I-06A: panel del administrador para confirmar el cierre,
// registrar el acuerdo de comisión, devolver la oportunidad al asesor, revertir la reserva y
// reabrir un cierre. La página solo lo monta para el admin y cuando el servidor envía `closing`
// (al asesor le llega null); los permisos los vuelve a aplicar la API (403 o 404).

import { useState } from "react";
import AutoGrowTextarea from "@/components/AutoGrowTextarea";
import Dialog from "@/components/Dialog";
import { ApiError } from "@/lib/api";
import {
  confirmClosing,
  registerCommission,
  reopenClosing,
  returnToAgent,
  revertReservation,
} from "@/lib/opportunities";
import {
  MAX_ADMIN_REASON,
  centsToText,
  commissionPreview,
  isPercent,
  isPositiveAmount,
  priceDiffers,
} from "@/lib/opportunityPipeline";
import type { ClosingInfo, OpportunityDetail } from "@/types/opportunity";

type Props = {
  data: OpportunityDetail;
  closing: ClosingInfo;
  onUpdated: (detail: OpportunityDetail, notice: string) => void;
  onAuthError: (err: unknown) => boolean;
  onConflict: () => void; // 409: el estado cambió; la página recarga el detalle
};

type ReasonAction = "return" | "revert" | "reopen";

const REASON_ACTIONS: Record<
  ReasonAction,
  { title: string; confirm: string; tone: "primary" | "danger" | "warning"; explain: string; done: string }
> = {
  return: {
    title: "Devolver al asesor",
    confirm: "Devolver",
    tone: "warning",
    explain:
      'La oportunidad vuelve a "Evaluación documental" para que el asesor complete lo que falta. La reserva y el abono se mantienen. El asesor recibe un correo con el motivo.',
    done: 'La oportunidad volvió a "Evaluación documental" y se avisó al asesor.',
  },
  revert: {
    title: "Revertir la reserva",
    confirm: "Revertir reserva",
    tone: "danger",
    explain:
      'La oportunidad pasa a "Perdida", el inmueble vuelve a Disponible y el abono deja de estar vigente (no se borra). Las demás oportunidades del inmueble se descongelan. Es definitivo.',
    done: 'Reserva revertida: la oportunidad quedó "Perdida" y el inmueble Disponible.',
  },
  reopen: {
    title: "Reabrir el cierre",
    confirm: "Reabrir",
    tone: "warning",
    explain:
      'La oportunidad vuelve a "Reservada" y el inmueble a Reservado, con el mismo abono. El historial del cierre se conserva. No se avisa a la lista de interesados. El asesor recibe un correo con el motivo.',
    done: 'Cierre reabierto: la oportunidad volvió a "Reservada" y el inmueble a Reservado.',
  },
};

const inputClass =
  "mt-1 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 focus:border-blue-600 focus:outline-none";

function formatMoney(value: string) {
  return Number(value).toLocaleString("es-EC", { style: "currency", currency: "USD" });
}

function formatPercent(value: string) {
  return `${Number(value).toLocaleString("es-EC", { maximumFractionDigits: 2 })} %`;
}

function errorsOf(error: unknown): Record<string, string> {
  if (!(error instanceof ApiError) || !error.body || typeof error.body !== "object" || Array.isArray(error.body)) {
    return { detail: error instanceof Error ? error.message : "No se pudo guardar." };
  }
  const result: Record<string, string> = {};
  for (const [key, value] of Object.entries(error.body as Record<string, unknown>)) {
    if (key === "code") continue;
    result[key] = Array.isArray(value) ? String(value[0]) : String(value);
  }
  return Object.keys(result).length ? result : { detail: error.message };
}

export default function ClosingAdminPanel({ data, closing, onUpdated, onAuthError, onConflict }: Props) {
  const soldLabel = closing.operation === "arriendo" ? "Arrendado" : "Vendido";

  // Confirmar el cierre: el precio parte del que registró el asesor.
  const [price, setPrice] = useState(data.agreed_final_price ?? "");
  const [correction, setCorrection] = useState("");
  const [closingErrors, setClosingErrors] = useState<Record<string, string>>({});
  const [confirmingClose, setConfirmingClose] = useState(false);

  // Acuerdo de comisión.
  const [commission, setCommission] = useState({ commission_percent: "", listing_agent_percent: "", notes: "" });
  const [commissionErrors, setCommissionErrors] = useState<Record<string, string>>({});
  const [confirmingCommission, setConfirmingCommission] = useState(false);

  // Devolver, revertir o reabrir: un mismo diálogo con motivo obligatorio.
  const [reasonAction, setReasonAction] = useState<ReasonAction | null>(null);
  const [reason, setReason] = useState("");
  const [reasonError, setReasonError] = useState("");

  const [busy, setBusy] = useState(false);

  const corrected = priceDiffers(price, data.agreed_final_price);
  const base = closing.admin_confirmed_price ?? "";
  const preview = commissionPreview(base, commission.commission_percent, commission.listing_agent_percent);
  const anyAction =
    closing.can_confirm_closing ||
    closing.can_register_commission ||
    closing.can_return_to_agent ||
    closing.can_revert_reservation ||
    closing.can_reopen;

  async function run(action: () => Promise<OpportunityDetail>, notice: string, onError: (err: unknown) => void) {
    setBusy(true);
    try {
      onUpdated(await action(), notice);
      return true;
    } catch (err) {
      if (onAuthError(err)) return false;
      onError(err);
      if (err instanceof ApiError && err.status === 409) onConflict();
      return false;
    } finally {
      setBusy(false);
    }
  }

  function validateClosing() {
    const missing: Record<string, string> = {};
    if (!isPositiveAmount(price)) missing.confirmed_price = "Indica el precio final (mayor que 0, hasta 2 decimales).";
    if (corrected && !correction.trim()) missing.correction_reason = "El precio cambió: indica el motivo de la corrección.";
    setClosingErrors(missing);
    return Object.keys(missing).length === 0;
  }

  async function submitClosing() {
    const directNotice = `Cierre confirmado: el inmueble quedó ${soldLabel}.`;
    const ok = await run(
      () => confirmClosing(data.id, { confirmed_price: price.trim(), correction_reason: corrected ? correction.trim() : "" }),
      closing.is_co_brokerage ? 'Precio confirmado: la oportunidad pasó a "Pendiente de comisión".' : directNotice,
      (err) => setClosingErrors(errorsOf(err)),
    );
    setConfirmingClose(false);
    if (ok) setCorrection("");
  }

  function validateCommission() {
    const missing: Record<string, string> = {};
    if (!isPercent(commission.commission_percent)) {
      missing.commission_percent = "Mayor que 0 y como máximo 100, hasta 2 decimales.";
    }
    if (!isPercent(commission.listing_agent_percent, { allowZero: true })) {
      missing.listing_agent_percent = "Entre 0 y 100, hasta 2 decimales.";
    }
    if (commission.notes.trim().length > MAX_ADMIN_REASON) missing.notes = `Hasta ${MAX_ADMIN_REASON} caracteres.`;
    setCommissionErrors(missing);
    return Object.keys(missing).length === 0;
  }

  async function submitCommission() {
    await run(
      () =>
        registerCommission(data.id, {
          commission_percent: commission.commission_percent.trim(),
          listing_agent_percent: commission.listing_agent_percent.trim(),
          notes: commission.notes.trim(),
        }),
      `Acuerdo de comisión registrado y cierre confirmado: el inmueble quedó ${soldLabel}.`,
      (err) => setCommissionErrors(errorsOf(err)),
    );
    setConfirmingCommission(false);
  }

  function openReason(action: ReasonAction) {
    setReasonAction(action);
    setReason("");
    setReasonError("");
  }

  async function submitReason() {
    if (!reasonAction) return;
    const text = reason.trim();
    if (!text) {
      setReasonError("Indica el motivo.");
      return;
    }
    const call = { return: returnToAgent, revert: revertReservation, reopen: reopenClosing }[reasonAction];
    const ok = await run(() => call(data.id, { reason: text }), REASON_ACTIONS[reasonAction].done, (err) => {
      const byField = errorsOf(err);
      setReasonError(byField.reason ?? byField.status ?? byField.detail ?? "No se pudo guardar.");
    });
    if (ok) setReasonAction(null);
  }

  const agreement = closing.commission_agreement;

  return (
    <section className="rounded-xl border-2 border-indigo-200 bg-white p-5 shadow-sm" aria-labelledby="closing-admin-title">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 id="closing-admin-title" className="text-lg font-bold text-slate-900">Cierre (administrador)</h2>
        <span className="rounded-full bg-indigo-50 px-3 py-1 text-xs font-semibold text-indigo-800">Solo administrador</span>
      </div>

      <dl className="mt-4 grid gap-x-6 gap-y-2 text-sm sm:grid-cols-2">
        <div>
          <dt className="inline text-slate-500">Operación: </dt>
          <dd className="inline font-medium text-slate-900">{closing.operation === "arriendo" ? "Arriendo" : "Venta"}</dd>
        </div>
        <div>
          <dt className="inline text-slate-500">Captador del inmueble: </dt>
          <dd className="inline font-medium text-slate-900">
            {closing.listing_agent ? closing.listing_agent.name : "Sin captador"}
            {closing.listing_agent && !closing.listing_agent.is_active && " (cuenta inactiva)"}
          </dd>
        </div>
        <div>
          <dt className="inline text-slate-500">Asesor de la oportunidad: </dt>
          <dd className="inline font-medium text-slate-900">{data.assigned_agent.name}</dd>
        </div>
        <div>
          <dt className="inline text-slate-500">Co-intermediación: </dt>
          <dd className="inline font-medium text-slate-900">{closing.is_co_brokerage ? "Sí (requiere acuerdo de comisión)" : "No"}</dd>
        </div>
        <div>
          <dt className="inline text-slate-500">Precio del asesor: </dt>
          <dd className="inline font-medium text-slate-900">{data.agreed_final_price ? formatMoney(data.agreed_final_price) : "—"}</dd>
        </div>
        {closing.admin_confirmed_price && (
          <div>
            <dt className="inline text-slate-500">Precio confirmado: </dt>
            <dd className="inline font-semibold text-slate-900">{formatMoney(closing.admin_confirmed_price)}</dd>
          </div>
        )}
        {closing.price_adjustment_reason && (
          <div className="sm:col-span-2">
            <dt className="inline text-slate-500">Motivo de la corrección: </dt>
            <dd className="inline break-words text-slate-900">{closing.price_adjustment_reason}</dd>
          </div>
        )}
        {data.closed_at && (
          <div>
            <dt className="inline text-slate-500">Cerrada el: </dt>
            <dd className="inline font-medium text-slate-900">
              {new Date(data.closed_at).toLocaleString("es-EC", { timeZone: "America/Guayaquil", dateStyle: "medium", timeStyle: "short" })}
            </dd>
          </div>
        )}
      </dl>

      {closing.blocked_reason && (
        <p role="status" className="mt-4 rounded-lg border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900">
          {closing.blocked_reason}
        </p>
      )}
      {/* Lote 9 (DS-57): sin los 5 documentos aprobados y vigentes no se cierra ni se registra la comisión */}
      {closing.documents_blocked_reason && (
        <p role="status" className="mt-4 rounded-lg border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900">
          {closing.documents_blocked_reason}{" "}
          <a href="#closing-docs-title" className="font-semibold underline">Ver documentos para el cierre</a>
        </p>
      )}

      {/* Acuerdo vigente (el último registrado), inmutable */}
      {agreement && (
        <div className="mt-4 rounded-lg border border-indigo-200 bg-indigo-50 p-4 text-sm text-indigo-950">
          <p className="font-semibold">Acuerdo de comisión</p>
          <dl className="mt-2 grid gap-x-6 gap-y-1 sm:grid-cols-2">
            <div>
              <dt className="inline text-indigo-800">Comisión: </dt>
              <dd className="inline font-semibold">
                {formatPercent(agreement.commission_percent)} de {formatMoney(agreement.base_price)} = {formatMoney(agreement.commission_amount)}
              </dd>
            </div>
            <div>
              <dt className="inline text-indigo-800">Captador ({agreement.listing_agent?.name ?? "—"}): </dt>
              <dd className="inline">
                {formatPercent(agreement.listing_agent_percent)} · {formatMoney(agreement.listing_agent_amount)}
              </dd>
            </div>
            <div>
              <dt className="inline text-indigo-800">Asesor ({agreement.opportunity_agent?.name ?? "—"}): </dt>
              <dd className="inline">
                {formatPercent(String(100 - Number(agreement.listing_agent_percent)))} · {formatMoney(agreement.opportunity_agent_amount)}
              </dd>
            </div>
            {agreement.notes && (
              <div className="sm:col-span-2">
                <dt className="inline text-indigo-800">Notas: </dt>
                <dd className="inline break-words">{agreement.notes}</dd>
              </div>
            )}
          </dl>
          <p className="mt-2 text-xs text-indigo-800">
            Registrado por {agreement.registered_by?.name ?? "—"} el{" "}
            {new Date(agreement.created_at).toLocaleString("es-EC", { timeZone: "America/Guayaquil", dateStyle: "medium", timeStyle: "short" })}.
            No se edita ni se borra.
          </p>
        </div>
      )}

      {/* Confirmar el cierre (Pendiente de cierre) */}
      {closing.can_confirm_closing && (
        <form
          noValidate
          onSubmit={(event) => {
            event.preventDefault();
            if (validateClosing()) setConfirmingClose(true);
          }}
          className="mt-5 grid gap-4 rounded-lg border border-blue-100 bg-blue-50/50 p-4 sm:grid-cols-2"
        >
          <p className="text-sm font-semibold text-slate-900 sm:col-span-2">Confirmar el cierre</p>
          {closingErrors.detail && <p role="alert" className="text-sm text-red-700 sm:col-span-2">{closingErrors.detail}</p>}
          {closingErrors.status && <p role="alert" className="text-sm text-red-700 sm:col-span-2">{closingErrors.status}</p>}
          <label className="block text-sm font-medium text-slate-800">
            Precio final confirmado (USD)
            <input
              type="text"
              inputMode="decimal"
              value={price}
              onChange={(e) => setPrice(e.target.value)}
              aria-invalid={Boolean(closingErrors.confirmed_price)}
              className={inputClass}
            />
            {closingErrors.confirmed_price && <span className="block text-xs text-red-700">{closingErrors.confirmed_price}</span>}
            <span className="mt-1 block text-xs text-slate-500">Si lo cambias, indica el motivo de la corrección.</span>
          </label>
          {corrected && (
            <label className="block text-sm font-medium text-slate-800 sm:col-span-2">
              Motivo de la corrección
              <AutoGrowTextarea
                value={correction}
                onValueChange={setCorrection}
                maxLength={MAX_ADMIN_REASON}
                invalid={Boolean(closingErrors.correction_reason)}
                className="mt-1"
              />
              {closingErrors.correction_reason && <span className="block text-xs text-red-700">{closingErrors.correction_reason}</span>}
            </label>
          )}
          <p className="text-xs text-slate-500 sm:col-span-2">
            {closing.is_co_brokerage
              ? 'El captador y el asesor son distintos: al confirmar, la oportunidad pasa a "Pendiente de comisión" y luego registras el acuerdo para cerrarla.'
              : `Al confirmar, la oportunidad pasa a "Cierre", el inmueble queda ${soldLabel} y las demás oportunidades del inmueble se cierran como "Perdida".`}
          </p>
          <button
            type="submit"
            disabled={busy}
            className="w-full rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-800 disabled:opacity-60 sm:col-span-2 sm:w-auto sm:justify-self-start"
          >
            Confirmar cierre
          </button>
        </form>
      )}

      {/* Registrar el acuerdo de comisión y cerrar (Pendiente de comisión) */}
      {closing.can_register_commission && (
        <form
          noValidate
          onSubmit={(event) => {
            event.preventDefault();
            if (validateCommission()) setConfirmingCommission(true);
          }}
          className="mt-5 grid gap-4 rounded-lg border border-indigo-100 bg-indigo-50/50 p-4 sm:grid-cols-2"
        >
          <p className="text-sm font-semibold text-slate-900 sm:col-span-2">Acuerdo de comisión por co-intermediación</p>
          {commissionErrors.detail && <p role="alert" className="text-sm text-red-700 sm:col-span-2">{commissionErrors.detail}</p>}
          {commissionErrors.status && <p role="alert" className="text-sm text-red-700 sm:col-span-2">{commissionErrors.status}</p>}
          <label className="block text-sm font-medium text-slate-800">
            Comisión total (% del precio confirmado)
            <input
              type="text"
              inputMode="decimal"
              placeholder="Ej.: 3"
              value={commission.commission_percent}
              onChange={(e) => setCommission({ ...commission, commission_percent: e.target.value })}
              aria-invalid={Boolean(commissionErrors.commission_percent)}
              className={inputClass}
            />
            {commissionErrors.commission_percent && (
              <span className="block text-xs text-red-700">{commissionErrors.commission_percent}</span>
            )}
          </label>
          <label className="block text-sm font-medium text-slate-800">
            Parte del captador (% de la comisión)
            <input
              type="text"
              inputMode="decimal"
              placeholder="Ej.: 50"
              value={commission.listing_agent_percent}
              onChange={(e) => setCommission({ ...commission, listing_agent_percent: e.target.value })}
              aria-invalid={Boolean(commissionErrors.listing_agent_percent)}
              className={inputClass}
            />
            {commissionErrors.listing_agent_percent && (
              <span className="block text-xs text-red-700">{commissionErrors.listing_agent_percent}</span>
            )}
            <span className="mt-1 block text-xs text-slate-500">El asesor de la oportunidad recibe el resto.</span>
          </label>
          <label className="block text-sm font-medium text-slate-800 sm:col-span-2">
            Notas (opcional)
            <AutoGrowTextarea
              value={commission.notes}
              onValueChange={(notes) => setCommission({ ...commission, notes })}
              maxLength={MAX_ADMIN_REASON}
              invalid={Boolean(commissionErrors.notes)}
              className="mt-1"
            />
            {commissionErrors.notes && <span className="block text-xs text-red-700">{commissionErrors.notes}</span>}
          </label>
          {preview && (
            <p className="rounded-lg bg-white p-3 text-sm text-slate-700 sm:col-span-2">
              Comisión: <span className="font-semibold">{formatMoney(centsToText(preview.total))}</span> · Captador (
              {closing.listing_agent?.name ?? "—"}): {formatMoney(centsToText(preview.listing))} · Asesor ({data.assigned_agent.name}):{" "}
              {formatMoney(centsToText(preview.agent))}. El servidor vuelve a calcular los montos.
            </p>
          )}
          <button
            type="submit"
            disabled={busy}
            className="w-full rounded-lg bg-indigo-700 px-4 py-2 text-sm font-semibold text-white hover:bg-indigo-800 disabled:opacity-60 sm:col-span-2 sm:w-auto sm:justify-self-start"
          >
            Registrar acuerdo y cerrar
          </button>
        </form>
      )}

      {/* Devolver, revertir o reabrir */}
      {(closing.can_return_to_agent || closing.can_revert_reservation || closing.can_reopen) && (
        <div className="mt-5 flex flex-wrap gap-3 border-t border-slate-100 pt-4">
          {closing.can_return_to_agent && (
            <button
              type="button"
              onClick={() => openReason("return")}
              className="rounded-lg border border-amber-300 px-4 py-2 text-sm font-semibold text-amber-800 hover:bg-amber-50"
            >
              Devolver al asesor
            </button>
          )}
          {closing.can_reopen && (
            <button
              type="button"
              onClick={() => openReason("reopen")}
              className="rounded-lg border border-amber-300 px-4 py-2 text-sm font-semibold text-amber-800 hover:bg-amber-50"
            >
              Reabrir el cierre
            </button>
          )}
          {closing.can_revert_reservation && (
            <button
              type="button"
              onClick={() => openReason("revert")}
              className="rounded-lg border border-red-300 px-4 py-2 text-sm font-semibold text-red-700 hover:bg-red-50"
            >
              Revertir la reserva
            </button>
          )}
        </div>
      )}
      {data.status === "CIERRE" && !closing.can_reopen && (
        <p className="mt-4 text-sm text-slate-600">El inmueble ya no está Vendido ni Arrendado: este cierre no se puede reabrir.</p>
      )}
      {!anyAction && data.status !== "CIERRE" && !closing.blocked_reason && !closing.documents_blocked_reason && (
        <p className="mt-4 text-sm text-slate-600">No hay acciones de cierre para este estado.</p>
      )}

      <Dialog
        open={confirmingClose}
        title="Confirmar el cierre"
        confirmLabel="Confirmar"
        busy={busy}
        onConfirm={submitClosing}
        onCancel={() => setConfirmingClose(false)}
      >
        <p>
          Precio final: <span className="font-semibold">{isPositiveAmount(price) ? formatMoney(price) : "—"}</span>
          {corrected && data.agreed_final_price && ` (el asesor registró ${formatMoney(data.agreed_final_price)})`}.
        </p>
        <p className="mt-2">
          {closing.is_co_brokerage
            ? 'Pasa a "Pendiente de comisión": falta el acuerdo de comisión.'
            : `Pasa a "Cierre", el inmueble queda ${soldLabel} y las demás oportunidades del inmueble se cierran como "Perdida".`}
        </p>
      </Dialog>

      <Dialog
        open={confirmingCommission}
        title="Registrar el acuerdo y cerrar"
        confirmLabel="Registrar y cerrar"
        busy={busy}
        onConfirm={submitCommission}
        onCancel={() => setConfirmingCommission(false)}
      >
        <p>El acuerdo no se puede editar ni borrar.</p>
        {preview && (
          <p className="mt-2">
            Comisión {formatMoney(centsToText(preview.total))}: captador {formatMoney(centsToText(preview.listing))} y asesor{" "}
            {formatMoney(centsToText(preview.agent))}.
          </p>
        )}
        <p className="mt-2">
          La oportunidad pasa a &quot;Cierre&quot;, el inmueble queda {soldLabel} y las demás oportunidades del inmueble se cierran como
          &quot;Perdida&quot;.
        </p>
      </Dialog>

      <Dialog
        open={reasonAction !== null}
        title={reasonAction ? REASON_ACTIONS[reasonAction].title : ""}
        confirmLabel={reasonAction ? REASON_ACTIONS[reasonAction].confirm : "Aceptar"}
        tone={reasonAction ? REASON_ACTIONS[reasonAction].tone : "primary"}
        busy={busy}
        onConfirm={submitReason}
        onCancel={() => setReasonAction(null)}
      >
        {reasonAction && <p>{REASON_ACTIONS[reasonAction].explain}</p>}
        <label className="mt-3 block text-sm font-medium text-slate-800">
          Motivo (obligatorio)
          <AutoGrowTextarea
            value={reason}
            onValueChange={setReason}
            maxLength={MAX_ADMIN_REASON}
            invalid={Boolean(reasonError)}
            className="mt-1"
          />
        </label>
        {reasonError && <p role="alert" className="mt-1 text-sm text-red-700">{reasonError}</p>}
      </Dialog>
    </section>
  );
}
