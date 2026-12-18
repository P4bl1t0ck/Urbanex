"use client";

import { useEffect, useId, useMemo, useRef, useState } from "react";
import { ApiError, authFetch } from "@/lib/api";
import {
  filterCompatibleFeatureIds,
  getQuickPickFeatures,
  groupRemainingFeaturesByCategory,
  normalizeFeatureKey,
} from "@/lib/propertyFeatures";
import type { PropertyFeature, PropertyType } from "@/types/property";

type PropertyFeaturesSelectorProps = {
  propertyType: PropertyType;
  selectedIds: number[];
  onChange: (nextIds: number[]) => void;
};

export default function PropertyFeaturesSelector({
  propertyType,
  selectedIds,
  onChange,
}: PropertyFeaturesSelectorProps) {
  const searchInputId = useId();
  const [catalog, setCatalog] = useState<PropertyFeature[]>([]);
  const [loadedForType, setLoadedForType] = useState<PropertyType | null>(null);
  const [loadError, setLoadError] = useState("");
  const [searchQuery, setSearchQuery] = useState("");
  const [dropdownOpen, setDropdownOpen] = useState(false);
  const [accordionOpen, setAccordionOpen] = useState(false);
  const [creating, setCreating] = useState(false);
  const [actionError, setActionError] = useState("");
  const [typeChangeNotice, setTypeChangeNotice] = useState("");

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

  const loading = loadedForType !== propertyType;

  const selectedSet = useMemo(() => new Set(selectedIds), [selectedIds]);

  const quickPicks = useMemo(
    () => getQuickPickFeatures(catalog, propertyType, 8),
    [catalog, propertyType],
  );
  const quickPickIds = useMemo(
    () => new Set(quickPicks.map((item) => item.id)),
    [quickPicks],
  );

  const categoryGroups = useMemo(
    () => groupRemainingFeaturesByCategory(catalog, quickPickIds),
    [catalog, quickPickIds],
  );

  const selectedFeatures = useMemo(
    () => catalog.filter((item) => selectedSet.has(item.id)),
    [catalog, selectedSet],
  );

  const cleanQuery = searchQuery.trim().replace(/\s+/g, " ");
  const normalizedQuery = normalizeFeatureKey(cleanQuery);

  const searchMatches = useMemo(() => {
    if (!cleanQuery) return catalog.slice(0, 8);
    const lower = cleanQuery.toLowerCase();
    return catalog
      .filter(
        (item) =>
          item.name.toLowerCase().includes(lower) ||
          (normalizedQuery && item.slug.includes(normalizedQuery)),
      )
      .slice(0, 8);
  }, [catalog, cleanQuery, normalizedQuery]);

  const hasExactMatch = useMemo(() => {
    if (!normalizedQuery) return true;
    return catalog.some((item) => item.slug === normalizedQuery);
  }, [catalog, normalizedQuery]);

  function toggleFeature(featureId: number) {
    setActionError("");
    if (selectedSet.has(featureId)) {
      onChange(selectedIds.filter((id) => id !== featureId));
    } else {
      onChange([...selectedIds, featureId]);
    }
  }

  async function handleCreateCustom() {
    if (!cleanQuery || !normalizedQuery || creating) return;
    setCreating(true);
    setActionError("");
    try {
      const created = (await authFetch("/api/auth/property-features/", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: cleanQuery }),
      })) as PropertyFeature;

      setCatalog((prev) =>
        prev.some((item) => item.id === created.id) ? prev : [...prev, created],
      );
      if (!selectedSet.has(created.id)) {
        onChange([...selectedIds, created.id]);
      }
      setSearchQuery("");
      setDropdownOpen(false);
    } catch (err) {
      setActionError(
        err instanceof ApiError ? err.message : "No se pudo agregar el atributo personalizado.",
      );
    } finally {
      setCreating(false);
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
        {selectedFeatures.length > 0 && (
          <span className="rounded-full bg-blue-50 px-2.5 py-0.5 text-xs font-semibold text-blue-700 ring-1 ring-blue-200">
            {selectedFeatures.length} seleccionado{selectedFeatures.length === 1 ? "" : "s"}
          </span>
        )}
      </div>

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

          <div className="relative">
            <label htmlFor={searchInputId} className="mb-1 block text-xs font-medium text-slate-600">
              Buscar o agregar atributo
            </label>
            <input
              id={searchInputId}
              type="text"
              value={searchQuery}
              onFocus={() => setDropdownOpen(true)}
              onChange={(e) => {
                setSearchQuery(e.target.value);
                setDropdownOpen(true);
                setActionError("");
              }}
              onKeyDown={(e) => {
                if (e.key === "Escape") {
                  setDropdownOpen(false);
                } else if (e.key === "Enter" && !hasExactMatch && cleanQuery) {
                  e.preventDefault();
                  void handleCreateCustom();
                }
              }}
              placeholder="Ej. Sauna, Paneles solares, Piscina…"
              className="w-full rounded-lg border border-slate-300 bg-white px-3 py-2 text-sm text-slate-900 placeholder:text-slate-400 focus:border-blue-600 focus:outline-none focus:ring-2 focus:ring-blue-600/20"
            />
            {dropdownOpen && (searchMatches.length > 0 || (!hasExactMatch && cleanQuery)) && (
              <div className="mt-1 max-h-52 overflow-y-auto rounded-lg border border-slate-200 bg-white py-1 shadow-lg">
                {searchMatches.map((feature) => {
                  const active = selectedSet.has(feature.id);
                  return (
                    <button
                      key={feature.id}
                      type="button"
                      onClick={() => {
                        toggleFeature(feature.id);
                        setDropdownOpen(false);
                        setSearchQuery("");
                      }}
                      className="flex w-full items-center justify-between px-3 py-2 text-left text-sm text-slate-700 hover:bg-slate-50"
                    >
                      <span>{feature.name}</span>
                      <span className="text-xs font-medium text-slate-400">
                        {active ? "Seleccionado" : feature.category_label}
                      </span>
                    </button>
                  );
                })}
                {!hasExactMatch && cleanQuery && normalizedQuery && (
                  <button
                    type="button"
                    disabled={creating}
                    onClick={() => void handleCreateCustom()}
                    className="flex w-full items-center gap-2 border-t border-slate-100 px-3 py-2 text-left text-sm font-semibold text-blue-700 hover:bg-blue-50 disabled:opacity-60"
                  >
                    <span>{creating ? "Agregando…" : `+ Agregar "${cleanQuery}"`}</span>
                  </button>
                )}
              </div>
            )}
          </div>

          {selectedFeatures.some((item) => !quickPickIds.has(item.id)) && (
            <div>
              <p className="mb-1.5 text-xs font-medium text-slate-600">Otros seleccionados</p>
              <div className="flex flex-wrap gap-1.5">
                {selectedFeatures
                  .filter((item) => !quickPickIds.has(item.id))
                  .map((feature) => (
                    <span
                      key={feature.id}
                      className="inline-flex items-center gap-1.5 rounded-full bg-blue-50 px-2.5 py-1 text-xs font-medium text-blue-800 ring-1 ring-blue-200"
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

          {categoryGroups.length > 0 && (
            <div className="border-t border-slate-200 pt-2">
              <button
                type="button"
                aria-expanded={accordionOpen}
                onClick={() => setAccordionOpen((prev) => !prev)}
                className="flex w-full items-center justify-between py-1 text-xs font-semibold text-slate-700 hover:text-blue-700"
              >
                <span>Ver más por categoría</span>
                <span>{accordionOpen ? "▲" : "▼"}</span>
              </button>
              {accordionOpen && (
                <div className="mt-2 space-y-3">
                  {categoryGroups.map((group) => (
                    <div key={group.category}>
                      <p className="mb-1.5 text-xs font-semibold text-slate-500">{group.label}</p>
                      <div className="flex flex-wrap gap-1.5">
                        {group.items.map((feature) => {
                          const active = selectedSet.has(feature.id);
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
