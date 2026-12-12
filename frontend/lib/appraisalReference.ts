// El avalúo aprobado es una referencia comercial y no bloquea la publicación (DS-56,
// respuesta de la empresa del 2026-12-10). Sin red ni React, para probarlo con `npm test`.
import type { Appraisal } from "../types/appraisal";
import type { PropertyStatus } from "../types/property";

export const NO_APPROVED_APPRAISAL_TAG = "Sin avalúo aprobado";

// Línea del aviso verde después de publicar, cuando el servidor devuelve la alerta
// "no_approved_appraisal" en el 200 (el texto del servidor está en futuro: "se publicará").
export const PUBLISHED_WITHOUT_APPRAISAL_LINE =
  "Se publicó sin avalúo aprobado. El avalúo es una referencia comercial y no fija el precio publicado.";

// Ids de las propiedades que tienen al menos un avalúo aprobado.
export function propertiesWithApprovedAppraisal(
  appraisals: Pick<Appraisal, "property" | "status">[],
): Set<number> {
  return new Set(appraisals.filter((a) => a.status === "APROBADO").map((a) => a.property));
}

// La etiqueta se muestra antes de publicar y mientras la propiedad está en el catálogo;
// en vendido, arrendado o no disponible ya no ayuda al asesor.
const TAGGED_STATUSES: PropertyStatus[] = ["captacion", "disponible", "reservador"];

// approvedIds = null: todavía no se sabe (cargando o error); no se muestra nada.
export function showsNoAppraisalTag(
  propertyId: number,
  status: string,
  approvedIds: Set<number> | null,
): boolean {
  if (approvedIds === null) return false;
  return (TAGGED_STATUSES as string[]).includes(status) && !approvedIds.has(propertyId);
}
