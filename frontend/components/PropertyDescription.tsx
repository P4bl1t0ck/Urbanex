"use client";

import { useEffect, useRef, useState } from "react";

type PropertyDescriptionProps = {
  description?: string | null;
};

export default function PropertyDescription({ description }: PropertyDescriptionProps) {
  const cleanText = description?.trim() ?? "";
  const [expanded, setExpanded] = useState(false);
  const [canExpand, setCanExpand] = useState(false);
  const paragraphRef = useRef<HTMLParagraphElement>(null);

  useEffect(() => {
    const el = paragraphRef.current;
    if (!el || !cleanText || expanded) return;

    const checkOverflow = () => {
      setCanExpand(el.scrollHeight > el.clientHeight + 2);
    };

    checkOverflow();
    window.addEventListener("resize", checkOverflow);
    return () => window.removeEventListener("resize", checkOverflow);
  }, [cleanText, expanded]);

  return (
    <section
      aria-labelledby="property-description"
      className="rounded-2xl border border-slate-200 bg-white p-5 shadow-2xs sm:p-6"
    >
      <div className="mb-4 border-b border-slate-100 pb-3">
        <h2 id="property-description" className="text-base font-bold text-slate-900">
          Descripción
        </h2>
      </div>
      <p
        ref={paragraphRef}
        className={`max-w-3xl whitespace-pre-line text-sm leading-relaxed text-slate-600 sm:text-base ${
          cleanText && !expanded ? "line-clamp-3" : ""
        }`}
      >
        {cleanText || "Descripción no disponible."}
      </p>
      {cleanText && canExpand && (
        <button
          type="button"
          aria-expanded={expanded}
          onClick={() => setExpanded((prev) => !prev)}
          className="mt-2 text-xs font-semibold text-blue-700 hover:underline focus-visible:outline-2 focus-visible:outline-offset-2 focus-visible:outline-blue-700"
        >
          {expanded ? "Mostrar menos" : "Leer más"}
        </button>
      )}
    </section>
  );
}
