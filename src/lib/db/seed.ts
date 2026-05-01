import { storage } from "./storage";
import productsData from "../../data/products.json";
import { type InsertProduct } from "@shared/schema";

function toTextField(value: unknown): string | null {
  if (value == null) return null;
  return typeof value === "string" ? value : JSON.stringify(value);
}

async function seed() {
  console.log("Starting database seed...");

  try {
    // 1. Clear existing products (optional, but good for a fresh start)
    const existing = await storage.getProducts();
    if (existing.length > 0) {
      console.log(`Clearing ${existing.length} existing products...`);
      for (const p of existing) {
        await storage.deleteProduct(p.id);
      }
    }

    console.log(`Importing ${productsData.length} products from products.json...`);

    let count = 0;
    for (const p of productsData) {
      const product: InsertProduct = {
        name: p.name,
        slug: p.slug,
        category: p.category,
        dosage: p.dosage,
        price: p.price as string | null,
        status: p.status === "active" ? "active" : "hidden",
        description: p.description,
        imageUrl: p.image_url,
        vialSize: p.vial_size,
        bacWaterAmount: p.bac_water_amount,
        concentration: p.concentration,
        typicalDoseRange: p.typical_dose_range,
        syringeUnitsNote: p.syringe_units_note,
        storageQuickNote: p.storage_quick_note,
        administrationRoute: p.administration_route,
        dosingPhases: toTextField(p.dosing_phases),
        concentrationMath: p.concentration_math,
        reconstitutionSteps: toTextField(p.reconstitution_steps),
        supplies: toTextField(p.supplies),
        protocolGoal: p.protocol_goal,
        protocolSchedule: p.protocol_schedule,
        protocolDoseRange: p.protocol_dose_range,
        protocolStartDose: p.protocol_start_dose,
        protocolTargetDose: p.protocol_target_dose,
        storageLyophilized: p.storage_lyophilized,
        storageReconstituted: p.storage_reconstituted,
        importantNotes: toTextField(p.important_notes),
        mechanism: p.mechanism,
        benefits: toTextField(p.benefits),
        sideEffects: toTextField(p.side_effects),
        lifestyleFactors: p.lifestyle_factors,
        injectionTechnique: p.injection_technique,
        references: toTextField(p.references),
        protocol: (p as any).protocol,
      };

      await storage.createProduct(product);
      count++;
      if (count % 10 === 0) {
        process.stdout.write(".");
      }
    }

    console.log(`\nSuccessfully seeded ${count} products!`);
  } catch (error) {
    console.error("Error seeding database:", error);
    process.exit(1);
  }
}

seed();
