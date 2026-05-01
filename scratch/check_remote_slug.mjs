import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function check() {
  const products = await sql`SELECT id, name, slug, concentration_math, administration_route, dosing_phases FROM products WHERE slug = 'mots-c-5mg'`;
  console.log(JSON.stringify(products, null, 2));
}

check().catch(console.error);
