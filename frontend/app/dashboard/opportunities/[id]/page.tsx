"use client";

// Pantalla I-06A (lote 4, DS-50): detalle de la oportunidad para el asesor asignado o el admin.
// - HU-29: barra de progreso Contacto inicial -> Visita programada -> En negociación ->
//   Pendiente de cierre. Se avanza un paso a la vez, con confirmación (no hay retroceso
//   manual). El botón se deshabilita con el mismo motivo que daría la API si falta la visita;
//   el paso a Pendiente de cierre pide el precio final acordado (> 0).
// - HU-30: línea de tiempo inmutable (cambios de estado + interacciones) y formulario de NOTA o
//   CONTRAOFERTA. En Cierre no se registran interacciones nuevas.
// Otro asesor recibe 404 del servidor: aquí se muestra como "no encontrada".
// Lote 7 (DS-53):
// - Barra con la secuencia completa de RF-06. HU-35: a Reservada solo se llega con el formulario
//   del abono (monto, fecha no futura, método y referencia opcional); el abono queda a la vista e
//   inmutable. Una oportunidad congelada (inmueble Reservado por otra) no avanza ni recibe abono.
//   De Reservada en adelante, "Marcar como perdida" se reemplaza por el aviso de HU-42 (DT-158).
// - HU-36: sección "Documentos de la transacción" (carga, reemplazo como versión nueva, historial
//   de versiones y descarga protegida). Sin aprobar ni rechazar (HU-37) ni URL firmada (HU-38).
// Lote 8 (DS-54): para el admin, el panel ClosingAdminPanel (confirmar cierre, acuerdo de
// comisión, devolver al asesor, revertir la reserva y reabrir). El asesor no lo ve: el servidor
// le envía `closing` en null y además responde 403 si llama a esas acciones.
// Lote 9 (DS-57): sección "Documentos para el cierre" con los 5 documentos de una venta (4 de la
// transacción y el corretaje vigente del inmueble), su estado y lo que falta. Solo el admin ve
// "Aprobar" y "Rechazar" (con motivo); el asesor ve el estado y el motivo. El servidor responde
// 403 si un asesor lo intenta. Enlace a la página de alertas de documentos.
// Lote 10 (DS-58): sección "Recordatorios" con los activos de esta oportunidad y "Atender".
// Lote 10, ampliación (DS-59): en Lista de interesados, un texto propio en lugar del genérico, y
// el aviso de disponibilidad: el correo al que se avisa, cuándo salió o que hay que llamarlo (D5).

import { useCallback, useEffect, useState, useSyncExternalStore } from "react";
import Link from "next/link";
import { useParams, useRouter } from "next/navigation";
import AutoGrowTextarea from "@/components/AutoGrowTextarea";
import ClosingAdminPanel from "@/components/ClosingAdminPanel";
import RemindersPanel from "@/components/RemindersPanel";
import Dialog from "@/components/Dialog";
import { ApiError } from "@/lib/api";
import { getAuthSessionSnapshot, subscribeToAuthSession } from "@/lib/auth-session";
import {
  advanceOpportunity,
  createInteraction,
  downloadDocument,
  getOpportunity,
  listTransactionDocuments,
  markOpportunityLost,
  registerReservation,
  reviewDocument,
  uploadTransactionDocument,
} from "@/lib/opportunities";
import {
  MAX_REJECTION_REASON,
  TONE_CLASSES,
  expirationText,
  rejectionReasonProblem,
  reviewActions,
  stateTone,
} from "@/lib/documentChecklist";
import {
  MAX_INTERACTION_NOTES,
  MAX_RESERVATION_REFERENCE,
  buildTimeline,
  documentFileProblem,
  ecuadorToday,
  groupDocumentVersions,
  isNotFutureDate,
  isPositiveAmount,
  pipelineSteps,
} from "@/lib/opportunityPipeline";
import { INTEREST_LIST_STATUS_TEXT, releaseNoticeSummary } from "@/lib/reservedInterest";
import {
  LOSS_REASONS,
  RESERVATION_METHODS,
  TRANSACTION_DOC_TYPES,
  type ClosingDocumentItem,
  type InteractionCreatePayload,
  type LossReason,
  type OpportunityDetail,
  type ReservationMethod,
  type TransactionDocType,
  type TransactionDocument,
} from "@/types/opportunity";

type ReservationDraft = { amount: string; paid_on: string; method: ReservationMethod | ""; reference: string };

type DocumentDraft = {
  doc_type: TransactionDocType | "";
  file: File | null;
  issue_date: string;
  expiration_date: string;
  is_critical: boolean;
};

const EMPTY_DOCUMENT: DocumentDraft = { doc_type: "", file: null, issue_date: "", expiration_date: "", is_critical: false };

type LoadedDocuments = { key: string; items: TransactionDocument[]; error: string };

function formatDate(value: string) {
  return new Date(`${value}T12:00:00Z`).toLocaleDateString("es-EC", { timeZone: "UTC", dateStyle: "medium" });
}

// HU-31: igual que MAX_LOSS_NOTES_LENGTH del backend.
const MAX_LOSS_NOTES = 1000;

function formatDateTime(value: string) {
  return new Date(value).toLocaleString("es-EC", {
    timeZone: "America/Guayaquil",
    dateStyle: "medium",
    timeStyle: "short",
  });
}

function formatMoney(value: string) {
  return Number(value).toLocaleString("es-EC", { style: "currency", currency: "USD" });
}

function fieldErrors(error: unknown): Record<string, string> {
  if (!(error instanceof ApiError) || !error.body || typeof error.body !== "object" || Array.isArray(error.body)) {
    return {};
  }
  const result: Record<string, string> = {};
  for (const [key, value] of Object.entries(error.body as Record<string, unknown>)) {
    result[key] = Array.isArray(value) ? String(value[0]) : String(value);
  }
  return result;
}

type Loaded = { key: number; data: OpportunityDetail | null; error: string; notFound: boolean };

type InteractionDraft = {
  interaction_type: "NOTA" | "CONTRAOFERTA";
  notes: string;
  offered_price: string;
  visit: string;
};

const EMPTY_DRAFT: InteractionDraft = { interaction_type: "NOTA", notes: "", offered_price: "", visit: "" };

const inputClass =
  "mt-1 w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-800 focus:border-blue-600 focus:outline-none";

