"use client";

// Lote 10 (DS-58): recordatorios de seguimiento (HU-32).
// - Sin opportunityId (panel del asesor, I-03): los recordatorios activos del usuario, con el
//   contador. El admin ve aquí solo los suyos; la vista global del equipo queda para después.
// - Con opportunityId (I-06A): los activos de esa oportunidad (asesor asignado o admin).
// Cada uno muestra el tipo en palabras, el mensaje, la fecha, el enlace a la oportunidad y el
// botón "Atender". Lo ajeno responde 404 y uno ya atendido 400; aquí se muestran en palabras.
// Los crea el comando generate_reminders (a mano por ahora, D-06) y, al abrir una oportunidad,
// la "Nueva asignación".

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ApiError, authFetch } from "@/lib/api";
import {
  REMINDER_TONES,
  attendErrorText,
  counterText,
  extraLink,
  formatReminderDate,
  opportunityCounterText,
  withoutReminder,
} from "@/lib/reminders";
import type { Reminder, ReminderListResponse } from "@/types/reminder";

const BASE = "/api/opportunities/reminders/";

type Loaded = { key: number; reminders: Reminder[] | null; error: string };

// spacing: margen exterior; I-06A ya separa sus secciones con space-y-6 y pasa "".
export default function RemindersPanel({ opportunityId, spacing = "mb-6" }: { opportunityId?: number; spacing?: string }) {
  const router = useRouter();
  const [reload, setReload] = useState(0);
  const [loaded, setLoaded] = useState<Loaded | null>(null);
  const [busyId, setBusyId] = useState<number | null>(null);
  const [actionError, setActionError] = useState("");

  const loading = loaded?.key !== reload;
  const reminders = loading ? null : loaded?.reminders ?? null;
  const inOpportunity = opportunityId !== undefined;

  const handleAuthError = useCallback(
    (err: unknown) => {
      if (err instanceof ApiError && err.status === 401) {
        router.replace("/login");
        return true;
      }
      return false;
    },
    [router],
  );

  useEffect(() => {
    if (!sessionStorage.getItem("access")) return;
    let isActive = true;
    const key = reload;
    const query = inOpportunity ? `?opportunity=${opportunityId}` : "";
    authFetch<ReminderListResponse>(`${BASE}${query}`)
      .then((response) => {
        if (isActive) setLoaded({ key, reminders: response.results, error: "" });
      })
      .catch((err) => {
        if (!isActive || handleAuthError(err)) return;
        setLoaded({ key, reminders: null, error: "No se pudieron cargar los recordatorios." });
      });
    return () => {
      isActive = false;
    };
  }, [reload, opportunityId, inOpportunity, handleAuthError]);

  async function attend(reminder: Reminder) {
    setBusyId(reminder.id);
    setActionError("");
    try {
      await authFetch<Reminder>(`${BASE}${reminder.id}/attend/`, { method: "POST" });
      setLoaded((current) =>
        current && current.reminders
          ? { ...current, reminders: withoutReminder(current.reminders, reminder.id) }
          : current,
      );
    } catch (err) {
      if (handleAuthError(err)) return;
      const status = err instanceof ApiError ? err.status : null;
      setActionError(attendErrorText(status, err instanceof Error ? err.message : ""));
    } finally {
      setBusyId(null);
    }
  }

  const count = reminders?.length ?? 0;

  return (
    <section className={`${spacing} rounded-xl border border-slate-200 bg-white p-5 shadow-sm`} aria-labelledby="reminders-title">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <h2 id="reminders-title" className="flex items-center gap-2 text-lg font-bold text-slate-900">
          Recordatorios
          {reminders && count > 0 && (
            <span className="rounded-full bg-blue-700 px-2.5 py-0.5 text-xs font-semibold text-white" aria-label={counterText(count)}>
              {count}
            </span>
          )}
        </h2>
        <button
          type="button"
          onClick={() => setReload((value) => value + 1)}
          className="text-sm font-semibold text-blue-700 hover:underline"
        >
          Actualizar
        </button>
      </div>

      {loading && <p className="mt-3 animate-pulse text-sm text-slate-600">Cargando recordatorios...</p>}
      {loaded?.error && !loading && (
        <p role="alert" className="mt-3 rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-700">{loaded.error}</p>
      )}
      {actionError && (
        <p role="alert" className="mt-3 rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-700">{actionError}</p>
      )}

      {reminders && (
        <>
          <p className="mt-1 text-sm text-slate-600">{inOpportunity ? opportunityCounterText(count) : counterText(count)}</p>
          {count > 0 && (
            <ul className="mt-4 space-y-3">
              {reminders.map((reminder) => {
                const link = extraLink(reminder.reminder_type);
                return (
                  <li key={reminder.id} className="flex flex-col gap-3 rounded-lg border border-slate-200 p-4 sm:flex-row sm:items-start sm:justify-between">
                    <div className="min-w-0 space-y-1">
                      <div className="flex flex-wrap items-center gap-2">
                        <span className={`rounded-full border px-2.5 py-0.5 text-xs font-semibold ${REMINDER_TONES[reminder.reminder_type]}`}>
                          {reminder.reminder_type_display}
                        </span>
                        <span className="text-xs text-slate-500">{formatReminderDate(reminder.created_at)}</span>
                      </div>
                      <p className="break-words text-sm text-slate-800">{reminder.message}</p>
                      <div className="flex flex-wrap gap-x-4 gap-y-1 text-sm">
                        {!inOpportunity && (
                          <Link href={`/dashboard/opportunities/${reminder.opportunity.id}`} className="font-semibold text-blue-700 hover:underline">
                            Ver oportunidad #{reminder.opportunity.id} ({reminder.opportunity.status_display})
                          </Link>
                        )}
                        {link && (
                          <Link href={link.href} className="font-semibold text-blue-700 hover:underline">
                            {link.label}
                          </Link>
                        )}
                      </div>
                    </div>
                    <button
                      type="button"
                      onClick={() => attend(reminder)}
                      disabled={busyId !== null}
                      className="shrink-0 rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-800 disabled:cursor-not-allowed disabled:opacity-60"
                    >
                      {busyId === reminder.id ? "Guardando..." : "Atender"}
                    </button>
                  </li>
                );
              })}
            </ul>
          )}
        </>
      )}
    </section>
  );
}
