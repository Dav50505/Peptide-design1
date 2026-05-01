// Static product data bundled at build time for Vercel/static deployment
// When the API backend is available, pages still try the API first
// This module provides the fallback data so pages work without a backend

import productsData from "./products.json";
import { type Product } from "@shared/schema";

// Helper to map snake_case JSON to camelCase Product type
function mapProduct(data: any): Product {
  return {
    id: data.id,
    name: data.name,
    slug: data.slug,
    category: data.category,
    dosage: data.dosage,
    price: data.price ?? null,
    status: data.status || "active",
    description: data.description ?? null,
    imageUrl: data.image_url ?? null,
    vialSize: data.vial_size ?? null,
    bacWaterAmount: data.bac_water_amount ?? null,
    typicalDoseRange: data.typical_dose_range ?? null,
    syringeUnitsNote: data.syringe_units_note ?? null,
    storageQuickNote: data.storage_quick_note ?? null,
    administrationRoute: data.administration_route ?? null,
    dosingPhases: data.dosing_phases ?? null,
    concentrationMath: data.concentration_math ?? null,
    reconstitutionSteps: data.reconstitution_steps ?? null,
    supplies: data.supplies ?? null,
    protocolGoal: data.protocol_goal ?? null,
    protocolSchedule: data.protocol_schedule ?? null,
    protocolDoseRange: data.protocol_dose_range ?? null,
    protocolStartDose: data.protocol_start_dose ?? null,
    protocolTargetDose: data.protocol_target_dose ?? null,
    storageLyophilized: data.storage_lyophilized ?? null,
    storageReconstituted: data.storage_reconstituted ?? null,
    importantNotes: data.important_notes ?? null,
    mechanism: data.mechanism ?? null,
    benefits: data.benefits ?? null,
    sideEffects: data.side_effects ?? null,
    lifestyleFactors: data.lifestyle_factors ?? null,
    injectionTechnique: data.injection_technique ?? null,
    references: data.references ?? null,
    protocol: data.protocol ?? null,
    quickstartParagraph: data.quickstart_paragraph ?? null,
    quickstartBullets: data.quickstart_bullets ?? null,
    concentration: data.concentration ?? null,
  };
}

// Map the JSON data
export const staticProducts: Product[] = (productsData as any[]).map(mapProduct);

// Lookup by slug for individual protocol pages
export function getStaticProductBySlug(slug: string): Product | undefined {
  return staticProducts.find(p => p.slug === slug);
}

// Stats derived from static data
export function getStaticStats() {
  const categories: Record<string, number> = {};
  for (const p of staticProducts) {
    categories[p.category] = (categories[p.category] || 0) + 1;
  }
  return {
    totalProducts: staticProducts.length,
    categories,
  };
}
