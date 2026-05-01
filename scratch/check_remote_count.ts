import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const neonDb = neon(DATABASE_URL!);

async function checkCount() {
  const countRes = await neonDb`SELECT count(*) FROM products` as any[];
  console.log(`Remote count: ${countRes[0].count}`);
  
  // Also check if Ovagen exists
  const ovagen = await neonDb`SELECT id, name, slug FROM products WHERE slug = 'ovagen-20mg'`;
  console.log('Ovagen check:', ovagen);
}

checkCount().catch(console.error);
