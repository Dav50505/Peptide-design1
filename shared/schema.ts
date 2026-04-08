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
  mechanism: text("mechanism"),
  benefits: text("benefits"),       // JSON string array
  sideEffects: text("side_effects"), // JSON string array
  dosingProtocol: text("dosing_protocol"),
  reconstitution: text("reconstitution"),
  storage: text("storage"),
  injectionTechnique: text("injection_technique"),
  lifestyleFactors: text("lifestyle_factors"),
  references: text("references"),   // JSON string array
  imageUrl: text("image_url"),
});

export const insertUserSchema = createInsertSchema(users).pick({
  username: true,
  password: true,
});

export const insertProductSchema = createInsertSchema(products).omit({
  id: true,
});

export type InsertUser = z.infer<typeof insertUserSchema>;
export type User = typeof users.$inferSelect;
export type InsertProduct = z.infer<typeof insertProductSchema>;
export type Product = typeof products.$inferSelect;
