"use client";

import { useEffect, useId, useMemo, useRef, useState } from "react";
import { ApiError, authFetch } from "@/lib/api";
import {
  filterCompatibleFeatureIds,
  getQuickPickFeatures,
  groupRemainingFeaturesByCategory,
  splitSearchMatches,
  validateCustomFeatureName,
} from "@/lib/propertyFeatures";
import type { PropertyFeature, PropertyType } from "@/types/property";

type PropertyFeaturesSelectorProps = {
  propertyType: PropertyType;
  selectedIds: number[];
  onChange: (nextIds: number[]) => void;
};

type DropdownOption =
  | { kind: "available"; feature: PropertyFeature }
  | { kind: "selected"; feature: PropertyFeature }
  | { kind: "create"; cleanName: string };

export default function PropertyFeaturesSelector({
  propertyType,
  selectedIds,
  onChange,
}: PropertyFeaturesSelectorProps) {
  const searchInputId = useId();
  const listboxId = useId();
  const comboboxRef = useRef<HTMLDivElement>(null);

  const [catalog, setCatalog] = useState<PropertyFeature[]>([]);
  const [loadedForType, setLoadedForType] = useState<PropertyType | null>(null);
  const [loadError, setLoadError] = useState("");
  const [searchQuery, setSearchQuery] = useState("");
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const [highlightedIndex, setHighlightedIndex] = useState(-1);
  const [accordionOpen, setAccordionOpen] = useState(false);
  const [creating, setCreating] = useState(false);
  const [actionError, setActionError] = useState("");
  const [typeChangeNotice, setTypeChangeNotice] = useState("");

  // Estado para edición/eliminación inline de atributos personalizados
  const [editingFeatureId, setEditingFeatureId] = useState<number | null>(null);
  const [editingName, setEditingName] = useState("");
  const [confirmDeleteId, setConfirmDeleteId] = useState<number | null>(null);
  const [busyCustomId, setBusyCustomId] = useState<number | null>(null);

  const selectedIdsRef = useRef(selectedIds);
  const onChangeRef = useRef(onChange);

  useEffect(() => {
    selectedIdsRef.current = selectedIds;
    onChangeRef.current = onChange;
  }, [selectedIds, onChange]);

  useEffect(() => {
    let active = true;

    async function fetchFeatures() {
      try {
        const data = await authFetch<PropertyFeature[]>(
          `/api/auth/property-features/?property_type=${encodeURIComponent(propertyType)}`,
        );
        if (!active) return;
        const list = Array.isArray(data) ? data : [];
        setCatalog(list);
        setLoadError("");

        const { kept, removedCount } = filterCompatibleFeatureIds(selectedIdsRef.current, list);
        if (removedCount > 0) {
          onChangeRef.current(kept);
          setTypeChangeNotice(
            removedCount === 1
              ? "Se quitó 1 atributo que no aplica al nuevo tipo de inmueble."
              : `Se quitaron ${removedCount} atributos que no aplican al nuevo tipo de inmueble.`,
          );
        } else {
          setTypeChangeNotice("");
        }
      } catch (err) {
        if (!active) return;
        setLoadError(
          err instanceof ApiError
            ? err.message
            : "No se pudieron cargar los atributos para este tipo de inmueble.",
        );
      } finally {
        if (active) setLoadedForType(propertyType);
      }
    }

    void fetchFeatures();

    return () => {
      active = false;
    };
  }, [propertyType]);

  // Cerrar el dropdown al hacer clic fuera del combobox
  useEffect(() => {
    function handleOutsideClick(event: MouseEvent) {
      if (comboboxRef.current && !comboboxRef.current.contains(event.target as Node)) {
        setDropdownOpen(false);
        setHighlightedIndex(-1);
      }
    }
    document.addEventListener("mousedown", handleOutsideClick);
    return () => document.removeEventListener("mousedown", handleOutsideClick);
  }, []);

  const loading = loadedForType !== propertyType;
  const selectedSet = useMemo(() => new Set(selectedIds), [selectedIds]);

  const quickPicks = useMemo(
    () => getQuickPickFeatures(catalog, propertyType, 8),
    [catalog, propertyType],
  );
  const quickPickIds = useMemo(() => new Set(quickPicks.map((item) => item.id)), [quickPicks]);

  const categoryGroups = useMemo(
    () => groupRemainingFeaturesByCategory(catalog, quickPickIds),
    [catalog, quickPickIds],
  );
  const remainingCount = useMemo(
    () => categoryGroups.reduce((sum, group) => sum + group.items.length, 0),
    [categoryGroups],
  );

  const selectedFeatures = useMemo(
    () => catalog.filter((item) => selectedSet.has(item.id)),
    [catalog, selectedSet],
  );

  const customValidation = useMemo(() => validateCustomFeatureName(searchQuery), [searchQuery]);
  const hasTypedText = searchQuery.trim().length > 0;

  const hasExactMatch = useMemo(() => {
    if (!customValidation.slug) return false;
    return catalog.some((item) => item.slug === customValidation.slug);
  }, [catalog, customValidation.slug]);

  const { available: availableMatches, selected: selectedMatches } = useMemo(
    () => splitSearchMatches(catalog, searchQuery, selectedSet, 8),
    [catalog, searchQuery, selectedSet],
  );

  const dropdownOptions = useMemo<DropdownOption[]>(() => {
    const items: DropdownOption[] = [];
    for (const feature of availableMatches) {
      items.push({ kind: "available", feature });
    }
    for (const feature of selectedMatches) {
      items.push({ kind: "selected", feature });
    }
    if (customValidation.valid && !hasExactMatch) {
      items.push({ kind: "create", cleanName: customValidation.cleanName });
    }
    return items;
  }, [availableMatches, selectedMatches, customValidation, hasExactMatch]);

  function toggleFeature(featureId: number) {
    setActionError("");
    if (selectedSet.has(featureId)) {
      onChange(selectedIds.filter((id) => id !== featureId));
    } else {
      onChange([...selectedIds, featureId]);
    }
  }

  async function handleCreateCustom(nameToCreate: string) {
    const check = validateCustomFeatureName(nameToCreate);
    if (!check.valid || creating) {
      if (!check.valid && hasTypedText) setActionError(check.error);
      return;
    }

    setCreating(true);
    setActionError("");
    try {
      const created = await authFetch<PropertyFeature>("/api/auth/property-features/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: check.cleanName }),
      });

      setCatalog((prev) =>
        prev.some((item) => item.id === created.id) ? prev : [...prev, created],
      );
      if (!selectedSet.has(created.id)) {
        onChange([...selectedIds, created.id]);
      }
      setSearchQuery("");
      setDropdownOpen(false);
      setHighlightedIndex(-1);
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.message : "No se pudo agregar el atributo personalizado.",
      );
    } finally {
      setCreating(false);
    }
  }

  async function handleRenameCustom(featureId: number) {
    const check = validateCustomFeatureName(editingName);
    if (!check.valid) {
      setActionError(check.error);
      return;
    }
    setBusyCustomId(featureId);
    setActionError("");
    try {
      const updated = await authFetch<PropertyFeature>(`/api/auth/property-features/${featureId}/`, {
        method: "PATCH",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: check.cleanName }),
      });
      setCatalog((prev) => prev.map((item) => (item.id === featureId ? updated : item)));
      setEditingFeatureId(null);
      setEditingName("");
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.message : "No se pudo actualizar el atributo personalizado.",
      );
    } finally {
      setBusyCustomId(null);
    }
  }

  async function handleDeleteCustom(featureId: number) {
    setBusyCustomId(featureId);
    setActionError("");
    try {
      await authFetch(`/api/auth/property-features/${featureId}/`, {
        method: "DELETE",
      });
      setCatalog((prev) => prev.filter((item) => item.id !== featureId));
      if (selectedSet.has(featureId)) {
        onChange(selectedIds.filter((id) => id !== featureId));
      }
      setConfirmDeleteId(null);
      if (editingFeatureId === featureId) {
        setEditingFeatureId(null);
      }
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.message : "No se pudo eliminar el atributo personalizado.",
      );
    } finally {
      setBusyCustomId(null);
    }
  }

  function handleOptionAction(option: DropdownOption) {
    if (option.kind === "available" || option.kind === "selected") {
      toggleFeature(option.feature.id);
      setSearchQuery("");
      setDropdownOpen(false);
      setHighlightedIndex(-1);
    } else {
      void handleCreateCustom(option.cleanName);
    }
  }

  function handleInputKeyDown(e: React.KeyboardEvent<HTMLInputElement>) {
    if (e.key === "Escape") {
      setDropdownOpen(false);
      setHighlightedIndex(-1);
      return;
    }

    if (e.key === "ArrowDown") {
      e.preventDefault();
      setDropdownOpen(true);
      if (dropdownOptions.length > 0) {
        setHighlightedIndex((prev) => (prev + 1) % dropdownOptions.length);
      }
      return;
    }

    if (e.key === "ArrowUp") {
      e.preventDefault();
      setDropdownOpen(true);
      if (dropdownOptions.length > 0) {
        setHighlightedIndex((prev) => (prev <= 0 ? dropdownOptions.length - 1 : prev - 1));
      }
      return;
    }

    if (e.key === "Enter") {
      if (!dropdownOpen) return;
      e.preventDefault();
      if (highlightedIndex >= 0 && highlightedIndex < dropdownOptions.length) {
        handleOptionAction(dropdownOptions[highlightedIndex]);
      } else if (customValidation.valid && !hasExactMatch) {
        void handleCreateCustom(customValidation.cleanName);
      } else if (availableMatches.length === 1) {
        handleOptionAction({ kind: "available", feature: availableMatches[0] });
      }
    }
  }

  return (
    <div className="space-y-3 rounded-xl border border-slate-200 bg-slate-50/70 p-4">
      <div className="flex flex-wrap items-center justify-between gap-2">
        <div>
          <h4 className="text-sm font-semibold text-slate-900">Atributos del inmueble</h4>
          <p className="text-xs text-slate-500">
            Elige las características principales o busca para agregar otras.
          </p>
        </div>
      </div>

      {selectedFeatures.length > 0 && (
        <div className="rounded-lg border border-blue-100 bg-white p-2.5">
          <div className="mb-1.5 flex items-center justify-between gap-2">
            <span className="text-xs font-semibold text-slate-700">
              Seleccionados ({selectedFeatures.length})
            </span>
            {selectedFeatures.length > 3 && (
              <button
                type="button"
                onClick={() => onChange([])}
                className="text-xs font-medium text-slate-500 underline-offset-2 hover:text-red-600 hover:underline"
              >
                Limpiar todo
              </button>
            )}
          </div>
          <div className="flex flex-wrap gap-1.5">
            {selectedFeatures.map((feature) => (
              <span
                key={feature.id}
                className="inline-flex items-center gap-1 rounded-full bg-blue-50 px-2.5 py-1 text-xs font-medium text-blue-800 ring-1 ring-blue-200"
              >
                {feature.name}
                <button
                  type="button"
                  onClick={() => toggleFeature(feature.id)}
                  aria-label={`Quitar ${feature.name}`}
                  className="rounded-full px-1 text-blue-700 hover:bg-blue-100"
                >
                  ×
                </button>
              </span>
            ))}
          </div>
        </div>
      )}

      {typeChangeNotice && (
        <p className="rounded-lg border border-amber-200 bg-amber-50 px-3 py-2 text-xs text-amber-800">
          {typeChangeNotice}
        </p>
      )}

      {loadError && (
        <p role="alert" className="rounded-lg border border-red-200 bg-red-50 px-3 py-2 text-xs text-red-700">
          {loadError}
        </p>
      )}

      {actionError && (
        <p role="alert" className="rounded-lg border border-red-200 bg-red-50 px-3 py-2 text-xs text-red-700">
          {actionError}
        </p>
      )}

      {loading ? (
        <p className="text-xs text-slate-500">Cargando atributos disponibles…</p>
      ) : (
        <>
          {quickPicks.length > 0 && (
            <div>
              <p className="mb-2 text-xs font-medium text-slate-600">Sugeridos para este tipo</p>
              <div className="flex flex-wrap gap-2">
                {quickPicks.map((feature) => {
                  const active = selectedSet.has(feature.id);
                  return (
                    <button
                      key={feature.id}
                      type="button"
                      aria-pressed={active}
                      onClick={() => toggleFeature(feature.id)}
                      className={`rounded-full px-3 py-1.5 text-xs font-medium transition ${
                        active
                          ? "bg-blue-700 text-white shadow-sm"
                          : "border border-slate-300 bg-white text-slate-700 hover:border-blue-300 hover:bg-blue-50/60"
                      }`}
                    >
                      {active ? "✓ " : "+ "}
                      {feature.name}
                    </button>
                  );
                })}
              </div>
            </div>
          )}

          <div ref={comboboxRef} className="relative">
            <label htmlFor={searchInputId} className="mb-1 block text-xs font-medium text-slate-600">
              Buscar o agregar atributo
            </label>
            <input
              id={searchInputId}
              type="text"
              role="combobox"
              aria-expanded={dropdownOpen}
              aria-controls={listboxId}
              aria-autocomplete="list"
              value={searchQuery}
              onFocus={() => setDropdownOpen(true)}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setDropdownOpen(true);
                setHighlightedIndex(-1);
                setActionError("");
              }}
              onKeyDown={handleInputKeyDown}
              placeholder="Ej. Sauna, Vista panorámica, Amoblado…"
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 placeholder:text-slate-400 focus:border-blue-600 focus:outline-none focus:ring-2 focus:ring-blue-600/20"
            />
            {dropdownOpen && (
              <div
                id={listboxId}
                role="listbox"
                className="mt-1 max-h-60 overflow-y-auto rounded-lg border border-slate-200 bg-white py-1 shadow-lg"
              >
                {availableMatches.map((feature, idx) => {
                  const isHighlighted = highlightedIndex === idx;
                  return (
                    <button
                      key={feature.id}
                      type="button"
                      role="option"
                      aria-selected={isHighlighted}
                      onMouseEnter={() => setHighlightedIndex(idx)}
                      onClick={() => handleOptionAction({ kind: "available", feature })}
                      className={`flex w-full items-center justify-between px-3 py-2 text-left text-sm ${
                        isHighlighted ? "bg-blue-50 text-blue-900" : "text-slate-700 hover:bg-slate-50"
                      }`}
                    >
                      <span>{feature.name}</span>
                      <span className="text-xs font-medium text-slate-400">{feature.category_label}</span>
                    </button>
                  );
                })}

                {selectedMatches.length > 0 && (
                  <div className="border-t border-slate-100 pt-1">
                    <p className="px-3 py-1 text-[11px] font-semibold uppercase tracking-wide text-slate-400">
                      Ya seleccionados
                    </p>
                    {selectedMatches.map((feature, sIdx) => {
                      const optionIndex = availableMatches.length + sIdx;
                      const isHighlighted = highlightedIndex === optionIndex;
                      return (
                        <button
                          key={feature.id}
                          type="button"
                          role="option"
                          aria-selected={isHighlighted}
                          onMouseEnter={() => setHighlightedIndex(optionIndex)}
                          onClick={() => handleOptionAction({ kind: "selected", feature })}
                          className={`flex w-full items-center justify-between px-3 py-1.5 text-left text-sm ${
                            isHighlighted ? "bg-red-50 text-red-900" : "text-slate-600 hover:bg-slate-50"
                          }`}
                        >
                          <span>{feature.name}</span>
                          <span className="text-xs font-semibold text-red-600">Quitar</span>
                        </button>
                      );
                    })}
                  </div>
                )}

                {customValidation.valid && !hasExactMatch && (
                  <button
                    type="button"
                    role="option"
                    aria-selected={highlightedIndex === dropdownOptions.length - 1}
                    disabled={creating}
                    onMouseEnter={() => setHighlightedIndex(dropdownOptions.length - 1)}
                    onClick={() => void handleCreateCustom(customValidation.cleanName)}
                    className={`flex w-full items-center gap-2 border-t border-slate-100 px-3 py-2 text-left text-sm font-semibold text-blue-700 disabled:opacity-60 ${
                      highlightedIndex === dropdownOptions.length - 1 ? "bg-blue-50" : "hover:bg-blue-50"
                    }`}
                  >
                    <span>
                      {creating
                        ? "Agregando…"
                        : `+ Agregar "${customValidation.cleanName}" como personalizado`}
                    </span>
                  </button>
                )}

                {hasTypedText && !customValidation.valid && (
                  <p className="border-t border-slate-100 px-3 py-2 text-xs text-slate-500">
                    {customValidation.error}
                  </p>
                )}

                {dropdownOptions.length === 0 && !hasTypedText && (
                  <p className="px-3 py-2 text-xs text-slate-500">
                    Todos los atributos sugeridos ya están seleccionados o escribe para crear uno.
                  </p>
                )}
              </div>
            )}
          </div>

          {categoryGroups.length > 0 && (
            <div className="border-t border-slate-200 pt-2">
              <button
                type="button"
                aria-expanded={accordionOpen}
                onClick={() => setAccordionOpen((prev) => !prev)}
                className="inline-flex items-center gap-2 rounded-lg px-2 py-2 text-xs font-semibold text-slate-700 transition hover:bg-slate-100 hover:text-blue-700"
              >
                <span>
                  Ver más por categoría{" "}
                  <span className="font-normal text-slate-500">({remainingCount})</span>
                </span>
                <svg
                  className={`h-4 w-4 text-slate-500 transition-transform ${accordionOpen ? "rotate-180" : ""}`}
                  viewBox="0 0 24 24"
                  fill="none"
                  stroke="currentColor"
                  strokeWidth={2}
                  strokeLinecap="round"
                  strokeLinejoin="round"
                  aria-hidden="true"
                >
                  <path d="m6 9 6 6 6-6" />
                </svg>
              </button>
              {accordionOpen && (
                <div className="mt-3 space-y-4 pb-6">
                  {categoryGroups.map((group) => (
                    <div key={group.category}>
                      <p className="mb-2 text-xs font-semibold text-slate-500">{group.label}</p>
                      <div className="flex flex-wrap gap-2.5">
                        {group.items.map((feature) => {
                          const active = selectedSet.has(feature.id);
                          const isCustom = !feature.is_base;
                          const isEditing = editingFeatureId === feature.id;
                          const isConfirmingDelete = confirmDeleteId === feature.id;
                          const isBusy = busyCustomId === feature.id;

                          if (isCustom && isEditing) {
                            return (
                              <div
                                key={feature.id}
                                className="inline-flex items-center gap-1.5 rounded-full border border-blue-400 bg-white px-2.5 py-1 shadow-sm"
                              >
                                <input
                                  type="text"
                                  value={editingName}
                                  onChange={(e) => setEditingName(e.target.value)}
                                  aria-label={`Nuevo nombre para ${feature.name}`}
                                  className="w-36 rounded-full border border-slate-200 px-2.5 py-0.5 text-xs text-slate-900 focus:border-blue-600 focus:outline-none"
                                />
                                <button
                                  type="button"
                                  disabled={isBusy}
                                  onClick={() => void handleRenameCustom(feature.id)}
                                  className="rounded-full bg-blue-700 px-2.5 py-0.5 text-xs font-semibold text-white transition hover:bg-blue-800 disabled:opacity-50"
                                >
                                  Guardar
                                </button>
                                <button
                                  type="button"
                                  onClick={() => {
                                    setEditingFeatureId(null);
                                    setEditingName("");
                                  }}
                                  className="rounded-full px-2 py-0.5 text-xs font-medium text-slate-600 transition hover:bg-slate-100"
                                >
                                  Cancelar
                                </button>
                              </div>
                            );
                          }

                          if (isCustom) {
                            return (
                              <div
                                key={feature.id}
                                className={`inline-flex items-center overflow-hidden rounded-full border text-xs font-medium transition ${
                                  active ? "border-blue-700 bg-white" : "border-slate-300 bg-white"
                                }`}
                              >
                                <button
                                  type="button"
                                  aria-pressed={active}
                                  onClick={() => toggleFeature(feature.id)}
                                  className={`px-3 py-1.5 text-left transition ${
                                    active
                                      ? "bg-blue-700 text-white hover:bg-blue-800"
                                      : "bg-white text-slate-700 hover:bg-blue-50/60"
                                  }`}
                                >
                                  {active ? "✓ " : ""}
                                  {feature.name}
                                </button>
                                <div className="inline-flex items-center gap-0.5 border-l border-slate-200 bg-white px-1.5 py-0.5">
                                  {!isConfirmingDelete ? (
                                    <>
                                      <button
                                        type="button"
                                        aria-label={`Editar atributo personalizado: ${feature.name}`}
                                        title="Editar atributo personalizado"
                                        onClick={() => {
                                          setEditingFeatureId(feature.id);
                                          setEditingName(feature.name);
                                          setConfirmDeleteId(null);
                                        }}
                                        className="rounded-full p-1 text-slate-600 transition hover:bg-slate-100 hover:text-blue-700"
                                      >
                                        <svg
                                          className="h-4 w-4"
                                          viewBox="0 0 24 24"
                                          fill="none"
                                          stroke="currentColor"
                                          strokeWidth={1.85}
                                          strokeLinecap="round"
                                          strokeLinejoin="round"
                                          aria-hidden="true"
                                        >
                                          <path d="M12 20h9" />
                                          <path d="M16.5 3.5a2.1 2.1 0 0 1 3 3L7 19l-4 1 1-4Z" />
                                        </svg>
                                      </button>
                                      <button
                                        type="button"
                                        aria-label={`Eliminar atributo personalizado: ${feature.name}`}
                                        title="Eliminar atributo personalizado"
                                        onClick={() => {
                                          setConfirmDeleteId(feature.id);
                                          setEditingFeatureId(null);
                                        }}
                                        className="rounded-full p-1 text-slate-600 transition hover:bg-red-50 hover:text-red-600"
                                      >
                                        <svg
                                          className="h-4 w-4"
                                          viewBox="0 0 24 24"
                                          fill="none"
                                          stroke="currentColor"
                                          strokeWidth={1.85}
                                          strokeLinecap="round"
                                          strokeLinejoin="round"
                                          aria-hidden="true"
                                        >
                                          <path d="M3 6h18" />
                                          <path d="M19 6v14c0 1-1 2-2 2H7c-1 0-2-1-2-2V6" />
                                          <path d="M8 6V4c0-1 1-2 2-2h4c1 0 2 1 2 2v2" />
                                        </svg>
                                      </button>
                                    </>
                                  ) : (
                                    <span className="inline-flex items-center gap-1 rounded-full bg-red-50 px-1.5 py-0.5 text-xs">
                                      <button
                                        type="button"
                                        disabled={isBusy}
                                        aria-label={`Confirmar eliminar ${feature.name}`}
                                        onClick={() => void handleDeleteCustom(feature.id)}
                                        className="rounded-full bg-red-600 px-2 py-0.5 text-[11px] font-semibold text-white transition hover:bg-red-700 disabled:opacity-50"
                                      >
                                        Eliminar
                                      </button>
                                      <button
                                        type="button"
                                        aria-label={`Cancelar eliminar ${feature.name}`}
                                        onClick={() => setConfirmDeleteId(null)}
                                        className="rounded-full px-1.5 py-0.5 text-[11px] font-medium text-slate-600 transition hover:bg-white"
                                      >
                                        No
                                      </button>
                                    </span>
                                  )}
                                </div>
                              </div>
                            );
                          }

                          return (
                            <button
                              key={feature.id}
                              type="button"
                              aria-pressed={active}
                              onClick={() => toggleFeature(feature.id)}
                              className={`rounded-full px-2.5 py-1 text-xs font-medium transition ${
                                active
                                  ? "bg-blue-700 text-white"
                                  : "border border-slate-300 bg-white text-slate-700 hover:border-blue-300"
                              }`}
                            >
                              {active ? "✓ " : ""}
                              {feature.name}
                            </button>
                          );
                        })}
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          )}
        </>
      )}
    </div>
  );
}
