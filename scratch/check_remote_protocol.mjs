import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function check() {
  const products = await sql`SELECT protocol FROM products WHERE slug = 'mots-c-5mg'`;
  console.log(products[0].protocol);
}

check().catch(console.error);
