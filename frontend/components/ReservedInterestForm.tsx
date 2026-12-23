"use client";

// P-07 con el inmueble Reservado (HU-13, RF-03, DS-59): canal exclusivo para quedar en la Lista
// de interesados. Pide nombre, celular de Ecuador (DS-28), correo opcional, mensaje opcional y
// la aceptación de la política de privacidad (LOPDP). La única casilla de correo es "Avísame
// por correo si se libera" (consentimiento propio, D4), que exige el correo. El contacto
// directo y las visitas siguen bloqueados: este formulario no los ofrece. La respuesta del
// servidor es siempre la misma y no revela si la persona ya estaba en la lista.

import { useState } from "react";
import AutoGrowTextarea from "@/components/AutoGrowTextarea";
import { ApiError } from "@/lib/api";
import { registerInterest } from "@/lib/opportunities";
import { MAX_INTEREST_MESSAGE } from "@/lib/opportunityPipeline";
import { contactPhoneError } from "@/lib/propertyDetail";
import {
  RELEASE_NOTICE_LABEL,
  RESERVED_FORM_INTRO,
  RESERVED_FORM_TITLE,
  emptyReservedInterest,
  reservedErrorsFrom,
  reservedRequiredErrors,
  type ReservedFieldErrors,
} from "@/lib/reservedInterest";
import type { ReservedInterestPayload } from "@/types/opportunity";

export default function ReservedInterestForm({ propertyId }: { propertyId: number }) {
  const [form, setForm] = useState<ReservedInterestPayload>(() => emptyReservedInterest());
  const [errors, setErrors] = useState<ReservedFieldErrors>({});
  const [sending, setSending] = useState(false);
  const [done, setDone] = useState("");

  function update<K extends keyof ReservedInterestPayload>(key: K, value: ReservedInterestPayload[K]) {
    setForm((previous) => ({ ...previous, [key]: value }));
  }

  async function submit(event: React.FormEvent) {
    event.preventDefault();
    const missing = reservedRequiredErrors(form);
    const phoneError = contactPhoneError(form.phone);
    if (phoneError) missing.phone = phoneError;
    setErrors(missing);
    if (Object.keys(missing).length > 0) return;

    setSending(true);
    try {
      const result = await registerInterest(propertyId, form);
      setDone(result.detail);
      setForm(emptyReservedInterest(form));
    } catch (err) {
      setErrors(err instanceof ApiError
        ? reservedErrorsFrom(err.status, err.body, err.message)
        : reservedErrorsFrom(0, null, ""));
    } finally {
      setSending(false);
    }
  }

  const fieldClass =
    "mt-1 w-full rounded-lg border border-slate-300 px-3 py-2 text-sm text-slate-900 focus:border-blue-600 focus:outline-none";

  if (done) {
    return (
      <section className="mt-6 rounded-xl border border-green-200 bg-green-50 p-5" aria-live="polite">
        <h2 className="text-lg font-bold text-green-900">¡Gracias!</h2>
        <p className="mt-1 text-sm text-green-900">{done}</p>
        <button type="button" onClick={() => setDone("")}
          className="mt-3 min-h-11 text-sm font-semibold text-green-800 underline hover:text-green-950">
          Enviar otro mensaje
        </button>
      </section>
    );
  }

  return (
    <form onSubmit={submit} noValidate aria-labelledby="reserved-interest-title"
      className="mt-6 rounded-xl border border-amber-200 bg-amber-50 p-5">
      <h2 id="reserved-interest-title" className="text-lg font-bold text-slate-900">{RESERVED_FORM_TITLE}</h2>
      <p className="mt-1 text-sm text-slate-700">{RESERVED_FORM_INTRO}</p>

      {errors.general && (
        <p role="alert" className="mt-3 rounded-lg border border-amber-300 bg-white p-3 text-sm text-amber-900">
          {errors.general}
        </p>
      )}

      <div className="mt-4 grid gap-4 sm:grid-cols-2">
        <label className="block text-sm font-medium text-slate-800">
          Nombre completo
          <input type="text" autoComplete="name" maxLength={150} value={form.full_name}
            onChange={(e) => update("full_name", e.target.value)}
            aria-invalid={Boolean(errors.full_name)} className={fieldClass} />
          {errors.full_name && <span className="mt-1 block text-xs text-red-700">{errors.full_name}</span>}
        </label>
        <label className="block text-sm font-medium text-slate-800">
          Celular
          <input type="tel" autoComplete="tel" placeholder="09XXXXXXXX" value={form.phone}
            onChange={(e) => update("phone", e.target.value)}
            onBlur={() => setErrors((previous) => ({ ...previous, phone: contactPhoneError(form.phone) }))}
            aria-invalid={Boolean(errors.phone)}
            aria-describedby={errors.phone ? "reserved-phone-error" : undefined}
            className={fieldClass} />
          {errors.phone && <span id="reserved-phone-error" role="alert" className="mt-1 block text-xs text-red-700">{errors.phone}</span>}
        </label>
        <label className="block text-sm font-medium text-slate-800 sm:col-span-2">
          Correo (opcional)
          <input type="email" autoComplete="email" value={form.email}
            onChange={(e) => update("email", e.target.value)}
            aria-invalid={Boolean(errors.email)} className={fieldClass} />
          {errors.email && <span className="mt-1 block text-xs text-red-700">{errors.email}</span>}
        </label>
        <label className="block text-sm font-medium text-slate-800 sm:col-span-2">
          Mensaje (opcional)
          <AutoGrowTextarea value={form.message} onValueChange={(value) => update("message", value)}
            maxLength={MAX_INTEREST_MESSAGE} invalid={Boolean(errors.message)}
            placeholder="Por ejemplo: me interesa si se libera." />
          {errors.message && <span className="block text-xs text-red-700">{errors.message}</span>}
        </label>
      </div>

      <label className="mt-2 flex items-start gap-2 text-sm text-slate-800">
        <input type="checkbox" checked={form.release_notice}
          onChange={(e) => update("release_notice", e.target.checked)} className="mt-0.5" />
        <span>{RELEASE_NOTICE_LABEL}</span>
      </label>
      <label className="mt-3 flex items-start gap-2 text-sm text-slate-800">
        <input type="checkbox" checked={form.privacy_accepted}
          onChange={(e) => update("privacy_accepted", e.target.checked)}
          aria-invalid={Boolean(errors.privacy_accepted)} className="mt-0.5" />
        <span>Acepto la política de privacidad (LOPDP) y el tratamiento de mis datos para que el asesor me contacte y, si lo pedí, me avise por correo.</span>
      </label>
      {errors.privacy_accepted && <p className="mt-1 text-xs text-red-700">{errors.privacy_accepted}</p>}

      <button type="submit" disabled={sending}
        className="mt-5 min-h-11 w-full rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-800 disabled:opacity-60 sm:w-auto">
        {sending ? "Enviando…" : "Quiero estar en la lista"}
      </button>
    </form>
  );
}