export default function OpportunityDetailPage() {
  const { id } = useParams<{ id: string }>();
  const router = useRouter();
  const sessionSnapshot = useSyncExternalStore(subscribeToAuthSession, getAuthSessionSnapshot, () => "");
  const session = sessionSnapshot
    ? (JSON.parse(sessionSnapshot) as { access: string | null; role: string | null })
    : null;
  // El rol solo decide qué se muestra; los permisos los aplica el servidor.
  const isAdmin = session?.role === "admin";
  const validId = /^\d+$/.test(id ?? "");

  const [reload, setReload] = useState(0);
  const [loaded, setLoaded] = useState<Loaded | null>(null);
  const [notice, setNotice] = useState("");

  const [finalPrice, setFinalPrice] = useState("");
  const [confirming, setConfirming] = useState(false);
  const [advancing, setAdvancing] = useState(false);
  const [advanceError, setAdvanceError] = useState("");

  const [draft, setDraft] = useState<InteractionDraft>(EMPTY_DRAFT);
  const [draftErrors, setDraftErrors] = useState<Record<string, string>>({});
  const [savingInteraction, setSavingInteraction] = useState(false);

  // HU-31: diálogo de pérdida con motivo obligatorio y observación opcional.
  const [losing, setLosing] = useState(false);
  const [lossReason, setLossReason] = useState<LossReason | "">("");
  const [lossNotes, setLossNotes] = useState("");
  const [lossError, setLossError] = useState("");
  const [savingLoss, setSavingLoss] = useState(false);

  // HU-35: formulario y confirmación del abono de reserva.
  const [reservation, setReservation] = useState<ReservationDraft>({
    amount: "", paid_on: ecuadorToday(), method: "", reference: "",
  });
  const [reservationErrors, setReservationErrors] = useState<Record<string, string>>({});
  const [confirmingReservation, setConfirmingReservation] = useState(false);
  const [savingReservation, setSavingReservation] = useState(false);

  // HU-36: documentos de la transacción (todas las versiones) y formulario de carga.
  const [loadedDocuments, setLoadedDocuments] = useState<LoadedDocuments | null>(null);
  const [documentDraft, setDocumentDraft] = useState<DocumentDraft>(EMPTY_DOCUMENT);
  const [documentErrors, setDocumentErrors] = useState<Record<string, string>>({});
  const [uploading, setUploading] = useState(false);
  const [fileInputKey, setFileInputKey] = useState(0);

  // Lote 9: aprobar o rechazar (solo el admin). El rechazo pide motivo en un diálogo.
  const [rejecting, setRejecting] = useState<ClosingDocumentItem | null>(null);
  const [rejectReason, setRejectReason] = useState("");
  const [rejectError, setRejectError] = useState("");
  const [reviewing, setReviewing] = useState(false);
  const [reviewError, setReviewError] = useState("");

  const canLoad = Boolean(session?.access) && validId;
  const loading = canLoad && loaded?.key !== reload;
  const data = !loading ? loaded?.data ?? null : null;
  const documentsKey = data ? `${data.id}-${reload}` : "";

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
    if (sessionSnapshot && !session?.access) router.replace("/login");
  }, [router, sessionSnapshot, session?.access]);

  useEffect(() => {
    if (!canLoad) return;
    let isActive = true;
    const key = reload;
    getOpportunity(id)
      .then((detail) => {
        if (isActive) setLoaded({ key, data: detail, error: "", notFound: false });
      })
      .catch((err) => {
        if (!isActive || handleAuthError(err)) return;
        const notFound = err instanceof ApiError && err.status === 404;
        setLoaded({
          key,
          data: null,
          notFound,
          error: notFound ? "" : err instanceof Error ? err.message : "No se pudo cargar la oportunidad.",
        });
      });
    return () => {
      isActive = false;
    };
  }, [canLoad, id, reload, handleAuthError]);

  // HU-36: se cargan al tener el detalle y en cada recarga (por ejemplo, al subir un documento).
  const opportunityId = data?.id;
  useEffect(() => {
    if (!opportunityId || !documentsKey) return;
    let isActive = true;
    listTransactionDocuments(opportunityId)
      .then((items) => {
        if (isActive) setLoadedDocuments({ key: documentsKey, items, error: "" });
      })
      .catch((err) => {
        if (!isActive || handleAuthError(err)) return;
        setLoadedDocuments({
          key: documentsKey,
          items: [],
          error: err instanceof Error ? err.message : "No se pudieron cargar los documentos.",
        });
      });
    return () => {
      isActive = false;
    };
  }, [opportunityId, documentsKey, handleAuthError]);

  const documents = loadedDocuments?.key === documentsKey ? loadedDocuments : null;
  const documentGroups = documents ? groupDocumentVersions(documents.items) : [];

  const needsPrice = data?.next_status === "PENDIENTE_CIERRE";
  // HU-35: a Reservada solo con el abono; no hay botón de avance para ese paso.
  const needsReservation = data?.next_status === "RESERVADA";
  const advanceDisabled =
    !data?.next_status || Boolean(data.advance_blocked_reason) || (needsPrice && !isPositiveAmount(finalPrice));

  function validateReservation() {
    const missing: Record<string, string> = {};
    if (!isPositiveAmount(reservation.amount)) missing.amount = "Indica el monto (mayor que 0, hasta 2 decimales).";
    if (!isNotFutureDate(reservation.paid_on)) missing.paid_on = "Indica la fecha del abono (no puede ser futura).";
    if (!reservation.method) missing.method = "Elige el método del abono.";
    if (reservation.reference.trim().length > MAX_RESERVATION_REFERENCE) {
      missing.reference = `Hasta ${MAX_RESERVATION_REFERENCE} caracteres.`;
    }
    setReservationErrors(missing);
    return Object.keys(missing).length === 0;
  }

  async function confirmReservation() {
    if (!data || !reservation.method) return;
    setSavingReservation(true);
    try {
      const updated = await registerReservation(data.id, {
        amount: reservation.amount.trim(),
        paid_on: reservation.paid_on,
        method: reservation.method,
        reference: reservation.reference.trim(),
      });
      setLoaded({ key: reload, data: updated, error: "", notFound: false });
      setNotice('Abono registrado: la oportunidad pasó a "Reservada" y el inmueble quedó Reservado.');
      setReservation({ amount: "", paid_on: ecuadorToday(), method: "", reference: "" });
      setReservationErrors({});
    } catch (err) {
      if (handleAuthError(err)) return;
      const byField = fieldErrors(err);
      // 409 property_reserved: otro abono ganó o el inmueble ya estaba Reservado.
      const conflict = err instanceof ApiError && err.status === 409;
      setReservationErrors(
        !conflict && Object.keys(byField).some((key) => key !== "detail")
          ? byField
          : { detail: err instanceof Error ? err.message : "No se pudo registrar el abono." },
      );
      if (conflict) setReload((value) => value + 1);
    } finally {
      setSavingReservation(false);
      setConfirmingReservation(false);
    }
  }

  async function submitDocument(event: React.FormEvent) {
    event.preventDefault();
    if (!data) return;
    const missing: Record<string, string> = {};
    if (!documentDraft.doc_type) missing.doc_type = "Elige el tipo de documento.";
    const fileProblem = documentFileProblem(documentDraft.file);
    if (fileProblem) missing.file = fileProblem;
    if (!documentDraft.issue_date) missing.issue_date = "Indica la fecha de emisión.";
    if (!documentDraft.expiration_date) missing.expiration_date = "Indica la fecha de vigencia.";
    else if (documentDraft.issue_date && documentDraft.expiration_date < documentDraft.issue_date) {
      missing.expiration_date = "La vigencia no puede ser anterior a la emisión.";
    }
    setDocumentErrors(missing);
    if (Object.keys(missing).length > 0 || !documentDraft.doc_type || !documentDraft.file) return;

    setUploading(true);
    try {
      const saved = await uploadTransactionDocument({
        opportunityId: data.id,
        docType: documentDraft.doc_type,
        file: documentDraft.file,
        issueDate: documentDraft.issue_date,
        expirationDate: documentDraft.expiration_date,
        isCritical: documentDraft.is_critical,
      });
      setNotice(`${saved.doc_type_display}: se guardó la versión ${saved.version}.`);
      setDocumentDraft(EMPTY_DOCUMENT);
      setFileInputKey((value) => value + 1);
      setReload((value) => value + 1); // La línea de tiempo también suma el documento
    } catch (err) {
      if (handleAuthError(err)) return;
      const byField = fieldErrors(err);
      setDocumentErrors(
        Object.keys(byField).some((key) => key !== "detail")
          ? byField
          : { detail: err instanceof Error ? err.message : "No se pudo subir el documento." },
      );
    } finally {
      setUploading(false);
    }
  }

  async function download(document: TransactionDocument) {
    try {
      await downloadDocument(document);
    } catch (err) {
      if (handleAuthError(err)) return;
      setDocumentErrors({ detail: err instanceof Error ? err.message : "No se pudo descargar el archivo." });
    }
  }

  function closeRejectDialog() {
    setRejecting(null);
    setRejectReason("");
    setRejectError("");
  }

  async function review(item: ClosingDocumentItem, approved: boolean) {
    if (!item.document_id) return;
    if (!approved) {
      const problem = rejectionReasonProblem(rejectReason);
      if (problem) {
        setRejectError(problem);
        return;
      }
    }
    setReviewing(true);
    setReviewError("");
    try {
      await reviewDocument(item.document_id, approved
        ? { decision: "APROBADO" }
        : { decision: "RECHAZADO", reason: rejectReason.trim() });
      setNotice(approved
        ? `${item.label}: aprobado.`
        : `${item.label}: rechazado. Se avisó por correo al asesor para que suba una versión nueva.`);
      closeRejectDialog();
      setReload((value) => value + 1);
    } catch (err) {
      if (handleAuthError(err)) return;
      const byField = fieldErrors(err);
      const message = byField.reason ?? byField.document ?? byField.decision
        ?? (err instanceof Error ? err.message : "No se pudo guardar la decisión.");
      if (!approved) setRejectError(message);
      else setReviewError(message);
      setReload((value) => value + 1); // Pudo cambiar la versión vigente mientras tanto
    } finally {
      setReviewing(false);
    }
  }

  async function confirmAdvance() {
    if (!data?.next_status) return;
    setAdvancing(true);
    setAdvanceError("");
    try {
      const updated = await advanceOpportunity(data.id, {
        status: data.next_status,
        agreed_final_price: needsPrice ? finalPrice.trim() : null,
      });
      setLoaded({ key: reload, data: updated, error: "", notFound: false });
      setNotice(`La oportunidad pasó a "${updated.status_display}".`);
      setFinalPrice("");
    } catch (err) {
      if (handleAuthError(err)) return;
      setAdvanceError(err instanceof Error ? err.message : "No se pudo cambiar el estado.");
      setReload((value) => value + 1); // Puede haber cambiado mientras tanto
    } finally {
      setAdvancing(false);
      setConfirming(false);
    }
  }

  function closeLossDialog() {
    setLosing(false);
    setLossReason("");
    setLossNotes("");
    setLossError("");
  }

  async function confirmLoss() {
    if (!data) return;
    if (!lossReason) {
      setLossError("Elige el motivo de la pérdida.");
      return;
    }
    setSavingLoss(true);
    setLossError("");
    try {
      const updated = await markOpportunityLost(data.id, { loss_reason: lossReason, notes: lossNotes.trim() });
      setLoaded({ key: reload, data: updated, error: "", notFound: false });
      setNotice('La oportunidad quedó como "Perdida".');
      closeLossDialog();
    } catch (err) {
      if (handleAuthError(err)) return;
      const byField = fieldErrors(err);
      setLossError(
        byField.loss_reason ?? byField.notes ?? byField.status ?? (err instanceof Error ? err.message : "No se pudo guardar."),
      );
    } finally {
      setSavingLoss(false);
    }
  }

  async function submitInteraction(event: React.FormEvent) {
    event.preventDefault();
    if (!data) return;
    const missing: Record<string, string> = {};
    if (!draft.notes.trim()) missing.notes = "Escribe las observaciones.";
    if (draft.interaction_type === "CONTRAOFERTA" && !isPositiveAmount(draft.offered_price)) {
      missing.offered_price = "Indica el precio ofrecido (mayor que 0, hasta 2 decimales).";
    }
    setDraftErrors(missing);
    if (Object.keys(missing).length > 0) return;

    const payload: InteractionCreatePayload = {
      interaction_type: draft.interaction_type,
      notes: draft.notes,
      offered_price: draft.interaction_type === "CONTRAOFERTA" ? draft.offered_price.trim() : null,
      visit: draft.visit ? Number(draft.visit) : null,
    };
    setSavingInteraction(true);
    try {
      await createInteraction(data.id, payload);
      setDraft(EMPTY_DRAFT);
      setNotice("Interacción registrada.");
      setReload((value) => value + 1);
    } catch (err) {
      if (handleAuthError(err)) return;
      const byField = fieldErrors(err);
      setDraftErrors(
        Object.keys(byField).length ? byField : { detail: err instanceof Error ? err.message : "No se pudo registrar." },
      );
    } finally {
      setSavingInteraction(false);
    }
  }

  const backLink = (
    <Link href="/dashboard/opportunities" className="text-sm font-semibold text-blue-700 hover:underline">
      ← Volver a la cartera
    </Link>
  );

  if (!validId || loaded?.notFound) {
    return (
      <main className="min-h-screen bg-slate-50 px-4 py-10 sm:px-6 lg:px-8">
        <div className="mx-auto max-w-4xl space-y-4">
          {backLink}
          <h1 className="text-2xl font-bold text-slate-900">Oportunidad no encontrada</h1>
          <p className="text-slate-600">No existe o no pertenece a tu cartera.</p>
        </div>
      </main>
    );
  }

  const progress = data ? pipelineSteps(data.status) : null;
  const timeline = data ? buildTimeline(data.status_history, data.interactions, data.documents) : [];
  const visitLabel = (visitId: number | null) => {
    const visit = data?.visits.find((row) => row.id === visitId);
    return visit ? `Visita del ${formatDateTime(visit.scheduled_start)}` : "";
  };

  return (
    <main className="min-h-screen bg-slate-50 px-4 py-10 sm:px-6 lg:px-8">
      <div className="mx-auto max-w-5xl space-y-6">
        <header>
          {backLink}
          <p className="mt-4 text-sm font-semibold uppercase tracking-wider text-blue-700">Detalle de la oportunidad</p>
          <h1 className="mt-1 break-words text-3xl font-bold tracking-tight text-slate-900">
            {data ? `#${data.id} · ${data.contact.full_name}` : "Cargando…"}
          </h1>
        </header>

        {loaded?.error && !loading && (
          <div role="alert" className="rounded-lg border border-red-200 bg-red-50 p-4 text-red-800">{loaded.error}</div>
        )}
        {notice && (
          <div role="status" className="rounded-lg border border-green-200 bg-green-50 p-4 text-green-800">{notice}</div>
        )}

        {loading && <p className="animate-pulse text-sm text-slate-600">Cargando oportunidad...</p>}

        {data && progress && (
          <>
            <section className="grid gap-4 rounded-xl border border-slate-200 bg-white p-5 shadow-sm sm:grid-cols-2 lg:grid-cols-4">
              <div className="min-w-0">
                <p className="text-xs font-semibold uppercase text-slate-500">Contacto</p>
                <p className="break-words font-medium text-slate-900">{data.contact.full_name}</p>
                <p className="text-sm text-slate-600">{data.contact.phone}</p>
                {data.contact.email && <p className="break-all text-sm text-slate-600">{data.contact.email}</p>}
              </div>
              <div className="min-w-0">
                <p className="text-xs font-semibold uppercase text-slate-500">Propiedad</p>
                <Link href={`/properties/${data.property.id}`} className="break-words font-medium text-blue-700 hover:underline">
                  {data.property.title}
                </Link>
                <p className="text-sm text-slate-600">{data.property.sector}</p>
              </div>
              <div className="min-w-0">
                <p className="text-xs font-semibold uppercase text-slate-500">Asesor y canal</p>
                <p className="font-medium text-slate-900">{data.assigned_agent.name}</p>
                <p className="text-sm text-slate-600">{data.origin_channel_display}</p>
              </div>
              <div className="min-w-0">
                <p className="text-xs font-semibold uppercase text-slate-500">Apertura y actividad</p>
                <p className="text-sm text-slate-700">Abierta: {formatDateTime(data.created_at)}</p>
                <p className="text-sm text-slate-700">Última actividad: {formatDateTime(data.last_activity_at)}</p>
              </div>
            </section>

            <RemindersPanel key={data.id} opportunityId={data.id} spacing="" />

            {/* HU-29: barra de progreso y avance de un paso */}
            <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm" aria-labelledby="pipeline-title">
              <div className="flex flex-wrap items-center justify-between gap-2">
                <h2 id="pipeline-title" className="text-lg font-bold text-slate-900">Estado de la oportunidad</h2>
                <span className="rounded-full bg-blue-50 px-3 py-1 text-xs font-semibold text-blue-800">{data.status_display}</span>
              </div>

              <ol className="mt-5 flex flex-col gap-3 sm:flex-row sm:gap-2">
                {progress.steps.map((step, index) => (
                  <li key={step.status} className="flex flex-1 items-center gap-2 sm:flex-col sm:text-center">
                    <span
                      aria-hidden="true"
                      className={`flex h-8 w-8 shrink-0 items-center justify-center rounded-full text-sm font-bold ${
                        step.state === "done"
                          ? "bg-green-600 text-white"
                          : step.state === "current"
                            ? "bg-blue-700 text-white ring-4 ring-blue-100"
                            : "bg-slate-200 text-slate-500"
                      }`}
                    >
                      {step.state === "done" ? "✓" : index + 1}
                    </span>
                    <span
                      className={`text-sm ${step.state === "current" ? "font-bold text-blue-800" : step.state === "done" ? "text-green-800" : "text-slate-500"}`}
                    >
                      {step.label}
                      <span className="sr-only">
                        {step.state === "done" ? " (completada)" : step.state === "current" ? " (actual)" : " (pendiente)"}
                      </span>
                    </span>
                  </li>
                ))}
              </ol>

              {data.status === "PERDIDA" && (
                <p className="mt-4 rounded-lg border border-red-200 bg-red-50 p-3 text-sm text-red-800">
                  Oportunidad perdida (definitiva). Motivo: {data.loss_or_reversion_reason || "—"}
                </p>
              )}
              {data.status === "PENDIENTE_COMISION" && (
                <p className="mt-4 rounded-lg border border-indigo-200 bg-indigo-50 p-3 text-sm text-indigo-900">
                  Pendiente de comisión: el captador del inmueble y el asesor de la oportunidad son distintos. El administrador
                  registra el acuerdo de comisión para cerrarla.
                </p>
              )}
              {data.status === "CIERRE" && (
                <p className="mt-4 rounded-lg border border-green-200 bg-green-50 p-3 text-sm text-green-900">
                  Oportunidad cerrada{data.closed_at ? ` el ${formatDateTime(data.closed_at)}` : ""}. El inmueble quedó Vendido o
                  Arrendado. Solo el administrador puede reabrirla.
                </p>
              )}
              {data.status === "LISTA_INTERESADOS" && (
                <p className="mt-4 rounded-lg border border-slate-200 bg-slate-50 p-3 text-sm text-slate-700">
                  {INTEREST_LIST_STATUS_TEXT}
                </p>
              )}
              {!progress.inPipeline && !["PERDIDA", "PENDIENTE_COMISION", "CIERRE", "LISTA_INTERESADOS"].includes(data.status) && (
                <p className="mt-4 rounded-lg border border-slate-200 bg-slate-50 p-3 text-sm text-slate-700">
                  &quot;{data.status_display}&quot; está fuera de la secuencia de seguimiento; no se avanza desde aquí.
                </p>
              )}
              {(() => {
                const notice = data.status === "PERDIDA" || data.status === "CIERRE" ? null : releaseNoticeSummary(data, formatDateTime);
                return notice && (
                  <p className="mt-4 rounded-lg border border-sky-200 bg-sky-50 p-3 text-sm text-sky-900">
                    <span className="font-semibold">Aviso de disponibilidad.</span> {notice}
                  </p>
                );
              })()}
              {data.agreed_final_price && (
                <p className="mt-4 text-sm text-slate-700">
                  Precio final acordado: <span className="font-semibold">{formatMoney(data.agreed_final_price)}</span>
                </p>
              )}

              {/* HU-35 (DS-53): congelada por la reserva de otra oportunidad del mismo inmueble */}
              {data.is_frozen && (
                <p role="status" className="mt-4 rounded-lg border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900">
                  <span className="font-semibold">Congelada.</span> El inmueble está reservado por otra oportunidad: esta no
                  puede avanzar ni recibir un abono. Sí admite notas y se puede marcar como perdida. Sus visitas programadas se
                  mantienen.
                </p>
              )}

              {/* HU-35: abono vigente, inmutable */}
              {data.reservation && (
                <div className="mt-4 rounded-lg border border-emerald-200 bg-emerald-50 p-4 text-sm text-emerald-950">
                  <p className="font-semibold">Abono de reserva</p>
                  <dl className="mt-2 grid gap-x-6 gap-y-1 sm:grid-cols-2">
                    <div><dt className="inline text-emerald-800">Monto: </dt><dd className="inline font-semibold">{formatMoney(data.reservation.amount)}</dd></div>
                    <div><dt className="inline text-emerald-800">Fecha del abono: </dt><dd className="inline">{formatDate(data.reservation.paid_on)}</dd></div>
                    <div><dt className="inline text-emerald-800">Método: </dt><dd className="inline">{data.reservation.method_display}</dd></div>
                    <div><dt className="inline text-emerald-800">Referencia: </dt><dd className="inline break-all">{data.reservation.reference || "—"}</dd></div>
                  </dl>
                  <p className="mt-2 text-xs text-emerald-800">
                    Registrado por {data.reservation.registered_by?.name ?? "—"} el {formatDateTime(data.reservation.created_at)}.
                    No se edita ni se borra. El inmueble quedó Reservado.
                  </p>
                </div>
              )}

              {data.next_status && needsReservation ? (
                <div className="mt-5 rounded-lg border border-blue-100 bg-blue-50/50 p-4">
                  <p className="text-sm font-semibold text-slate-900">Siguiente paso: Reservada (registro del abono)</p>
                  {!data.can_register_reservation ? (
                    <p className="mt-3 text-sm text-amber-900">
                      {data.advance_blocked_reason || "El inmueble no está disponible: no se puede reservar."}
                    </p>
                  ) : (
                    <form
                      noValidate
                      onSubmit={(event) => {
                        event.preventDefault();
                        if (validateReservation()) setConfirmingReservation(true);
                      }}
                      className="mt-3 grid gap-4 sm:grid-cols-2"
                    >
                      {reservationErrors.detail && (
                        <p role="alert" className="text-sm text-red-700 sm:col-span-2">{reservationErrors.detail}</p>
                      )}
                      <label className="block text-sm font-medium text-slate-800">
                        Monto del abono (USD)
                        <input
                          type="text"
                          inputMode="decimal"
                          placeholder="Ej.: 5000.00"
                          value={reservation.amount}
                          onChange={(e) => setReservation({ ...reservation, amount: e.target.value })}
                          aria-invalid={Boolean(reservationErrors.amount)}
                          className={inputClass}
                        />
                        {reservationErrors.amount && <span className="block text-xs text-red-700">{reservationErrors.amount}</span>}
                      </label>
                      <label className="block text-sm font-medium text-slate-800">
                        Fecha del abono
                        <input
                          type="date"
                          max={ecuadorToday()}
                          value={reservation.paid_on}
                          onChange={(e) => setReservation({ ...reservation, paid_on: e.target.value })}
                          aria-invalid={Boolean(reservationErrors.paid_on)}
                          className={inputClass}
                        />
                        {reservationErrors.paid_on && <span className="block text-xs text-red-700">{reservationErrors.paid_on}</span>}
                      </label>
                      <label className="block text-sm font-medium text-slate-800">
                        Método
                        <select
                          value={reservation.method}
                          onChange={(e) => setReservation({ ...reservation, method: e.target.value as ReservationMethod | "" })}
                          aria-invalid={Boolean(reservationErrors.method)}
                          className={inputClass}
                        >
                          <option value="">Elige el método…</option>
                          {RESERVATION_METHODS.map((method) => (
                            <option key={method.value} value={method.value}>{method.label}</option>
                          ))}
                        </select>
                        {reservationErrors.method && <span className="block text-xs text-red-700">{reservationErrors.method}</span>}
                      </label>
                      <label className="block text-sm font-medium text-slate-800">
                        Referencia (opcional)
                        <input
                          type="text"
                          maxLength={MAX_RESERVATION_REFERENCE}
                          placeholder="N.º de transferencia, depósito o cheque"
                          value={reservation.reference}
                          onChange={(e) => setReservation({ ...reservation, reference: e.target.value })}
                          aria-invalid={Boolean(reservationErrors.reference)}
                          className={inputClass}
                        />
                        {reservationErrors.reference && <span className="block text-xs text-red-700">{reservationErrors.reference}</span>}
                      </label>
                      <p className="text-xs text-slate-500 sm:col-span-2">
                        La plataforma no cobra: solo registra el abono recibido por los medios de la empresa. El comprobante es opcional y se
                        sube después en &quot;Documentos de la transacción&quot;.
                      </p>
                      <button
                        type="submit"
                        disabled={savingReservation}
                        className="w-full rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-800 disabled:opacity-60 sm:col-span-2 sm:w-auto sm:justify-self-start"
                      >
                        Registrar abono y reservar
                      </button>
                    </form>
                  )}
                </div>
              ) : data.next_status ? (
                <div className="mt-5 rounded-lg border border-blue-100 bg-blue-50/50 p-4">
                  <p className="text-sm font-semibold text-slate-900">Siguiente paso: {data.next_status_display}</p>
                  {needsPrice && (
                    <label className="mt-3 block max-w-xs text-sm font-medium text-slate-800">
                      Precio final acordado (USD)
                      <input
                        type="text"
                        inputMode="decimal"
                        placeholder="Ej.: 142500.00"
                        value={finalPrice}
                        onChange={(e) => setFinalPrice(e.target.value)}
                        aria-invalid={Boolean(finalPrice) && !isPositiveAmount(finalPrice)}
                        className={inputClass}
                      />
                      <span className="mt-1 block text-xs text-slate-500">Mayor que 0, hasta 2 decimales. No cambia el precio público.</span>
                    </label>
                  )}
                  {data.advance_blocked_reason && (
                    <p className="mt-3 text-sm text-amber-900">
                      {data.advance_blocked_reason}{" "}
                      {data.next_status === "PENDIENTE_CIERRE" ? (
                        <a href="#closing-docs-title" className="font-semibold underline">Ver documentos para el cierre</a>
                      ) : (
                        !data.is_frozen && <Link href="/dashboard/agenda" className="font-semibold underline">Ver agenda</Link>
                      )}
                    </p>
                  )}
                  {data.next_status === "PENDIENTE_CIERRE" && !data.advance_blocked_reason && (
                    <p className="mt-3 text-xs text-slate-500">
                      Los documentos para el cierre están aprobados y vigentes.
                    </p>
                  )}
                  {advanceError && <p role="alert" className="mt-3 text-sm text-red-700">{advanceError}</p>}
                  <button
                    type="button"
                    disabled={advanceDisabled || advancing}
                    onClick={() => setConfirming(true)}
                    className="mt-4 w-full rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-800 disabled:cursor-not-allowed disabled:opacity-50 sm:w-auto"
                  >
                    Avanzar a {data.next_status_display}
                  </button>
                </div>
              ) : data.status === "PENDIENTE_CIERRE" ? (
                <p className="mt-5 text-sm text-slate-700">
                  Pendiente de cierre es el último paso del asesor: el administrador confirma el cierre o la devuelve al asesor.
                </p>
              ) : null}

              {/* HU-31: salida a Perdida desde cualquier estado activo */}
              {data.can_mark_lost && (
                <div className="mt-5 border-t border-slate-100 pt-4">
                  <button
                    type="button"
                    onClick={() => setLosing(true)}
                    className="w-full rounded-lg border border-red-300 px-4 py-2 text-sm font-semibold text-red-700 hover:bg-red-50 sm:w-auto"
                  >
                    Marcar como perdida
                  </button>
                  <p className="mt-1 text-xs text-slate-500">
                    Es definitiva: cancela sus visitas programadas y no admite interacciones nuevas.
                  </p>
                </div>
              )}
              {/* DT-158 (DS-53): con la reserva, Perdida pasa por la reversión del admin */}
              {!data.can_mark_lost && data.mark_lost_blocked_reason && (
                <p className="mt-5 border-t border-slate-100 pt-4 text-sm text-slate-600">{data.mark_lost_blocked_reason}</p>
              )}
            </section>

            {/* Lote 8 (DS-54): acciones de cierre, solo para el admin */}
            {isAdmin && data.closing && (
              <ClosingAdminPanel
                key={`${data.id}-${data.status}-${data.agreed_final_price ?? ""}`}
                data={data}
                closing={data.closing}
                onUpdated={(updated, message) => {
                  setLoaded({ key: reload, data: updated, error: "", notFound: false });
                  setNotice(message);
                }}
                onAuthError={handleAuthError}
                onConflict={() => setReload((value) => value + 1)}
              />
            )}

            {/* Lote 9 (DS-57): documentos para el cierre (DT-164, DT-172) y validación del admin (HU-37) */}
            {(data.accepts_transaction_documents || data.status === "PENDIENTE_CIERRE") && (
              <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm" aria-labelledby="closing-docs-title">
                <div className="flex flex-wrap items-center justify-between gap-2">
                  <h2 id="closing-docs-title" className="text-lg font-bold text-slate-900">Documentos para el cierre</h2>
                  <Link href="/dashboard/documents/alerts" className="text-sm font-semibold text-blue-700 hover:underline">
                    Ver alertas de documentos
                  </Link>
                </div>
                {!data.closing_documents.applies ? (
                  <p className="mt-3 text-sm text-slate-600">
                    En arriendo todavía no hay una lista de documentos obligatorios: el cierre no se detiene por documentos.
                  </p>
                ) : (
                  <>
                    <p className="text-xs text-slate-500">
                      Para pasar a Pendiente de cierre y para cerrar, los 5 deben estar aprobados por el administrador y vigentes (el
                      último día de vigencia todavía vale). El contrato de corretaje es el del expediente del inmueble.
                    </p>
                    {data.closing_documents.ready ? (
                      <p role="status" className="mt-3 rounded-lg border border-green-200 bg-green-50 p-3 text-sm text-green-800">
                        Los 5 documentos están aprobados y vigentes.
                      </p>
                    ) : (
                      <p role="status" className="mt-3 rounded-lg border border-amber-300 bg-amber-50 p-3 text-sm text-amber-900">
                        {data.closing_documents.blocked_reason}
                      </p>
                    )}
                    {reviewError && <p role="alert" className="mt-3 text-sm text-red-700">{reviewError}</p>}
                    <ul className="mt-4 space-y-3">
                      {data.closing_documents.items.map((item) => {
                        const summary = data.documents.find((doc) => doc.id === item.document_id) ?? null;
                        const actions = reviewActions(summary?.validation_status ?? null);
                        return (
                          <li key={item.doc_type} className="rounded-lg border border-slate-100 bg-slate-50 p-3 text-sm">
                            <div className="flex flex-wrap items-center justify-between gap-2">
                              <p className="font-semibold text-slate-900">{item.label}</p>
                              <span className={`rounded-full border px-2 py-0.5 text-xs font-semibold ${TONE_CLASSES[stateTone(item.state)]}`}>
                                {item.state_display}
                              </span>
                            </div>
                            {item.problem && <p className="mt-1 text-slate-700">{item.problem[0].toUpperCase() + item.problem.slice(1)}.</p>}
                            {item.version !== null && item.expiration_date && (
                              <p className="mt-1 text-xs text-slate-500">
                                Versión {item.version} · Vigencia {formatDate(item.expiration_date)}
                                {item.expiring_soon || item.state === "expired" ? ` · ${expirationText(item.days_to_expiration)}` : ""}
                                {summary?.validated_by && summary.validated_at
                                  ? ` · Decidido por ${summary.validated_by.name} el ${formatDateTime(summary.validated_at)}`
                                  : ""}
                              </p>
                            )}
                            {item.state === "rejected" && item.rejection_reason && (
                              <p className="mt-1 text-red-800">Motivo del rechazo: {item.rejection_reason}</p>
                            )}
                            {item.state !== "ok" && (
                              <p className="mt-1 text-xs text-slate-500">
                                {item.scope === "property"
                                  ? "Lo sube el asesor del inmueble en su expediente."
                                  : item.doc_type === "ESCRITURA"
                                    ? "Se sube en \"Documentos de la transacción\" con el tipo \"Escrituras\": debe incluir la razón de inscripción."
                                    : "Se sube en \"Documentos de la transacción\"."}
                              </p>
                            )}
                            {data.can_validate_documents && item.document_id && (actions.canApprove || actions.canReject) && (
                              <div className="mt-2 flex flex-wrap gap-2">
                                {actions.canApprove && (
                                  <button
                                    type="button"
                                    disabled={reviewing}
                                    onClick={() => review(item, true)}
                                    className="rounded-lg bg-green-700 px-3 py-1 text-xs font-semibold text-white hover:bg-green-800 disabled:opacity-60"
                                  >
                                    Aprobar
                                  </button>
                                )}
                                {actions.canReject && (
                                  <button
                                    type="button"
                                    disabled={reviewing}
                                    onClick={() => setRejecting(item)}
                                    className="rounded-lg border border-red-300 px-3 py-1 text-xs font-semibold text-red-700 hover:bg-red-50 disabled:opacity-60"
                                  >
                                    Rechazar
                                  </button>
                                )}
                              </div>
                            )}
                          </li>
                        );
                      })}
                    </ul>
                  </>
                )}
              </section>
            )}

            {/* HU-36 (DS-53): documentos de la transacción, versionados */}
            {(data.accepts_transaction_documents || documentGroups.length > 0) && (
              <section className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm" aria-labelledby="deal-docs-title">
                <h2 id="deal-docs-title" className="text-lg font-bold text-slate-900">Documentos de la transacción</h2>
                <p className="text-xs text-slate-500">
                  Solo los ven el asesor de la oportunidad y el administrador. Reemplazar crea una versión nueva: nada se borra y la
                  vigente es la más reciente. El administrador aprueba o rechaza la vigente en &quot;Documentos para el cierre&quot;.
                </p>
                {documentErrors.detail && <p role="alert" className="mt-3 text-sm text-red-700">{documentErrors.detail}</p>}
                {documents?.error && <p role="alert" className="mt-3 text-sm text-red-700">{documents.error}</p>}

                <div className="mt-4 grid gap-6 lg:grid-cols-5">
                  <div className="lg:col-span-3">
                    {!documents ? (
                      <p className="animate-pulse text-sm text-slate-600">Cargando documentos…</p>
                    ) : documentGroups.length === 0 ? (
                      <p className="text-sm text-slate-600">Todavía no hay documentos de la transacción.</p>
                    ) : (
                      <ul className="space-y-3">
                        {documentGroups.map((group) => (
                          <li key={group.docType} className="rounded-lg border border-slate-100 bg-slate-50 p-3 text-sm">
                            <p className="font-semibold text-slate-900">{group.label}</p>
                            {group.current && (
                              <div className="mt-1 flex flex-wrap items-center justify-between gap-2">
                                <span className="text-slate-700">
                                  Vigente: versión {group.current.version} · {group.current.validation_status_display}
                                  {group.current.is_critical && " · Crítico"}
                                  {group.current.is_expired
                                    ? " · Vencido"
                                    : group.current.is_expiring_soon
                                      ? ` · Vence en ${group.current.days_to_expiration} días`
                                      : ""}
                                </span>
                                <button
                                  type="button"
                                  onClick={() => download(group.current!)}
                                  className="rounded-lg border border-blue-300 px-3 py-1 text-xs font-semibold text-blue-700 hover:bg-blue-50"
                                >
                                  Descargar
                                </button>
                              </div>
                            )}
                            {group.current && (
                              <p className="text-xs text-slate-500">
                                Emisión {formatDate(group.current.issue_date)} · Vigencia {formatDate(group.current.expiration_date)} ·
                                Subido por {group.current.uploaded_by_name} el {formatDateTime(group.current.created_at)}
                              </p>
                            )}
                            {group.previous.length > 0 && (
                              <details className="mt-2">
                                <summary className="cursor-pointer text-xs font-semibold text-slate-600">
                                  Versiones anteriores ({group.previous.length})
                                </summary>
                                <ul className="mt-1 space-y-1">
                                  {group.previous.map((row) => (
                                    <li key={row.id} className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-600">
                                      <span>
                                        Versión {row.version} (reemplazada) · {row.uploaded_by_name} · {formatDateTime(row.created_at)}
                                      </span>
                                      <button type="button" onClick={() => download(row)} className="font-semibold text-blue-700 hover:underline">
                                        Descargar
                                      </button>
                                    </li>
                                  ))}
                                </ul>
                              </details>
                            )}
                          </li>
                        ))}
                      </ul>
                    )}
                  </div>

                  <div className="lg:col-span-2">
                    {!data.accepts_transaction_documents ? (
                      <p className="text-sm text-slate-600">
                        En &quot;{data.status_display}&quot; no se cargan documentos nuevos (se cargan de Reservada a Pendiente de cierre).
                      </p>
                    ) : (
                      <form onSubmit={submitDocument} noValidate className="space-y-3">
                        <h3 className="text-sm font-bold text-slate-900">Cargar o reemplazar</h3>
                        <label className="block text-sm font-medium text-slate-800">
                          Tipo
                          <select
                            value={documentDraft.doc_type}
                            onChange={(e) => setDocumentDraft({ ...documentDraft, doc_type: e.target.value as TransactionDocType | "" })}
                            aria-invalid={Boolean(documentErrors.doc_type)}
                            className={inputClass}
                          >
                            <option value="">Elige el tipo…</option>
                            {TRANSACTION_DOC_TYPES.map((type) => (
                              <option key={type.value} value={type.value}>{type.label}</option>
                            ))}
                          </select>
                          {documentErrors.doc_type && <span className="block text-xs text-red-700">{documentErrors.doc_type}</span>}
                        </label>
                        <label className="block text-sm font-medium text-slate-800">
                          Archivo (PDF o imagen, hasta 20 MB)
                          <input
                            key={fileInputKey}
                            type="file"
                            accept="application/pdf,image/jpeg,image/png,image/webp"
                            onChange={(e) => setDocumentDraft({ ...documentDraft, file: e.target.files?.[0] ?? null })}
                            aria-invalid={Boolean(documentErrors.file)}
                            className="mt-1 block w-full text-sm text-slate-700"
                          />
                          {documentErrors.file && <span className="block text-xs text-red-700">{documentErrors.file}</span>}
                        </label>
                        <div className="grid gap-3 sm:grid-cols-2">
                          <label className="block text-sm font-medium text-slate-800">
                            Fecha de emisión
                            <input
                              type="date"
                              value={documentDraft.issue_date}
                              onChange={(e) => setDocumentDraft({ ...documentDraft, issue_date: e.target.value })}
                              aria-invalid={Boolean(documentErrors.issue_date)}
                              className={inputClass}
                            />
                            {documentErrors.issue_date && <span className="block text-xs text-red-700">{documentErrors.issue_date}</span>}
                          </label>
                          <label className="block text-sm font-medium text-slate-800">
                            Fecha de vigencia
                            <input
                              type="date"
                              value={documentDraft.expiration_date}
                              onChange={(e) => setDocumentDraft({ ...documentDraft, expiration_date: e.target.value })}
                              aria-invalid={Boolean(documentErrors.expiration_date)}
                              className={inputClass}
                            />
                            {documentErrors.expiration_date && (
                              <span className="block text-xs text-red-700">{documentErrors.expiration_date}</span>
                            )}
                          </label>
                        </div>
                        <label className="flex items-center gap-2 text-sm text-slate-800">
                          <input
                            type="checkbox"
                            checked={documentDraft.is_critical}
                            onChange={(e) => setDocumentDraft({ ...documentDraft, is_critical: e.target.checked })}
                          />
                          Documento crítico
                        </label>
                        {documentErrors.opportunity && <p className="text-xs text-red-700">{documentErrors.opportunity}</p>}
                        <button
                          type="submit"
                          disabled={uploading}
                          className="w-full rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-800 disabled:opacity-60"
                        >
                          {uploading ? "Subiendo…" : "Subir documento"}
                        </button>
                        <p className="text-xs text-slate-500">Si ya hay uno de ese tipo, el nuevo queda como versión siguiente.</p>
                      </form>
                    )}
                  </div>
                </div>
              </section>
            )}

            {/* HU-30: línea de tiempo y registro de interacciones */}
            <section className="grid gap-6 lg:grid-cols-5">
              <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm lg:col-span-3" aria-labelledby="timeline-title">
                <h2 id="timeline-title" className="text-lg font-bold text-slate-900">Historial</h2>
                <p className="text-xs text-slate-500">Inmutable: los registros no se editan ni se borran.</p>
                {timeline.length === 0 ? (
                  <p className="mt-4 text-sm text-slate-600">Todavía no hay registros.</p>
                ) : (
                  <ol className="mt-4 space-y-3">
                    {timeline.map((item) => (
                      <li key={item.key} className="min-w-0 rounded-lg border border-slate-100 bg-slate-50 p-3">
                        <div className="flex flex-wrap items-center justify-between gap-2 text-xs text-slate-500">
                          {item.kind === "status" ? (
                            <span className="rounded-full bg-blue-100 px-2 py-0.5 font-semibold text-blue-800">Cambio de estado</span>
                          ) : item.kind === "document" ? (
                            <span className="rounded-full bg-violet-100 px-2 py-0.5 font-semibold text-violet-800">
                              {item.entry.scope === "opportunity" ? "Documento de la transacción" : "Documento de la propiedad"}
                            </span>
                          ) : (
                            <span
                              className={`rounded-full px-2 py-0.5 font-semibold ${
                                item.entry.interaction_type === "CONTRAOFERTA"
                                  ? "bg-amber-100 text-amber-900"
                                  : item.entry.interaction_type === "SISTEMA"
                                    ? "bg-slate-200 text-slate-700"
                                    : "bg-green-100 text-green-800"
                              }`}
                            >
                              {item.entry.interaction_type_display}
                            </span>
                          )}
                          <span>{formatDateTime(item.createdAt)}</span>
                        </div>
                        {item.kind === "status" ? (
                          <>
                            <p className="mt-2 text-sm text-slate-800">
                              {item.entry.previous_status_display ? `${item.entry.previous_status_display} → ` : "Apertura en "}
                              <span className="font-semibold">{item.entry.new_status_display}</span>
                            </p>
                            <p className="text-xs text-slate-500">
                              {item.entry.changed_by?.name ?? "Sistema"}{item.entry.reason ? ` · ${item.entry.reason}` : ""}
                            </p>
                          </>
                        ) : item.kind === "document" ? (
                          <>
                            <p className="mt-2 text-sm text-slate-800">
                              {item.entry.doc_type_display} · versión {item.entry.version}
                              {!item.entry.is_current_version && " (reemplazada)"}
                            </p>
                            <p className="text-xs text-slate-500">
                              Validación: {item.entry.validation_status_display} · Subido por {item.entry.uploaded_by?.name ?? "—"}
                            </p>
                          </>
                        ) : (
                          <>
                            <p className="mt-2 whitespace-pre-line break-words text-sm text-slate-800">{item.entry.notes}</p>
                            {item.entry.offered_price && (
                              <p className="mt-1 text-sm font-semibold text-amber-900">Precio ofrecido: {formatMoney(item.entry.offered_price)}</p>
                            )}
                            <p className="mt-1 text-xs text-slate-500">
                              {item.entry.author?.name ?? "Sistema"}
                              {item.entry.visit ? ` · ${visitLabel(item.entry.visit)}` : ""}
                            </p>
                          </>
                        )}
                      </li>
                    ))}
                  </ol>
                )}
              </div>

              <div className="space-y-6 lg:col-span-2">
                <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
                  <h2 className="text-lg font-bold text-slate-900">Registrar interacción</h2>
                  {!data.accepts_interactions ? (
                    <p className="mt-3 text-sm text-slate-600">
                      La oportunidad está en &quot;{data.status_display}&quot;: no se registran interacciones nuevas.
                    </p>
                  ) : (
                    <form onSubmit={submitInteraction} noValidate className="mt-3 space-y-4">
                      {draftErrors.detail && <p role="alert" className="text-sm text-red-700">{draftErrors.detail}</p>}
                      <fieldset>
                        <legend className="text-sm font-medium text-slate-800">Tipo</legend>
                        <div className="mt-1 flex flex-wrap gap-4 text-sm text-slate-800">
                          {(["NOTA", "CONTRAOFERTA"] as const).map((type) => (
                            <label key={type} className="flex items-center gap-2">
                              <input
                                type="radio"
                                name="interaction_type"
                                checked={draft.interaction_type === type}
                                onChange={() => setDraft({ ...draft, interaction_type: type })}
                              />
                              {type === "NOTA" ? "Nota" : "Contraoferta"}
                            </label>
                          ))}
                        </div>
                        {draftErrors.interaction_type && <span className="block text-xs text-red-700">{draftErrors.interaction_type}</span>}
                      </fieldset>
                      <label className="block text-sm font-medium text-slate-800">
                        Observaciones
                        <AutoGrowTextarea
                          value={draft.notes}
                          onValueChange={(value) => setDraft({ ...draft, notes: value })}
                          maxLength={MAX_INTERACTION_NOTES}
                          invalid={Boolean(draftErrors.notes)}
                          placeholder="Qué se habló, acuerdos, próximos pasos…"
                        />
                        {draftErrors.notes && <span className="block text-xs text-red-700">{draftErrors.notes}</span>}
                      </label>
                      {draft.interaction_type === "CONTRAOFERTA" && (
                        <label className="block text-sm font-medium text-slate-800">
                          Precio ofrecido (USD)
                          <input
                            type="text"
                            inputMode="decimal"
                            placeholder="Ej.: 140000"
                            value={draft.offered_price}
                            onChange={(e) => setDraft({ ...draft, offered_price: e.target.value })}
                            aria-invalid={Boolean(draftErrors.offered_price)}
                            className={inputClass}
                          />
                          <span className="mt-1 block text-xs text-slate-500">No cambia el precio público de la propiedad.</span>
                          {draftErrors.offered_price && <span className="block text-xs text-red-700">{draftErrors.offered_price}</span>}
                        </label>
                      )}
                      {data.visits.length > 0 && (
                        <label className="block text-sm font-medium text-slate-800">
                          Visita relacionada (opcional)
                          <select
                            value={draft.visit}
                            onChange={(e) => setDraft({ ...draft, visit: e.target.value })}
                            className={inputClass}
                          >
                            <option value="">Ninguna</option>
                            {data.visits.map((visit) => (
                              <option key={visit.id} value={visit.id}>
                                {formatDateTime(visit.scheduled_start)} · {visit.status_display}
                              </option>
                            ))}
                          </select>
                          {draftErrors.visit && <span className="block text-xs text-red-700">{draftErrors.visit}</span>}
                        </label>
                      )}
                      <button
                        type="submit"
                        disabled={savingInteraction}
                        className="w-full rounded-lg bg-blue-700 px-4 py-2 text-sm font-semibold text-white hover:bg-blue-800 disabled:opacity-60"
                      >
                        {savingInteraction ? "Guardando…" : "Registrar"}
                      </button>
                    </form>
                  )}
                </div>

                <div className="rounded-xl border border-slate-200 bg-white p-5 shadow-sm">
                  <h2 className="text-lg font-bold text-slate-900">Visitas</h2>
                  {data.visits.length === 0 ? (
                    <p className="mt-2 text-sm text-slate-600">Sin visitas registradas.</p>
                  ) : (
                    <ul className="mt-2 space-y-2 text-sm">
                      {data.visits.map((visit) => (
                        <li key={visit.id} className="flex flex-wrap justify-between gap-2 text-slate-700">
                          <span>{formatDateTime(visit.scheduled_start)}</span>
                          <span className="font-semibold">{visit.status_display}</span>
                        </li>
                      ))}
                    </ul>
                  )}
                </div>
              </div>
            </section>
          </>
        )}
      </div>

      <Dialog
        open={confirming}
        title={`¿Avanzar a "${data?.next_status_display ?? ""}"?`}
        confirmLabel="Avanzar"
        tone="warning"
        busy={advancing}
        onConfirm={confirmAdvance}
        onCancel={() => setConfirming(false)}
      >
        <p>El cambio queda en el historial con tu usuario, fecha y hora, y no se puede deshacer manualmente.</p>
        {needsPrice && isPositiveAmount(finalPrice) && (
          <p className="mt-2">Precio final acordado: <span className="font-semibold">{formatMoney(finalPrice.trim())}</span></p>
        )}
      </Dialog>

      <Dialog
        open={confirmingReservation}
        title="¿Registrar el abono y reservar el inmueble?"
        confirmLabel="Registrar abono"
        tone="warning"
        busy={savingReservation}
        onConfirm={confirmReservation}
        onCancel={() => setConfirmingReservation(false)}
      >
        <p>
          En un solo paso: la oportunidad pasa a &quot;Reservada&quot;, el inmueble queda Reservado (no admite otra reserva ni nuevas
          visitas desde el portal) y las demás oportunidades del inmueble quedan congeladas.
        </p>
        {isPositiveAmount(reservation.amount) && (
          <p className="mt-2">
            Abono: <span className="font-semibold">{formatMoney(reservation.amount.trim())}</span>
            {reservation.paid_on && ` · ${formatDate(reservation.paid_on)}`}
            {reservation.method && ` · ${RESERVATION_METHODS.find((m) => m.value === reservation.method)?.label}`}
          </p>
        )}
        <p className="mt-2">El abono no se edita ni se borra después.</p>
      </Dialog>

      <Dialog
        open={losing}
        title="¿Marcar la oportunidad como perdida?"
        confirmLabel="Marcar como perdida"
        tone="danger"
        busy={savingLoss}
        onConfirm={confirmLoss}
        onCancel={closeLossDialog}
      >
        <p>Es definitiva: queda en el historial con tu usuario, fecha y hora, y se cancelan sus visitas programadas.</p>
        <label className="mt-3 block text-sm font-medium text-slate-800">
          Motivo
          <select
            value={lossReason}
            onChange={(e) => setLossReason(e.target.value as LossReason | "")}
            aria-invalid={Boolean(lossError) && !lossReason}
            className={inputClass}
          >
            <option value="">Elige el motivo…</option>
            {LOSS_REASONS.map((reason) => (
              <option key={reason.value} value={reason.value}>{reason.label}</option>
            ))}
          </select>
        </label>
        <label className="mt-3 block text-sm font-medium text-slate-800">
          Observación (opcional)
          <AutoGrowTextarea
            value={lossNotes}
            onValueChange={setLossNotes}
            maxLength={MAX_LOSS_NOTES}
            placeholder="Detalle que ayude a entender la pérdida"
          />
        </label>
        {lossError && <p role="alert" className="mt-2 text-sm text-red-700">{lossError}</p>}
      </Dialog>
      <Dialog
        open={rejecting !== null}
        title={`¿Rechazar "${rejecting?.label ?? ""}"?`}
        confirmLabel="Rechazar"
        tone="danger"
        busy={reviewing}
        onConfirm={() => rejecting && review(rejecting, false)}
        onCancel={closeRejectDialog}
      >
        <p>El asesor verá el motivo y recibirá un correo para subir una versión nueva. Puedes cambiar tu decisión después.</p>
        <label className="mt-3 block text-sm font-medium text-slate-800">
          Motivo del rechazo
          <AutoGrowTextarea
            value={rejectReason}
            onValueChange={setRejectReason}
            maxLength={MAX_REJECTION_REASON}
            placeholder="Qué hay que corregir"
          />
        </label>
        {rejectError && <p role="alert" className="mt-2 text-sm text-red-700">{rejectError}</p>}
      </Dialog>
    </main>
  );
}
