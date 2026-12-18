"use client";

import { useState } from "react";
import type { PropertyFeature } from "@/types/property";

type PropertyOffersSectionProps = {
  features: PropertyFeature[];
};

const INITIAL_LIMIT = 8;

export default function PropertyOffersSection({ features }: PropertyOffersSectionProps) {
  const [expanded, setExpanded] = useState(false);

  if (features.length === 0) return null;

  const hasOverflow = features.length > INITIAL_LIMIT;
  const visibleFeatures = hasOverflow && !expanded ? features.slice(0, INITIAL_LIMIT) : features;

  return (
    <section
      aria-labelledby="property-offers"
      className="rounded-2xl border border-slate-200 bg-white p-5 shadow-2xs sm:p-6"
    >
      <div className="mb-4 flex items-center justify-between gap-2 border-b border-slate-100 pb-3">
        <h2 id="property-offers" className="text-base font-bold text-slate-900">
          Qué ofrece el inmueble
        </h2>
        <span className="text-xs text-slate-500">
          {features.length} {features.length === 1 ? "atributo" : "atributos"}
        </span>
      </div>
      <ul
        className={`grid gap-2.5 ${
          visibleFeatures.length === 4
            ? "grid-cols-2"
            : visibleFeatures.length >= 3
              ? "grid-cols-2 sm:grid-cols-3"
              : "grid-cols-1 sm:grid-cols-2"
        }`}
      >
        {visibleFeatures.map((feature) => (
          <li
            key={feature.id}
            className="flex items-center gap-2 rounded-xl border border-slate-200 bg-slate-50 px-3 py-2 text-xs font-medium text-slate-700 sm:text-sm"
          >
            <span className="h-1.5 w-1.5 shrink-0 rounded-full bg-blue-600" aria-hidden="true" />
            <span className="min-w-0 leading-snug">{feature.name}</span>
          </li>
        ))}
      </ul>
      {hasOverflow && (
        <button
          type="button"
          aria-expanded={expanded}
          onClick={() => setExpanded((prev) => !prev)}
          className="mt-3 text-xs font-semibold text-blue-700 hover:underline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-700"
        >
          {expanded ? "Ver menos" : `Ver los ${features.length} atributos`}
        </button>
      )}
    </section>
  );
}
