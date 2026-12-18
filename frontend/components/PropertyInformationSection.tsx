import type { Property } from "@/types/property";

type PropertyInformationProps = {
  property: Pick<
    Property,
    | "property_type"
    | "operation_type"
    | "status"
    | "area_m2"
    | "bedrooms"
    | "bathrooms"
    | "parking_spaces"
  >;
};

const TYPE_LABELS: Record<Property["property_type"], string> = {
  casa: "Casa",
  departamento: "Departamento",
  local: "Local comercial",
  terreno: "Terreno",
};

const STATUS_LABELS: Record<Property["status"], string> = {
  disponible: "Disponible",
  reservador: "Reservado",
  captacion: "En captación",
  vendido: "Vendido",
  arrendado: "Arrendado",
  no_disponible: "No disponible",
};

export default function PropertyInformationSection({ property }: PropertyInformationProps) {
  const isLand = property.property_type === "terreno";

  const operationRows: { label: string; value: string; tone?: "emerald" | "amber" }[] = [
    { label: "Tipo", value: TYPE_LABELS[property.property_type] },
    {
      label: "Modalidad",
      value: property.operation_type === "arriendo" ? "Alquiler mensual" : "Venta",
    },
    {
      label: "Estado",
      value: STATUS_LABELS[property.status],
      tone:
        property.status === "disponible"
          ? "emerald"
          : property.status === "reservador"
            ? "amber"
            : undefined,
    },
  ];

  const dimensionRows: { label: string; value: string }[] = [];
  if (Number.isFinite(property.area_m2) && property.area_m2 > 0) {
    dimensionRows.push({ label: "Área útil", value: `${property.area_m2} m²` });
  }
  if (!isLand && Number.isFinite(property.bedrooms) && property.bedrooms > 0) {
    dimensionRows.push({ label: "Habitaciones", value: String(property.bedrooms) });
  }
  if (!isLand && Number.isFinite(property.bathrooms) && property.bathrooms > 0) {
    dimensionRows.push({ label: "Baños", value: String(property.bathrooms) });
  }
  if (Number.isFinite(property.parking_spaces) && property.parking_spaces > 0) {
    dimensionRows.push({ label: "Parqueaderos", value: String(property.parking_spaces) });
  }

  return (
    <section
      aria-labelledby="property-information"
      className="rounded-2xl border border-slate-200 bg-white p-5 shadow-2xs sm:p-6"
    >
      <div className="mb-4 border-b border-slate-100 pb-3">
        <h2 id="property-information" className="text-base font-bold text-slate-900">
          Información del inmueble
        </h2>
      </div>

      <div
        className={`grid grid-cols-1 gap-6 ${
          dimensionRows.length > 0 ? "sm:grid-cols-2" : ""
        }`}
      >
        <div className="space-y-2.5">
          <h3 className="border-b border-slate-100 pb-1.5 text-xs font-bold uppercase tracking-wider text-slate-500">
            Operación y condiciones
          </h3>
          <dl className="space-y-2 text-sm">
            {operationRows.map((row) => (
              <div key={row.label} className="flex justify-between gap-4">
                <dt className="text-slate-500">{row.label}</dt>
                <dd
                  className={`font-medium ${
                    row.tone === "emerald"
                      ? "text-emerald-700"
                      : row.tone === "amber"
                        ? "text-amber-700"
                        : "text-slate-900"
                  }`}
                >
                  {row.value}
                </dd>
              </div>
            ))}
          </dl>
        </div>

        {dimensionRows.length > 0 && (
          <div className="space-y-2.5">
            <h3 className="border-b border-slate-100 pb-1.5 text-xs font-bold uppercase tracking-wider text-slate-500">
              Dimensiones y capacidad
            </h3>
            <dl className="space-y-2 text-sm">
              {dimensionRows.map((row) => (
                <div key={row.label} className="flex justify-between gap-4">
                  <dt className="text-slate-500">{row.label}</dt>
                  <dd className="font-medium text-slate-900">{row.value}</dd>
                </div>
              ))}
            </dl>
          </div>
        )}
      </div>
    </section>
  );
}
