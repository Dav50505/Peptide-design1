import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function check() {
  const products = await sql`SELECT slug, administration_route FROM products WHERE slug LIKE 'mots-c%'`;
  console.log(JSON.stringify(products, null, 2));
}

check().catch(console.error);
