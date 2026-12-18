"use client";

import { useState } from "react";

// Native GET form: shareable catalog URLs, progressive enhancement for conditional reset.
export default function HomeSearch() {
  const [operationType, setOperationType] = useState("");
  const [propertyType, setPropertyType] = useState("");
  const [location, setLocation] = useState("");

  const hasFilters = Boolean(operationType || propertyType || location.trim());

  function handleReset() {
    setOperationType("");
    setPropertyType("");
    setLocation("");
  }

  return (
    <form
      action="/properties"
      method="get"
      onReset={handleReset}
      className="mx-auto mt-8 w-full max-w-5xl rounded-2xl border border-slate-200/90 bg-white p-4 text-left shadow-lg shadow-slate-200/60 sm:p-5"
    >
      <div className="grid gap-3 md:grid-cols-[auto_minmax(0,1fr)_minmax(0,1.5fr)_auto] md:items-end">
        <div>
          <span className="mb-1.5 block text-xs font-semibold uppercase tracking-wide text-slate-600">
            Operación
          </span>
          <div
            role="group"
            aria-label="Operación"
            className="inline-flex w-full overflow-hidden rounded-xl border border-slate-300 bg-slate-50 divide-x divide-slate-300 md:w-auto"
          >
            {[
              ["venta", "Comprar"],
              ["arriendo", "Alquilar"],
            ].map(([value, label]) => (
              <label key={value} className="flex-1 cursor-pointer md:flex-none">
                <input
                  type="radio"
                  name="operation_type"
                  value={value}
                  checked={operationType === value}
                  onChange={() => setOperationType(value)}
                  onClick={() => {
                    if (operationType === value) setOperationType("");
                  }}
                  className="peer sr-only"
                />
                <span className="flex min-h-12 items-center justify-center px-5 py-2 text-sm font-semibold text-slate-700 transition hover:bg-slate-100 peer-checked:bg-blue-700 peer-checked:text-white peer-checked:hover:bg-blue-800 peer-focus-visible:outline-2 peer-focus-visible:outline-offset-[-2px] peer-focus-visible:outline-blue-700">
                  {label}
                </span>
              </label>
            ))}
          </div>
        </div>

        <label className="block text-xs font-semibold uppercase tracking-wide text-slate-600">
          Tipo de inmueble
          <select
            name="property_type"
            value={propertyType}
            onChange={(event) => setPropertyType(event.target.value)}
            className="mt-1.5 min-h-12 w-full min-w-0 rounded-xl border border-slate-300 bg-white px-3 py-2 text-sm font-medium text-slate-900 focus:outline-2 focus:outline-blue-700"
          >
            <option value="">Todos los tipos</option>
            <option value="casa">Casa</option>
            <option value="departamento">Departamento</option>
            <option value="terreno">Terreno</option>
            <option value="local">Local comercial</option>
          </select>
        </label>

        <label className="block text-xs font-semibold uppercase tracking-wide text-slate-600">
          ¿Qué o dónde buscas?
          <input
            type="search"
            name="location"
            value={location}
            onChange={(event) => setLocation(event.target.value)}
            maxLength={500}
            placeholder="Ciudad, sector, título o código"
            className="mt-1.5 min-h-12 w-full min-w-0 rounded-xl border border-slate-300 px-3 py-2 text-sm text-slate-900 placeholder:text-slate-400 focus:outline-2 focus:outline-blue-700"
          />
        </label>

        <button
          type="submit"
          className="min-h-12 rounded-xl bg-blue-700 px-6 py-3 text-sm font-semibold text-white shadow-sm transition hover:bg-blue-800 focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-700"
        >
          Buscar
        </button>
      </div>

      {hasFilters && (
        <div className="mt-3 flex justify-end border-t border-slate-100 pt-2">
          <button
            type="reset"
            className="rounded-lg px-2 py-1 text-xs font-semibold text-slate-500 underline transition hover:text-slate-900 focus-visible:outline-2 focus-visible:outline-blue-700"
          >
            Limpiar búsqueda
          </button>
        </div>
      )}
    </form>
  );
}
