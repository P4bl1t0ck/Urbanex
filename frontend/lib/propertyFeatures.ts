import type { PropertyFeature, PropertyType } from "../types/property.ts";

export function normalizeFeatureKey(value: string): string {
  const collapsed = value.trim().replace(/\s+/g, " ");
  const ascii = collapsed
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .toLowerCase();
  return ascii.replace(/[^a-z0-9]+/g, "-").replace(/^-+|-+$/g, "");
}

export function isFeatureApplicableTo(
  feature: Pick<PropertyFeature, "applicable_types">,
  propertyType: PropertyType,
): boolean {
  return feature.applicable_types.length === 0 || feature.applicable_types.includes(propertyType);
}

export function getQuickPickFeatures(
  catalog: PropertyFeature[],
  propertyType: PropertyType,
  limit = 8,
): PropertyFeature[] {
  return catalog
    .filter((item) => item.is_quick_pick && isFeatureApplicableTo(item, propertyType))
    .slice(0, limit);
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
