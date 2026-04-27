import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function main() {
  const result = await sql`SELECT slug, count(*) FROM products GROUP BY slug HAVING count(*) > 1`;
  console.log("Duplicate slugs in Neon:", result);
  
  const all = await sql`SELECT count(*) FROM products`;
  console.log("Total products in Neon:", all[0].count);
}

main().catch(console.error);
