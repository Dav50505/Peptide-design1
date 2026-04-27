import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const sql = neon(process.env.DATABASE_URL!);

async function testDelete() {
  console.log("Deleting...");
  await sql`DELETE FROM products`;
  console.log("Checking...");
  const products = await sql`SELECT id, slug, name FROM products`;
  console.log(JSON.stringify(products, null, 2));
}

testDelete().catch(console.error);
