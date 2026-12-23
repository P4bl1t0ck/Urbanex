"use client";

import { useCallback, useEffect, useState, useSyncExternalStore, type FormEvent } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import Dialog from "@/components/Dialog";
import PageLayout, { PageHeader } from "@/components/PageLayout";
import { ApiError, authFetch } from "@/lib/api";
import {
  APPRAISAL_CONFIDENCE_OPTIONS,
  APPRAISAL_HISTORY_COPY,
  APPRAISAL_HISTORY_PAGE_SIZE,
  APPRAISAL_ORIGIN_OPTIONS,
  APPRAISAL_PROPERTY_TYPE_OPTIONS,
  EMPTY_APPRAISAL_HISTORY_FILTERS,
  buildAppraisalExportCsvUrl,
  buildAppraisalHistoryUrl,
  buildCsvFilename,
  formatEcuadorDateTime,
  formatHistoryErrorMessage,
  formatSignedPercent,
  formatSignedUsd,
  formatUsd,
  hasActiveHistoryFilters,
  validateHistoryFilters,
  varianceTone,
  type VarianceTone,
} from "@/lib/appraisals";
import type {
  AppraisalHistoryFilters,
  AppraisalHistoryItem,
  AppraisalHistoryResponse,
  AppraisalOriginFilter,
  AppraisalPropertyType,
  ConfidenceLevel,
} from "@/types/appraisal";

type SessionSnapshot = {
  hasToken: boolean;
  role: string;
};

function getSessionSnapshot(): string {
  if (typeof window === "undefined") return "";
  return JSON.stringify({
    hasToken: Boolean(sessionStorage.getItem("access")),
    role: sessionStorage.getItem("userRole") || "",
  });
}

function subscribeToSession(callback: () => void) {
  window.addEventListener("storage", callback);
  return () => window.removeEventListener("storage", callback);
}

const CONFIDENCE_BADGE: Record<ConfidenceLevel, string> = {
  ALTO: "bg-emerald-50 text-emerald-800 ring-1 ring-inset ring-emerald-200",
  MEDIO: "bg-amber-50 text-amber-800 ring-1 ring-inset ring-amber-200",
  BAJO: "bg-slate-100 text-slate-700 ring-1 ring-inset ring-slate-200",
};

const VARIANCE_BADGE: Record<VarianceTone, string> = {
  neutral: "bg-slate-100 text-slate-600",
  low: "bg-emerald-50 text-emerald-800",
  moderate: "bg-amber-50 text-amber-800",
  high: "bg-rose-50 text-rose-800",
};

const controlClass =
  "mt-1 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 focus:border-blue-600 focus:outline-none focus:ring-2 focus:ring-blue-100";

type QueryResult = {
  key: string;
  data: AppraisalHistoryResponse | null;
  error: string;
  forbidden: boolean;
};

