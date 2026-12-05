import Link from "next/link";
import HomeSearch from "@/components/HomeSearch";
import PropertyCard from "@/components/PropertyCard";
import { getProperties } from "@/lib/api";
import type { Property } from "@/types/property";

export const dynamic = "force-dynamic";

const HIGHLIGHTS = [
  {
    title: "Portafolio verificado",
    description:
      "Cada propiedad publicada cuenta con avalúo comercial aprobado y respaldo documental.",
  },
  {
    title: "Agenda directa y sin esperas",
    description:
      "Consulta horarios disponibles del asesor responsable y reserva tu visita en línea.",
  },
  {
    title: "Acompañamiento transparente",
    description:
      "Precios referenciales claros y seguimiento comercial de principio a fin con tu asesor.",
  },
];

export default async function HomePage() {
  let recent: Property[] = [];
  try {
    const data = await getProperties({ sort: "recent" });
    recent = data.results.slice(0, 3);
  } catch {
    // Si el backend no responde en SSR, mostramos los bloques informativos de respaldo.
  }

  return (
    <div className="flex min-h-screen flex-col bg-slate-50">
      <main className="flex-grow bg-gradient-to-b from-blue-50/70 via-slate-50 to-slate-50 px-4 py-10 sm:px-6 sm:py-14 lg:px-8">
        <section className="mx-auto max-w-5xl text-center">
          <p className="mb-3 text-xs font-semibold uppercase tracking-widest text-blue-700">
            Inicio · Plataforma Inmobiliaria
          </p>
          <h1 className="mx-auto max-w-3xl text-3xl font-bold tracking-tight text-slate-900 sm:text-4xl">
            Encuentra tu próximo inmueble con{" "}
            <span className="text-blue-700">Urbanex</span>
          </h1>
          <p className="mx-auto mt-4 max-w-2xl text-base leading-relaxed text-slate-600 sm:text-lg">
            Explora propiedades en venta o arriendo, agenda visitas en horarios reales y
            contacta directo con el asesor responsable.
          </p>

          <HomeSearch />
        </section>

        <section
          aria-labelledby="home-highlights-heading"
          className="mx-auto mt-14 max-w-6xl border-t border-slate-200/80 pt-10"
        >
          {recent.length > 0 ? (
            <>
              <div className="flex flex-wrap items-baseline justify-between gap-3">
                <div>
                  <h2
                    id="home-highlights-heading"
                    className="text-xl font-bold text-slate-900"
                  >
                    Propiedades recientes
                  </h2>
                  <p className="mt-1 text-sm text-slate-600">
                    Últimas publicaciones disponibles en el catálogo.
                  </p>
                </div>
                <Link
                  href="/properties"
                  className="text-sm font-semibold text-blue-700 hover:underline"
                >
                  Ver todo el catálogo &rarr;
                </Link>
              </div>
              <div className="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
                {recent.map((property) => (
                  <PropertyCard key={property.id} property={property} />
                ))}
              </div>
            </>
          ) : (
            <>
              <div className="flex flex-wrap items-baseline justify-between gap-3">
                <h2
                  id="home-highlights-heading"
                  className="text-xl font-bold text-slate-900"
                >
                  Cómo trabajamos en Urbanex
                </h2>
                <Link
                  href="/properties"
                  className="text-sm font-semibold text-blue-700 hover:underline"
                >
                  Explorar catálogo &rarr;
                </Link>
              </div>
              <div className="mt-6 grid gap-6 sm:grid-cols-3">
                {HIGHLIGHTS.map((item) => (
                  <article
                    key={item.title}
                    className="rounded-2xl border border-slate-200 bg-white p-6 shadow-sm"
                  >
                    <h3 className="text-base font-bold text-slate-900">
                      {item.title}
                    </h3>
                    <p className="mt-2 text-sm leading-relaxed text-slate-600">
                      {item.description}
                    </p>
                  </article>
                ))}
              </div>
            </>
          )}
        </section>
      </main>

      <footer className="bg-slate-900 py-8 text-center text-sm text-slate-400">
        <p>&copy; {new Date().getFullYear()} Urbanex Real Estate. Todos los derechos reservados.</p>
      </footer>
    </div>
  );
}
