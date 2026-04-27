import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();

const DATABASE_URL = process.env.DATABASE_URL;
if (!DATABASE_URL) {
  console.error("DATABASE_URL is not set");
  process.exit(1);
}

const sql = neon(DATABASE_URL);

async function check() {
  const products = await sql`SELECT slug, dosing_phases FROM products WHERE slug = 'ghrp-6-10mg'`;
  console.log(JSON.stringify(products, null, 2));
}

check().catch(console.error);
