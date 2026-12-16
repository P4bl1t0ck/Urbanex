"use client";

// Lote 9 (DS-57): página "Alertas de documentos". Las calcula el servidor al consultar (sin tarea
// programada) con el día de Ecuador:
// - Oportunidades de venta desde Reservada: cada uno de los 5 documentos del cierre que falta,
//   está pendiente, rechazado o vencido, o que vence en 30 días o menos (incluido el día 30).
// - Inmuebles en captación, disponibles o reservados: el contrato de corretaje vencido o por vencer.
// El asesor ve las de sus oportunidades y las de sus inmuebles; el admin, todas. Se llega desde la
// cartera de oportunidades y desde I-06A; el enlace del menú queda para después (DT del lote 9).

import { useCallback, useEffect, useState } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { ApiError } from "@/lib/api";
import { ALERT_FILTERS, TONE_CLASSES, countByKind, filterAlerts, stateTone } from "@/lib/documentChecklist";
import { getDocumentAlerts } from "@/lib/opportunities";
import type { DocumentAlertKind, DocumentAlertsResponse } from "@/types/opportunity";

type Loaded = { key: number; data: DocumentAlertsResponse | null; error: string };

function formatDate(value: string) {
  return new Date(`${value}T12:00:00Z`).toLocaleDateString("es-EC", { timeZone: "UTC", dateStyle: "medium" });
}

export default function DocumentAlertsPage() {
  const router = useRouter();
  const [reload, setReload] = useState(0);
  const [loaded, setLoaded] = useState<Loaded | null>(null);
  const [kind, setKind] = useState<DocumentAlertKind | "">("");
  const [isAdmin, setIsAdmin] = useState(false);

  const loading = loaded?.key !== reload;
  const data = loading ? null : loaded?.data ?? null;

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
    if (!sessionStorage.getItem("access")) {
      router.replace("/login");
      return;
    }
    let isActive = true;
    const key = reload;
    getDocumentAlerts()
      .then((response) => {
        if (!isActive) return;
        // El rol solo cambia los textos; qué alertas llegan lo decide el servidor.
        setIsAdmin(sessionStorage.getItem("userRole") === "admin");
        setLoaded({ key, data: response, error: "" });
      })
      .catch((err) => {
        if (!isActive || handleAuthError(err)) return;
        setLoaded({ key, data: null, error: err instanceof Error ? err.message : "No se pudieron cargar las alertas." });
      });
    return () => {
      isActive = false;
    };
  }, [router, reload, handleAuthError]);

  const counts = data ? countByKind(data.alerts) : {};
  const visible = data ? filterAlerts(data.alerts, kind) : [];

  return (
    <main className="min-h-screen bg-slate-50 px-4 py-10 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-5xl space-y-6">
        <header className="flex flex-wrap items-end justify-between gap-4">
          <div>
            <Link href="/dashboard/opportunities" className="text-sm font-semibold text-blue-700 hover:underline">
              ← Volver a la cartera
            </Link>
            <p className="mt-4 text-sm font-semibold uppercase tracking-wider text-blue-700">Documentos</p>
            <h1 className="mt-1 text-3xl font-bold tracking-tight text-slate-900">Alertas de documentos</h1>
            <p className="mt-1 text-sm text-slate-600">
              {isAdmin
                ? "Todas las oportunidades en curso y todos los inmuebles activos."
                : "Tus oportunidades en curso y los inmuebles que captaste."}{" "}
              Se calculan al abrir esta página{data ? ` (hoy: ${formatDate(data.today)}, aviso a ${data.alert_days} días)` : ""}.
            </p>
          </div>
          <button
            type="button"
            onClick={() => setReload((value) => value + 1)}
            disabled={loading}
            className="rounded-lg border border-slate-300 bg-white px-4 py-2 text-sm font-semibold text-slate-800 shadow-sm hover:bg-slate-50 disabled:opacity-60"
          >
            Actualizar
          </button>
        </header>

        {loaded?.error && !loading && (
          <div role="alert" className="rounded-lg border border-red-200 bg-red-50 p-4 text-red-800">{loaded.error}</div>
        )}
        {loading && <p className="animate-pulse text-sm text-slate-600">Cargando alertas…</p>}

        {data && (
          <>
            <div role="group" aria-label="Filtrar alertas" className="flex flex-wrap gap-2">
              {ALERT_FILTERS.map((filter) => (
                <button
                  key={filter.value || "all"}
                  type="button"
                  aria-pressed={kind === filter.value}
                  onClick={() => setKind(filter.value)}
                  className={`rounded-full border px-3 py-1 text-sm font-semibold transition ${
                    kind === filter.value
                      ? "border-blue-700 bg-blue-700 text-white"
                      : "border-slate-300 bg-white text-slate-700 hover:bg-slate-50"
                  }`}
                >
                  {filter.label} ({counts[filter.value] ?? 0})
                </button>
              ))}
            </div>

            {visible.length === 0 ? (
              <p className="rounded-xl border border-slate-200 bg-white p-5 text-sm text-slate-600 shadow-sm">
                {data.count === 0 ? "No hay documentos con problemas ni por vencer." : "No hay alertas de este tipo."}
              </p>
            ) : (
              <ul className="space-y-3">
                {visible.map((alert) => (
                  <li
                    key={`${alert.kind}-${alert.doc_type}-${alert.opportunity?.id ?? "p"}-${alert.property.id}`}
                    className="rounded-xl border border-slate-200 bg-white p-4 text-sm shadow-sm"
                  >
                    <div className="flex flex-wrap items-center justify-between gap-2">
                      <p className="font-semibold text-slate-900">{alert.message}</p>
                      <span className={`rounded-full border px-2 py-0.5 text-xs font-semibold ${TONE_CLASSES[stateTone(alert.kind)]}`}>
                        {alert.kind_display}
                      </span>
                    </div>
                    {alert.opportunity ? (
                      <p className="mt-1 text-slate-700">
                        <Link href={`/dashboard/opportunities/${alert.opportunity.id}`} className="font-semibold text-blue-700 hover:underline">
                          Oportunidad #{alert.opportunity.id} · {alert.opportunity.contact_name}
                        </Link>{" "}
                        · {alert.opportunity.status_display} · {alert.property.title}
                        {isAdmin && ` · Asesor: ${alert.opportunity.assigned_agent}`}
                      </p>
                    ) : (
                      <p className="mt-1 text-slate-700">
                        Inmueble &quot;{alert.property.title}&quot; ({alert.property.status_display}). Se renueva en el expediente del inmueble,
                        desde el panel.
                      </p>
                    )}
                    {alert.expiration_date && (
                      <p className="mt-1 text-xs text-slate-500">Vigencia: {formatDate(alert.expiration_date)}</p>
                    )}
                  </li>
                ))}
              </ul>
            )}
          </>
        )}
      </div>
    </main>
  );
}
