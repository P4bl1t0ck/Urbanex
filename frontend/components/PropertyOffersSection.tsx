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
    <section aria-labelledby="property-offers" className="mt-4 rounded-xl border border-slate-200 bg-white p-4">
      <h2 id="property-offers" className="text-sm font-bold text-slate-900">
        Qué ofrece el inmueble
      </h2>
      <ul className="mt-3 flex flex-wrap gap-2">
        {visibleFeatures.map((feature) => (
          <li
            key={feature.id}
            className="inline-flex items-center rounded-full border border-slate-200 bg-slate-50 px-3 py-1 text-xs font-medium text-slate-700"
          >
            <span className="mr-1.5 h-1.5 w-1.5 rounded-full bg-blue-600" aria-hidden="true" />
            {feature.name}
          </li>
        ))}
      </ul>
      {hasOverflow && (
        <button
          type="button"
          aria-expanded={expanded}
          onClick={() => setExpanded((prev) => !prev)}
          className="mt-3 text-xs font-semibold text-blue-700 hover:text-blue-900 hover:underline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-700"
        >
          {expanded ? "Ver menos" : `Ver los ${features.length} atributos`}
        </button>
      )}
    </section>
  );
}
