import test from "node:test";
import assert from "node:assert/strict";

import {
  filterCompatibleFeatureIds,
  getQuickPickFeatures,
  groupRemainingFeaturesByCategory,
  normalizeFeatureKey,
  splitSearchMatches,
  validateCustomFeatureName,
} from "./propertyFeatures.ts";

const SAMPLE_CATALOG = [
  {
    id: 1,
    name: "Ascensor",
    slug: "ascensor",
    category: "amenities",
    category_label: "Comodidades y extras",
    applicable_types: ["departamento", "local"],
    is_base: true,
    is_quick_pick: true,
    sort_order: 10,
  },
  {
    id: 2,
    name: "Patio",
    slug: "patio",
    category: "outdoor",
    category_label: "Exteriores",
    applicable_types: ["casa"],
    is_base: true,
    is_quick_pick: true,
    sort_order: 20,
  },
  {
    id: 3,
    name: "Gimnasio",
    slug: "gimnasio",
    category: "amenities",
    category_label: "Comodidades y extras",
    applicable_types: ["departamento", "casa"],
    is_base: true,
    is_quick_pick: false,
    sort_order: 200,
  },
  {
    id: 4,
    name: "Sauna privado",
    slug: "sauna-privado",
    category: "custom",
    category_label: "Personalizadas",
    applicable_types: [],
    is_base: false,
    is_quick_pick: false,
    sort_order: 500,
  },
];

test("normalizeFeatureKey unifies case, accents and extra spaces", () => {
  assert.equal(normalizeFeatureKey("  Área   BBQ "), "area-bbq");
  assert.equal(normalizeFeatureKey("Guardianía 24/7"), "guardiania-24-7");
  assert.equal(normalizeFeatureKey("---"), "");
});

test("validateCustomFeatureName rejects short, blank or numeric-only strings", () => {
  assert.equal(validateCustomFeatureName("ab").valid, false);
  assert.equal(validateCustomFeatureName("   ").valid, false);
  assert.equal(validateCustomFeatureName("1234").valid, false);
  assert.equal(validateCustomFeatureName("12-34!").valid, false);
  const ok = validateCustomFeatureName("  Sauna   privado ");
  assert.equal(ok.valid, true);
  assert.equal(ok.cleanName, "Sauna privado");
  assert.equal(ok.slug, "sauna-privado");
});

test("getQuickPickFeatures filters by property_type", () => {
  const depQuick = getQuickPickFeatures(SAMPLE_CATALOG, "departamento");
  assert.deepEqual(depQuick.map((item) => item.slug), ["ascensor"]);

  const houseQuick = getQuickPickFeatures(SAMPLE_CATALOG, "casa");
  assert.deepEqual(houseQuick.map((item) => item.slug), ["patio"]);
});

test("splitSearchMatches separates available and already selected items", () => {
  const res = splitSearchMatches(SAMPLE_CATALOG, "", new Set([1]));
  assert.equal(res.available.some((item) => item.id === 1), false);
  assert.deepEqual(res.selected.map((item) => item.id), [1]);
});

test("groupRemainingFeaturesByCategory excludes quick picks and groups by category", () => {
  const grouped = groupRemainingFeaturesByCategory(SAMPLE_CATALOG, new Set([1, 2]));
  assert.equal(grouped.length, 2);
  assert.equal(grouped[0].category, "amenities");
  assert.deepEqual(grouped[0].items.map((i) => i.slug), ["gimnasio"]);
  assert.equal(grouped[1].category, "custom");
});

test("filterCompatibleFeatureIds removes incompatible features when type changes", () => {
  const depOnlyCatalog = SAMPLE_CATALOG.filter(
    (item) => item.applicable_types.length === 0 || item.applicable_types.includes("departamento"),
  );
  const result = filterCompatibleFeatureIds([1, 2, 4], depOnlyCatalog);
  assert.deepEqual(result.kept, [1, 4]);
  assert.equal(result.removedCount, 1);
});