export default function AppraisalHistoryPage() {
  const router = useRouter();
  const sessionSnapshot = useSyncExternalStore(subscribeToSession, getSessionSnapshot, () => "");
  const sessionReady = sessionSnapshot !== "";
  const session = sessionReady
    ? (JSON.parse(sessionSnapshot) as SessionSnapshot)
    : { hasToken: false, role: "" };

  const [draft, setDraft] = useState<AppraisalHistoryFilters>(EMPTY_APPRAISAL_HISTORY_FILTERS);
  const [filters, setFilters] = useState<AppraisalHistoryFilters>(EMPTY_APPRAISAL_HISTORY_FILTERS);
  const [filterValidationError, setFilterValidationError] = useState("");
  const [page, setPage] = useState(1);
  const [reloadNonce, setReloadNonce] = useState(0);
  const [result, setResult] = useState<QueryResult | null>(null);

  const [selectedItem, setSelectedItem] = useState<AppraisalHistoryItem | null>(null);
  const [exporting, setExporting] = useState(false);
  const [exportNoticeError, setExportNoticeError] = useState("");

  useEffect(() => {
    if (!selectedItem) return;
    function handleKeyDown(event: KeyboardEvent) {
      if (event.key === "Escape") {
        setSelectedItem(null);
      }
    }
    window.addEventListener("keydown", handleKeyDown);
    return () => window.removeEventListener("keydown", handleKeyDown);
  }, [selectedItem]);

  const requestKey = `${JSON.stringify(filters)}|${page}|${reloadNonce}`;
  const isClientNonAdmin = sessionReady && session.hasToken && session.role !== "admin";
  const loading = sessionReady && session.hasToken && !isClientNonAdmin && result?.key !== requestKey;
  const data = loading ? null : result?.data ?? null;
  const error = loading ? "" : result?.error ?? "";
  const forbidden = isClientNonAdmin || Boolean(!loading && result?.forbidden);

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
    if (!sessionReady) {
      return;
    }
    if (!session.hasToken) {
      router.replace("/login");
      return;
    }
    if (isClientNonAdmin) {
      return;
    }

    let isActive = true;
    const key = `${JSON.stringify(filters)}|${page}|${reloadNonce}`;

    authFetch<AppraisalHistoryResponse>(buildAppraisalHistoryUrl(filters, page))
      .then((response) => {
        if (!isActive) return;
        setResult({ key, data: response, error: "", forbidden: false });
      })
      .catch((err: unknown) => {
        if (!isActive || handleAuthError(err)) return;
        if (err instanceof ApiError && err.status === 403) {
          setResult({
            key,
            data: null,
            error: APPRAISAL_HISTORY_COPY.restrictedBody,
            forbidden: true,
          });
          return;
        }
        const status = err instanceof ApiError ? err.status : null;
        const rawMessage = err instanceof Error ? err.message : "";
        setResult({
          key,
          data: null,
          error: formatHistoryErrorMessage(status, rawMessage, "history"),
          forbidden: false,
        });
      });

    return () => {
      isActive = false;
    };
  }, [filters, page, reloadNonce, sessionReady, session.hasToken, isClientNonAdmin, router, handleAuthError]);

  function handleApplyFilters(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const problem = validateHistoryFilters(draft);
    if (problem) {
      setFilterValidationError(problem);
      return;
    }
    setFilterValidationError("");
    setPage(1);
    setFilters({ ...draft });
  }

  function handleClearFilters() {
    setFilterValidationError("");
    setDraft(EMPTY_APPRAISAL_HISTORY_FILTERS);
    setPage(1);
    setFilters(EMPTY_APPRAISAL_HISTORY_FILTERS);
  }

  function handleRetry() {
    setReloadNonce((current) => current + 1);
  }

  async function handleExportCsv() {
    const problem = validateHistoryFilters(filters);
    if (problem) {
      setFilterValidationError(problem);
      return;
    }
    setExporting(true);
    setExportNoticeError("");
    try {
      const csvText = await authFetch<string>(buildAppraisalExportCsvUrl(filters));
      const content = typeof csvText === "string" ? csvText : "";
      const blob = new Blob([content], { type: "text/csv;charset=utf-8;" });
      const url = URL.createObjectURL(blob);
      const link = window.document.createElement("a");
      link.href = url;
      link.download = buildCsvFilename();
      link.click();
      window.setTimeout(() => URL.revokeObjectURL(url), 0);
    } catch (err: unknown) {
      if (handleAuthError(err)) return;
      const status = err instanceof ApiError ? err.status : null;
      const rawMessage = err instanceof Error ? err.message : "";
      setExportNoticeError(formatHistoryErrorMessage(status, rawMessage, "export"));
    } finally {
      setExporting(false);
    }
  }

  const totalPages = data ? Math.max(1, Math.ceil(data.count / APPRAISAL_HISTORY_PAGE_SIZE)) : 1;
  const activeFilters = hasActiveHistoryFilters(filters);
  const canExport = !loading && !forbidden && !exporting && Boolean(data && data.count > 0);

  if (!sessionReady || !session.hasToken) {
    return (
      <PageLayout width="standard">
        <p className="animate-pulse text-sm font-medium text-slate-600">Verificando acceso...</p>
      </PageLayout>
    );
  }

  return (
    <>
      <PageLayout width="standard">
        <div className="space-y-6">
          <PageHeader
            eyebrow={APPRAISAL_HISTORY_COPY.eyebrow}
            title={APPRAISAL_HISTORY_COPY.title}
            description={APPRAISAL_HISTORY_COPY.description}
          />

          {forbidden ? (
            <section
              role="alert"
              aria-label="Acceso restringido"
              className="rounded-xl border border-red-200 bg-red-50 p-6 text-red-900 shadow-sm"
            >
              <h2 className="text-base font-bold">{APPRAISAL_HISTORY_COPY.restrictedTitle}</h2>
              <p className="mt-1 text-sm text-red-800">{APPRAISAL_HISTORY_COPY.restrictedBody}</p>
              <div className="mt-4">
                <Link
                  href="/dashboard"
                  className="inline-flex rounded-lg border border-red-300 bg-white px-4 py-2 text-sm font-semibold text-red-800 transition hover:bg-red-100"
                >
                  Volver a mis propiedades
                </Link>
              </div>
            </section>
          ) : (
            <>
              {/* Tarjetas de resumen del corte filtrado */}
              <section aria-label="Resumen del historial de avalúos" className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-4">
                <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                  <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
                    Avalúos aprobados
                  </p>
                  <p className="mt-1 text-2xl font-extrabold tabular-nums text-slate-900">
                    {data ? data.summary.total_count : "—"}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">Registros cerrados en el filtro</p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                  <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
                    Con motor paramétrico
                  </p>
                  <p className="mt-1 text-2xl font-extrabold tabular-nums text-blue-700">
                    {data ? data.summary.motor_count : "—"}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">Calculados con comparables y θ</p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                  <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
                    Registros manuales
                  </p>
                  <p className="mt-1 text-2xl font-extrabold tabular-nums text-slate-700">
                    {data ? data.summary.manual_count : "—"}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">Sin comparables suficientes</p>
                </div>
                <div className="rounded-xl border border-slate-200 bg-white p-4 shadow-sm">
                  <p className="text-xs font-semibold uppercase tracking-wider text-slate-500">
                    Varianza media absoluta
                  </p>
                  <p className="mt-1 text-2xl font-extrabold tabular-nums text-slate-900">
                    {data?.summary.avg_abs_variance_pct != null
                      ? `${Number(data.summary.avg_abs_variance_pct).toLocaleString("es-EC", {
                          minimumFractionDigits: 2,
                          maximumFractionDigits: 2,
                        })} %`
                      : "—"}
                  </p>
                  <p className="mt-1 text-xs text-slate-500">Brecha promedio motor vs. asesor</p>
                </div>
              </section>

              {/* Barra de filtros combinables */}
              <section
                aria-label="Filtros del historial de avalúos"
                className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm"
              >
                <form onSubmit={handleApplyFilters} className="space-y-4">
                  <div className="grid grid-cols-1 gap-4 sm:grid-cols-2 lg:grid-cols-3">
                    <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700">
                      Asesor
                      <select
                        value={draft.agent}
                        onChange={(event) => setDraft({ ...draft, agent: event.target.value })}
                        className={controlClass}
                      >
                        <option value="">Todos los asesores</option>
                        {(data?.agents ?? []).map((agent) => (
                          <option key={agent.id} value={String(agent.id)}>
                            {agent.name}
                            {!agent.is_active ? " (inactivo)" : ""}
                          </option>
                        ))}
                      </select>
                    </label>

                    <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700">
                      Tipo de inmueble
                      <select
                        value={draft.property_type}
                        onChange={(event) =>
                          setDraft({
                            ...draft,
                            property_type: event.target.value as "" | AppraisalPropertyType,
                          })
                        }
                        className={controlClass}
                      >
                        <option value="">Todos los tipos</option>
                        {APPRAISAL_PROPERTY_TYPE_OPTIONS.map((option) => (
                          <option key={option.value} value={option.value}>
                            {option.label}
                          </option>
                        ))}
                      </select>
                    </label>

                    <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700">
                      Nivel de confianza
                      <select
                        value={draft.confidence_level}
                        onChange={(event) =>
                          setDraft({
                            ...draft,
                            confidence_level: event.target.value as "" | ConfidenceLevel,
                          })
                        }
                        className={controlClass}
                      >
                        <option value="">Todos los niveles</option>
                        {APPRAISAL_CONFIDENCE_OPTIONS.map((option) => (
                          <option key={option.value} value={option.value}>
                            {option.label}
                          </option>
                        ))}
                      </select>
                    </label>

                    <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700">
                      Origen del cálculo
                      <select
                        value={draft.origin}
                        onChange={(event) =>
                          setDraft({
                            ...draft,
                            origin: event.target.value as "" | AppraisalOriginFilter,
                          })
                        }
                        className={controlClass}
                      >
                        <option value="">Todos (motor y manual)</option>
                        {APPRAISAL_ORIGIN_OPTIONS.map((option) => (
                          <option key={option.value} value={option.value}>
                            {option.label}
                          </option>
                        ))}
                      </select>
                    </label>

                    <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700">
                      Fecha aprobación desde
                      <input
                        type="date"
                        value={draft.date_from}
                        max={draft.date_to || undefined}
                        onChange={(event) => setDraft({ ...draft, date_from: event.target.value })}
                        className={controlClass}
                      />
                    </label>

                    <label className="block text-xs font-semibold uppercase tracking-wider text-slate-700">
                      Fecha aprobación hasta
                      <input
                        type="date"
                        value={draft.date_to}
                        min={draft.date_from || undefined}
                        onChange={(event) => setDraft({ ...draft, date_to: event.target.value })}
                        className={controlClass}
                      />
                    </label>
                  </div>

                  {filterValidationError && (
                    <div
                      role="alert"
                      className="rounded-lg border border-red-200 bg-red-50 px-4 py-3 text-sm text-red-800"
                    >
                      {filterValidationError}
                    </div>
                  )}

                  <div className="flex flex-wrap items-center gap-3 pt-1">
                    <button
                      type="submit"
                      disabled={loading}
                      className="rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-800 disabled:cursor-not-allowed disabled:opacity-60"
                    >
                      Aplicar filtros
                    </button>
                    {(activeFilters || hasActiveHistoryFilters(draft)) && (
                      <button
                        type="button"
                        onClick={handleClearFilters}
                        disabled={loading}
                        className="rounded-lg border border-slate-300 bg-white px-4 py-2 text-sm font-semibold text-slate-700 transition hover:bg-slate-100 disabled:opacity-60"
                      >
                        Limpiar filtros
                      </button>
                    )}
                  </div>
                </form>
              </section>

              {/* Contenido principal: 4 estados obligatorios (carga, error, vacío, éxito) */}
              <section aria-label="Tabla comparativa de avalúos">
                {loading ? (
                  <div className="rounded-xl border border-slate-200 bg-white p-8 shadow-sm">
                    <p className="animate-pulse text-sm font-medium text-slate-600">
                      Cargando historial de avalúos...
                    </p>
                  </div>
                ) : error ? (
                  <div
                    role="alert"
                    className="flex flex-col gap-4 rounded-xl border border-red-200 bg-red-50 p-5 text-sm text-red-800 sm:flex-row sm:items-center sm:justify-between"
                  >
                    <p className="font-medium">{error}</p>
                    <button
                      type="button"
                      onClick={handleRetry}
                      className="shrink-0 rounded-lg border border-red-300 bg-white px-4 py-2 text-sm font-semibold text-red-800 transition hover:bg-red-100"
                    >
                      Reintentar
                    </button>
                  </div>
                ) : !data || data.results.length === 0 ? (
                  <div className="rounded-xl border border-slate-200 bg-white p-10 text-center shadow-sm">
                    <p className="text-base font-semibold text-slate-800">
                      {activeFilters
                        ? APPRAISAL_HISTORY_COPY.emptyWithFilters
                        : APPRAISAL_HISTORY_COPY.emptyNoFilters}
                    </p>
                    <p className="mt-1 text-sm text-slate-500">
                      {activeFilters
                        ? "Prueba ampliando el rango de fechas o limpiando alguno de los criterios."
                        : "Cuando un asesor calibre y apruebe un avalúo comercial, aparecerá aquí de forma inmutable."}
                    </p>
                    {activeFilters && (
                      <button
                        type="button"
                        onClick={handleClearFilters}
                        className="mt-4 inline-flex rounded-lg border border-slate-300 bg-white px-4 py-2 text-sm font-semibold text-slate-700 transition hover:bg-slate-100"
                      >
                        Limpiar filtros
                      </button>
                    )}
                  </div>
                ) : (
                  <div className="overflow-hidden rounded-xl border border-slate-200 bg-white shadow-sm">
                    <div className="flex flex-col gap-3 border-b border-slate-200 bg-white px-4 py-3 sm:flex-row sm:items-center sm:justify-between">
                      <p className="text-sm text-slate-600">
                        <span className="font-semibold text-slate-900">{data.count}</span>{" "}
                        {data.count === 1 ? "avalúo aprobado" : "avalúos aprobados"}
                        {activeFilters ? " con los filtros aplicados" : ""}
                      </p>
                      <button
                        type="button"
                        onClick={() => void handleExportCsv()}
                        disabled={!canExport}
                        className="inline-flex shrink-0 items-center justify-center gap-2 whitespace-nowrap rounded-lg border border-slate-300 bg-white px-3.5 py-2 text-sm font-semibold text-slate-700 shadow-sm transition hover:bg-slate-50 hover:text-slate-900 disabled:cursor-not-allowed disabled:opacity-60"
                      >
                        <svg
                          className="h-4 w-4 text-slate-500"
                          viewBox="0 0 20 20"
                          fill="currentColor"
                          aria-hidden="true"
                        >
                          <path d="M10.75 2.75a.75.75 0 0 0-1.5 0v8.614L6.295 8.235a.75.75 0 1 0-1.09 1.03l4.25 4.5a.75.75 0 0 0 1.09 0l4.25-4.5a.75.75 0 0 0-1.09-1.03l-2.955 3.129V2.75Z" />
                          <path d="M3.5 12.75a.75.75 0 0 0-1.5 0v2.5A2.75 2.75 0 0 0 4.75 18h10.5A2.75 2.75 0 0 0 18 15.25v-2.5a.75.75 0 0 0-1.5 0v2.5c0 .69-.56 1.25-1.25 1.25H4.75c-.69 0-1.25-.56-1.25-1.25v-2.5Z" />
                        </svg>
                        {exporting ? "Exportando CSV..." : "Exportar CSV"}
                      </button>
                    </div>
                    <div className="overflow-x-auto">
                      <table className="min-w-full divide-y divide-slate-200 text-left text-sm">
                        <thead className="bg-slate-100 text-xs font-semibold uppercase tracking-wider text-slate-600">
                          <tr>
                            <th scope="col" className="px-4 py-3">
                              Folio y fecha
                            </th>
                            <th scope="col" className="px-4 py-3">
                              Inmueble
                            </th>
                            <th scope="col" className="px-4 py-3">
                              Asesor
                            </th>
                            <th scope="col" className="px-4 py-3">
                              Origen / Confianza
                            </th>
                            <th scope="col" className="px-4 py-3 text-right">
                              Sugerido motor
                            </th>
                            <th scope="col" className="px-4 py-3 text-right">
                              Calibrado final
                            </th>
                            <th scope="col" className="px-4 py-3 text-right">
                              Brecha y varianza
                            </th>
                            <th scope="col" className="px-4 py-3">
                              Justificación
                            </th>
                          </tr>
                        </thead>
                        <tbody className="divide-y divide-slate-100 bg-white">
                          {data.results.map((item) => {
                            const tone = varianceTone(item.difference_percentage);
                            const showRoundedHint =
                              item.suggested_value != null &&
                              item.suggested_value_display != null &&
                              item.suggested_value !== item.suggested_value_display;

                            return (
                              <tr key={item.id} className="align-top transition hover:bg-slate-50">
                                <td className="whitespace-nowrap px-4 py-3">
                                  <span className="block font-mono text-xs font-bold text-slate-900">
                                    {item.folio}
                                  </span>
                                  <span className="mt-1 block text-xs text-slate-500">
                                    {formatEcuadorDateTime(item.approved_at)}
                                  </span>
                                </td>

                                <td className="min-w-[14rem] px-4 py-3">
                                  <div className="flex flex-wrap items-center gap-1.5">
                                    <span className="inline-flex rounded bg-slate-100 px-2 py-0.5 font-mono text-xs font-semibold text-slate-800">
                                      {item.property_code}
                                    </span>
                                    <span className="text-xs font-medium text-slate-500">
                                      {item.property_type_display}
                                    </span>
                                  </div>
                                  <Link
                                    href={`/dashboard/properties/${item.property}/appraisal`}
                                    className="mt-1 block font-semibold text-slate-900 hover:text-blue-700 hover:underline"
                                  >
                                    {item.property_title}
                                  </Link>
                                  <span className="block text-xs text-slate-500">
                                    {item.property_location}
                                  </span>
                                </td>

                                <td className="whitespace-nowrap px-4 py-3 text-slate-700">
                                  {item.agent_name}
                                </td>

                                <td className="whitespace-nowrap px-4 py-3">
                                  <div className="flex flex-col items-start gap-1.5">
                                    <span
                                      className={`inline-flex rounded-full px-2.5 py-0.5 text-xs font-semibold ${
                                        item.is_manual_fallback
                                          ? "bg-slate-100 text-slate-700"
                                          : "bg-blue-50 text-blue-700"
                                      }`}
                                    >
                                      {item.is_manual_fallback
                                        ? "Manual"
                                        : item.engine_parameters_version != null
                                          ? `Motor · θ v${item.engine_parameters_version}`
                                          : "Motor"}
                                    </span>
                                    <span
                                      className={`inline-flex rounded-full px-2.5 py-0.5 text-xs font-semibold ${
                                        CONFIDENCE_BADGE[item.confidence_level] ?? CONFIDENCE_BADGE.BAJO
                                      }`}
                                    >
                                      Confianza: {item.confidence_level_display}
                                    </span>
                                  </div>
                                </td>

                                <td className="whitespace-nowrap px-4 py-3 text-right tabular-nums">
                                  {item.suggested_value != null ? (
                                    <>
                                      <span className="block font-medium text-slate-900">
                                        {formatUsd(item.suggested_value)}
                                      </span>
                                      {showRoundedHint && (
                                        <span className="block text-xs text-slate-500">
                                          Ref.: ≈ {formatUsd(item.suggested_value_display)}
                                        </span>
                                      )}
                                    </>
                                  ) : (
                                    <span className="text-xs text-slate-500">Manual (sin motor)</span>
                                  )}
                                </td>

                                <td className="whitespace-nowrap px-4 py-3 text-right font-semibold tabular-nums text-slate-900">
                                  {formatUsd(item.calibrated_value)}
                                </td>

                                <td className="whitespace-nowrap px-4 py-3 text-right tabular-nums">
                                  {item.difference_amount != null && item.difference_percentage != null ? (
                                    <div className="flex flex-col items-end gap-1">
                                      <span className="text-xs font-semibold text-slate-800">
                                        {formatSignedUsd(item.difference_amount)}
                                      </span>
                                      <span
                                        className={`inline-flex rounded-full px-2.5 py-0.5 text-xs font-bold ${VARIANCE_BADGE[tone]}`}
                                      >
                                        {formatSignedPercent(item.difference_percentage)}
                                      </span>
                                    </div>
                                  ) : (
                                    <span className="text-xs text-slate-500">No aplica</span>
                                  )}
                                </td>

                                <td className="min-w-[13rem] max-w-xs px-4 py-3">
                                  <p className="line-clamp-2 text-xs text-slate-600">
                                    {item.final_justification}
                                  </p>
                                  <button
                                    type="button"
                                    onClick={() => setSelectedItem(item)}
                                    className="mt-1.5 text-xs font-semibold text-blue-700 hover:text-blue-800 hover:underline"
                                  >
                                    Ver detalle
                                  </button>
                                </td>
                              </tr>
                            );
                          })}
                        </tbody>
                      </table>
                    </div>

                    {/* Paginación */}
                    <div className="flex flex-col items-center justify-between gap-3 border-t border-slate-200 bg-slate-50 px-4 py-3 text-xs text-slate-600 sm:flex-row">
                      <span>
                        Mostrando {data.results.length} de {data.count} avalúo(s) aprobado(s) · Página{" "}
                        {page} de {totalPages}
                      </span>
                      <div className="flex items-center gap-2">
                        <button
                          type="button"
                          onClick={() => setPage((current) => Math.max(1, current - 1))}
                          disabled={page <= 1}
                          className="rounded-lg border border-slate-300 bg-white px-3 py-1.5 font-semibold text-slate-700 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-50"
                        >
                          Anterior
                        </button>
                        <button
                          type="button"
                          onClick={() => setPage((current) => Math.min(totalPages, current + 1))}
                          disabled={page >= totalPages}
                          className="rounded-lg border border-slate-300 bg-white px-3 py-1.5 font-semibold text-slate-700 transition hover:bg-slate-100 disabled:cursor-not-allowed disabled:opacity-50"
                        >
                          Siguiente
                        </button>
                      </div>
                    </div>
                  </div>
                )}
              </section>
            </>
          )}
        </div>
      </PageLayout>

      {/* Modal de detalle completo del avalúo (solo lectura, diseño amplio y ordenado) */}
      {selectedItem && (
        <div
          className="fixed inset-0 z-[60] flex items-center justify-center bg-slate-900/50 p-4 backdrop-blur-sm"
          onClick={() => setSelectedItem(null)}
        >
          <div
            role="dialog"
            aria-modal="true"
            aria-labelledby="appraisal-detail-title"
            onClick={(event) => event.stopPropagation()}
            className="flex max-h-[90vh] w-full max-w-2xl flex-col overflow-hidden rounded-2xl border border-slate-200 bg-white shadow-2xl"
          >
            {/* Cabecera */}
            <div className="flex items-start justify-between gap-4 border-b border-slate-200 px-6 py-5">
              <div className="min-w-0">
                <p className="text-xs font-semibold uppercase tracking-wider text-blue-700">
                  Avalúo aprobado · Solo lectura
                </p>
                <h2
                  id="appraisal-detail-title"
                  className="mt-1 font-mono text-xl font-bold text-slate-900"
                >
                  {selectedItem.folio}
                </h2>
              </div>
              <button
                type="button"
                onClick={() => setSelectedItem(null)}
                aria-label="Cerrar detalle"
                className="rounded-lg p-2 text-slate-400 transition hover:bg-slate-100 hover:text-slate-700"
              >
                <svg className="h-5 w-5" viewBox="0 0 20 20" fill="currentColor" aria-hidden="true">
                  <path d="M6.28 5.22a.75.75 0 0 0-1.06 1.06L8.94 10l-3.72 3.72a.75.75 0 1 0 1.06 1.06L10 11.06l3.72 3.72a.75.75 0 1 0 1.06-1.06L11.06 10l3.72-3.72a.75.75 0 0 0-1.06-1.06L10 8.94 6.28 5.22Z" />
                </svg>
              </button>
            </div>

            {/* Cuerpo desplazable */}
            <div className="space-y-6 overflow-y-auto px-6 py-5">
              {/* Inmueble */}
              <div className="rounded-xl border border-slate-200 bg-slate-50 px-4 py-3.5">
                <div className="flex flex-wrap items-center gap-2">
                  <span className="inline-flex rounded-md bg-white px-2 py-0.5 font-mono text-xs font-semibold text-slate-800 ring-1 ring-inset ring-slate-200">
                    {selectedItem.property_code}
                  </span>
                  <span className="text-xs font-medium text-slate-500">
                    {selectedItem.property_type_display}
                  </span>
                </div>
                <p className="mt-2 text-base font-semibold text-slate-900">
                  {selectedItem.property_title}
                </p>
                <p className="mt-0.5 text-sm text-slate-600">{selectedItem.property_location}</p>
              </div>

              {/* Comparativa económica */}
              <div>
                <h3 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500">
                  Comparativa de valores
                </h3>
                <div className="grid grid-cols-1 gap-3 sm:grid-cols-3">
                  <div className="rounded-xl border border-slate-200 bg-white p-4">
                    <p className="text-xs font-medium text-slate-500">Sugerido motor</p>
                    <p className="mt-1.5 text-lg font-semibold tabular-nums text-slate-900">
                      {selectedItem.suggested_value != null
                        ? formatUsd(selectedItem.suggested_value)
                        : "Manual"}
                    </p>
                    {selectedItem.suggested_value_display != null && (
                      <p className="mt-1 text-xs tabular-nums text-slate-500">
                        Ref.: ≈ {formatUsd(selectedItem.suggested_value_display)}
                      </p>
                    )}
                  </div>

                  <div className="rounded-xl border border-blue-200 bg-blue-50/50 p-4">
                    <p className="text-xs font-medium text-blue-800">Valor calibrado</p>
                    <p className="mt-1.5 text-lg font-bold tabular-nums text-slate-900">
                      {formatUsd(selectedItem.calibrated_value)}
                    </p>
                    <p className="mt-1 text-xs text-slate-600">Aprobado por el asesor</p>
                  </div>

                  <div className="rounded-xl border border-slate-200 bg-white p-4">
                    <p className="text-xs font-medium text-slate-500">Brecha y varianza</p>
                    {selectedItem.difference_amount != null &&
                    selectedItem.difference_percentage != null ? (
                      <>
                        <p className="mt-1.5 text-lg font-semibold tabular-nums text-slate-900">
                          {formatSignedUsd(selectedItem.difference_amount)}
                        </p>
                        <span
                          className={`mt-1.5 inline-flex rounded-full px-2.5 py-0.5 text-xs font-bold tabular-nums ${
                            VARIANCE_BADGE[varianceTone(selectedItem.difference_percentage)]
                          }`}
                        >
                          {formatSignedPercent(selectedItem.difference_percentage)}
                        </span>
                      </>
                    ) : (
                      <p className="mt-1.5 text-sm text-slate-500">No aplica</p>
                    )}
                  </div>
                </div>
              </div>

              {/* Metadatos del registro */}
              <div className="border-t border-slate-100 pt-5">
                <h3 className="mb-3 text-xs font-semibold uppercase tracking-wider text-slate-500">
                  Información del registro
                </h3>
                <dl className="grid grid-cols-1 gap-x-6 gap-y-4 text-sm sm:grid-cols-2">
                  <div>
                    <dt className="text-xs font-medium text-slate-500">Asesor responsable</dt>
                    <dd className="mt-1 font-medium text-slate-900">{selectedItem.agent_name}</dd>
                  </div>
                  <div>
                    <dt className="text-xs font-medium text-slate-500">Fecha de aprobación</dt>
                    <dd className="mt-1 font-medium text-slate-900">
                      {formatEcuadorDateTime(selectedItem.approved_at)}
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs font-medium text-slate-500">Origen y versión θ</dt>
                    <dd className="mt-1">
                      <span
                        className={`inline-flex rounded-full px-2.5 py-0.5 text-xs font-semibold ${
                          selectedItem.is_manual_fallback
                            ? "bg-slate-100 text-slate-700"
                            : "bg-blue-50 text-blue-700"
                        }`}
                      >
                        {selectedItem.is_manual_fallback
                          ? "Registro manual"
                          : selectedItem.engine_parameters_version != null
                            ? `Motor paramétrico · θ v${selectedItem.engine_parameters_version}`
                            : "Motor paramétrico"}
                      </span>
                    </dd>
                  </div>
                  <div>
                    <dt className="text-xs font-medium text-slate-500">Nivel de confianza</dt>
                    <dd className="mt-1">
                      <span
                        className={`inline-flex rounded-full px-2.5 py-0.5 text-xs font-semibold ${
                          CONFIDENCE_BADGE[selectedItem.confidence_level] ?? CONFIDENCE_BADGE.BAJO
                        }`}
                      >
                        {selectedItem.confidence_level_display}
                      </span>
                    </dd>
                  </div>
                </dl>
              </div>

              {/* Justificación final */}
              <div className="border-t border-slate-100 pt-5">
                <h3 className="mb-2 text-xs font-semibold uppercase tracking-wider text-slate-500">
                  Justificación final
                </h3>
                <p className="max-h-56 overflow-y-auto whitespace-pre-line rounded-xl border border-slate-200 bg-slate-50 p-4 text-sm leading-relaxed text-slate-800">
                  {selectedItem.final_justification}
                </p>
              </div>
            </div>

            {/* Pie */}
            <div className="flex justify-end border-t border-slate-200 bg-slate-50 px-6 py-4">
              <button
                type="button"
                onClick={() => setSelectedItem(null)}
                className="rounded-lg bg-blue-700 px-5 py-2 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-800"
              >
                Cerrar
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Modal de aviso ante error en exportación CSV (sin alert nativo) */}
      <Dialog
        open={exportNoticeError !== ""}
        title="No se pudo exportar el CSV"
        tone="danger"
        confirmLabel="Entendido"
        onConfirm={() => setExportNoticeError("")}
      >
        <p>{exportNoticeError}</p>
      </Dialog>
    </>
  );
}
