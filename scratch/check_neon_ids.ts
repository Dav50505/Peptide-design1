import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function main() {
  const result = await sql`SELECT count(*) FROM products`;
  console.log("Count:", result[0].count);
  
  const allRows = await sql`SELECT id FROM products`;
  console.log("All IDs:", allRows.map(r => r.id).sort((a, b) => a - b));
  console.log("Length of IDs array:", allRows.length);
}

main().catch(console.error);
