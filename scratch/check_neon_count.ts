import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
if (!DATABASE_URL) {
  console.error("DATABASE_URL is not set");
  process.exit(1);
}

const sql = neon(DATABASE_URL);

async function main() {
  const result = await sql`SELECT count(*) FROM products`;
  console.log("Remote count:", result[0].count);
  
  const sample = await sql`SELECT id, name FROM products LIMIT 5`;
  console.log("Sample:", sample);
}

main().catch(console.error);
