import type { PropertyFeature, PropertyType } from "../types/property.ts";

export function normalizeFeatureKey(value: string): string {
  const collapsed = value.trim().replace(/\s+/g, " ");
  const ascii = collapsed
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
  return ascii.replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

export function validateCustomFeatureName(raw: string): {
  valid: boolean;
  cleanName: string;
  slug: string;
  error: string;
} {
  const cleanName = raw.trim().replace(/\s+/g, " ");
  const slug = normalizeFeatureKey(cleanName);
  if (cleanName.length < 3 || !slug) {
    return {
      valid: false,
      cleanName,
      slug,
      error: "Escribe al menos 3 caracteres válidos.",
    };
  }
  if (!/[a-zA-Z\u00C0-\u024F]/.test(cleanName)) {
    return {
      valid: false,
      cleanName,
      slug,
      error: "Debe incluir letras, no solo números o símbolos.",
    };
  }
  return { valid: true, cleanName, slug, error: "" };
}

export function isFeatureApplicableTo(
  feature: Pick<PropertyFeature, "applicable_types">,
  propertyType: PropertyType,
): boolean {
  return feature.applicable_types.length === 0 || feature.applicable_types.includes(propertyType);
}

const QUICK_PICK_SLUGS_BY_TYPE: Record<PropertyType, string[]> = {
  casa: [
    "patio",
    "jardin-privado",
    "terraza",
    "bodega",
    "area-bbq",
    "cuarto-de-servicio",
    "guardiania-24-7",
    "pet-friendly",
  ],
  departamento: [
    "ascensor",
    "balcon",
    "bodega",
    "guardiania-24-7",
    "parqueadero-visitas",
    "terraza",
    "area-de-lavanderia",
    "pet-friendly",
  ],
  local: [
    "acceso-controlado",
    "parqueadero-visitas",
    "parqueadero-para-personas-con-discapacidad",
    "cisterna",
    "generador-electrico",
    "fibra-optica",
    "medidor-independiente",
  ],
  terreno: [
    "acceso-controlado",
    "parqueadero-visitas",
    "parqueadero-para-personas-con-discapacidad",
    "cisterna",
    "generador-electrico",
    "fibra-optica",
    "medidor-independiente",
  ],
};

export function getQuickPickFeatures(
  catalog: PropertyFeature[],
  propertyType: PropertyType,
  limit = 8,
): PropertyFeature[] {
  const applicable = catalog.filter((item) => isFeatureApplicableTo(item, propertyType));
  const bySlug = new Map(applicable.map((item) => [item.slug, item]));
  const preferredSlugs = QUICK_PICK_SLUGS_BY_TYPE[propertyType] ?? [];

  const result: PropertyFeature[] = [];
  const used = new Set<number>();

  for (const slug of preferredSlugs) {
    const match = bySlug.get(slug);
    if (match && !used.has(match.id)) {
      result.push(match);
      used.add(match.id);
    }
  }

  for (const item of applicable) {
    if (result.length >= limit) break;
    if (item.is_quick_pick && !used.has(item.id)) {
      result.push(item);
      used.add(item.id);
    }
  }

  return result.slice(0, limit);
}

export type FeatureCategoryGroup = {
  category: string;
  label: string;
  items: PropertyFeature[];
};

export function groupRemainingFeaturesByCategory(
  catalog: PropertyFeature[],
  quickIds: Set<number>,
): FeatureCategoryGroup[] {
  const groups = new Map<string, FeatureCategoryGroup>();
  for (const item of catalog) {
    if (quickIds.has(item.id)) continue;
    const existing = groups.get(item.category);
    if (existing) {
      existing.items.push(item);
    } else {
      groups.set(item.category, {
        category: item.category,
        label: item.category_label || item.category,
        items: [item],
      });
    }
  }
  return Array.from(groups.values());
}

export function splitSearchMatches(
  catalog: PropertyFeature[],
  query: string,
  selectedIds: Set<number>,
  limit = 8,
): { available: PropertyFeature[]; selected: PropertyFeature[] } {
  const clean = query.trim().replace(/\s+/g, " ");
  const lower = clean.toLowerCase();
  const normalized = normalizeFeatureKey(clean);

  const matching = clean
    ? catalog.filter(
        (item) =>
          item.name.toLowerCase().includes(lower) ||
          (normalized !== "" && item.slug.includes(normalized)),
      )
    : catalog;

  const available: PropertyFeature[] = [];
  const selected: PropertyFeature[] = [];

  for (const item of matching) {
    if (selectedIds.has(item.id)) {
      selected.push(item);
    } else {
      available.push(item);
    }
  }

  return {
    available: available.slice(0, limit),
    selected: selected.slice(0, 4),
  };
}

export function filterCompatibleFeatureIds(
  selectedIds: number[],
  catalogForType: PropertyFeature[],
): { kept: number[]; removedCount: number } {
  const allowed = new Set(catalogForType.map((item) => item.id));
  const kept = selectedIds.filter((id) => allowed.has(id));
  return {
    kept,
    removedCount: selectedIds.length - kept.length,
  };
}
