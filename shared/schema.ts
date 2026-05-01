import { sqliteTable, text, integer } from "drizzle-orm/sqlite-core";
import { createInsertSchema } from "drizzle-zod";
import { z } from "zod";

export const users = sqliteTable("users", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  username: text("username").notNull().unique(),
  password: text("password").notNull(),
});

export const products = sqliteTable("products", {
  id: integer("id").primaryKey({ autoIncrement: true }),
  name: text("name").notNull(),
  slug: text("slug").notNull().unique(),
  category: text("category").notNull(),
  dosage: text("dosage").notNull(),
  price: text("price"),
  status: text("status").notNull().default("active"),
  description: text("description"),
  imageUrl: text("image_url"),

  // Quickstart Highlights
  vialSize: text("vial_size"),                   // e.g. "10 mg"
  bacWaterAmount: text("bac_water_amount"),       // e.g. "2.0 mL"
  concentration: text("concentration"),           // e.g. "5 mg/mL"
  typicalDoseRange: text("typical_dose_range"),   // e.g. "2.5–5 mg once or twice daily"
  syringeUnitsNote: text("syringe_units_note"),   // e.g. "1 unit = 0.01 mL = 50 mcg"
  storageQuickNote: text("storage_quick_note"),   // e.g. "Lyophilized: freeze at −20°C..."
  
  // New Quickstart Highlights
  quickstartParagraph: text("quickstart_paragraph"),
  quickstartBullets: text("quickstart_bullets"),  // JSON array of strings

  // Dosing & Reconstitution
  administrationRoute: text("administration_route"),  // e.g. "Subcutaneous injection, once or twice daily"
  dosingPhases: text("dosing_phases"),             // JSON: legacy rows or {tables:[{title,columns,phases}]}
  concentrationMath: text("concentration_math"),   // e.g. "10 mg ÷ 2.0 mL = 5 mg/mL..."

  // Reconstitution Steps
  reconstitutionSteps: text("reconstitution_steps"),  // JSON array of step strings

  // Supplies Needed
  supplies: text("supplies"),                     // JSON array of supply strings

  // Protocol Overview
  protocolGoal: text("protocol_goal"),            // e.g. "NNMT Inhibitor — educational dosing reference..."
  protocolSchedule: text("protocol_schedule"),    // e.g. "once or twice daily subcutaneous injection(s)"
  protocolDoseRange: text("protocol_dose_range"), // e.g. "2.5–5 mg"
  protocolStartDose: text("protocol_start_dose"), // e.g. "2.5 mg to assess individual tolerance"
  protocolTargetDose: text("protocol_target_dose"), // e.g. "5 mg"

  // Storage Instructions
  storageLyophilized: text("storage_lyophilized"),       // e.g. "−20°C (−4°F) — Store in freezer..."
  storageReconstituted: text("storage_reconstituted"),   // e.g. "2–8°C (36–46°F) — Refrigerate..."

  // Important Notes
  importantNotes: text("important_notes"),        // JSON array of note strings

  // Mechanism / How This Works
  mechanism: text("mechanism"),

  // Benefits & Side Effects
  benefits: text("benefits"),                     // JSON string array
  sideEffects: text("side_effects"),              // JSON string array

  // Lifestyle Factors
  lifestyleFactors: text("lifestyle_factors"),

  // Injection Technique
  injectionTechnique: text("injection_technique"),

  // References
  references: text("references"),                 // JSON array: [{title, description, url}]
  protocol: text("protocol"),
});

export const insertUserSchema = createInsertSchema(users).pick({
  username: true,
  password: true,
});

export const productStatusSchema = z.enum(["active", "hidden"]);

export const insertProductSchema = createInsertSchema(products)
  .omit({
    id: true,
  })
  .extend({
    status: productStatusSchema.default("active"),
  })
  .strict();

export const updateProductSchema = insertProductSchema.partial().strict();

export type InsertUser = z.infer<typeof insertUserSchema>;
export type User = typeof users.$inferSelect;
export type InsertProduct = z.infer<typeof insertProductSchema>;
export type Product = typeof products.$inferSelect;
export type ProductStatus = z.infer<typeof productStatusSchema>;
