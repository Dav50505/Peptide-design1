import "dotenv/config";
import { neon } from "@neondatabase/serverless";
import productsData from "../src/data/products.json" with { type: "json" };

const connectionString = process.env.DATABASE_URL;

if (!connectionString) {
  console.error("DATABASE_URL is not set.");
  process.exit(1);
}

const sql = neon(connectionString);

const columns = [
  "name",
  "slug",
  "category",
  "dosage",
  "price",
  "status",
  "description",
  "image_url",
  "vial_size",
  "bac_water_amount",
  "concentration",
  "typical_dose_range",
  "syringe_units_note",
  "storage_quick_note",
  "administration_route",
  "dosing_phases",
  "concentration_math",
  "reconstitution_steps",
  "supplies",
  "protocol_goal",
  "protocol_schedule",
  "protocol_dose_range",
  "protocol_start_dose",
  "protocol_target_dose",
  "storage_lyophilized",
  "storage_reconstituted",
  "important_notes",
  "mechanism",
  "benefits",
  "side_effects",
  "lifestyle_factors",
  "injection_technique",
  '"references"',
  "protocol",
  "quickstart_paragraph",
  "quickstart_bullets",
];

function mapProduct(product) {
  return [
    product.name,
    product.slug,
    product.category,
    product.dosage,
    product.price ?? null,
    product.status,
    product.description ?? null,
    product.image_url ?? null,
    product.vial_size ?? null,
    product.bac_water_amount ?? null,
    product.concentration ?? null,
    product.typical_dose_range ?? null,
    product.syringe_units_note ?? null,
    product.storage_quick_note ?? null,
    product.administration_route ?? null,
    product.dosing_phases ?? null,
    product.concentration_math ?? null,
    product.reconstitution_steps ?? null,
    product.supplies ?? null,
    product.protocol_goal ?? null,
    product.protocol_schedule ?? null,
    product.protocol_dose_range ?? null,
    product.protocol_start_dose ?? null,
    product.protocol_target_dose ?? null,
    product.storage_lyophilized ?? null,
    product.storage_reconstituted ?? null,
    product.important_notes ?? null,
    product.mechanism ?? null,
    product.benefits ?? null,
    product.side_effects ?? null,
    product.lifestyle_factors ?? null,
    product.injection_technique ?? null,
    product.references ?? null,
    product.protocol ?? null,
    product.quickstart_paragraph ?? null,
    product.quickstart_bullets ?? null,
  ];
}

async function main() {
  console.log(`Seeding ${productsData.length} products into Neon...`);

  await sql`BEGIN`;

  try {
    await sql`TRUNCATE TABLE products RESTART IDENTITY`;

    for (const product of productsData) {
      const values = mapProduct(product);

      await sql.query(
        `
          INSERT INTO products (${columns.join(", ")})
          VALUES (${values.map((_, index) => `$${index + 1}`).join(", ")})
        `,
        values,
      );
    }

    const [{ count }] = await sql`SELECT COUNT(*)::int AS count FROM products`;
    await sql`COMMIT`;
    console.log(`Seed complete. Inserted ${count} products.`);
  } catch (error) {
    await sql`ROLLBACK`;
    console.error("Seed failed:", error);
    process.exit(1);
  }
}

main();
