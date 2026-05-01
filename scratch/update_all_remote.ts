import { Pool } from "@neondatabase/serverless";
import Database from "better-sqlite3";
import * as dotenv from "dotenv";

// Load environment variables
dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
if (!DATABASE_URL) {
  console.error("DATABASE_URL is not set in environment variables");
  process.exit(1);
}

const pool = new Pool({ connectionString: DATABASE_URL });
const localDb = new Database("data.db");

async function updateAllRemote() {
  console.log(`Fetching all products from local database...`);
  
  const products = localDb.prepare("SELECT * FROM products").all() as Record<string, any>[];
  
  if (!products || products.length === 0) {
    console.error(`No products found in local database.`);
    return;
  }
  
  console.log(`Upserting ${products.length} products in Neon Postgres...`);
  let successCount = 0;
  
  for (const product of products) {
    const slug = product.slug;
    const columns = Object.keys(product);
    const assignments = columns.map((c, i) => `"${c}" = $${i + 1}`).join(", ");
    const values = columns.map(c => product[c]);
    
    const placeholders = columns.map((_, i) => `$${i + 1}`).join(", ");
    const quotedCols = columns.map(c => `"${c}"`).join(", ");
    
    const query = `
      INSERT INTO products (${quotedCols}) 
      VALUES (${placeholders})
      ON CONFLICT (slug) 
      DO UPDATE SET ${assignments}
    `;
    
    try {
      await pool.query(query, values);
      successCount++;
      if (successCount % 10 === 0) {
          console.log(`Synced ${successCount}/${products.length}...`);
      }
    } catch (error) {
      console.error(`Failed to upsert ${slug} in Neon Postgres:`, error);
    }
  }
  
  console.log(`Successfully upserted ${successCount} products in Neon Postgres.`);
  await pool.end();
}

updateAllRemote().catch(console.error);
