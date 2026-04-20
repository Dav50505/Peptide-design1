import { neon } from "@neondatabase/serverless";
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

const neonDb = neon(DATABASE_URL);
const localDb = new Database("data.db");

async function sync() {
  console.log("Reading from local database (data.db)...");
  
  // Read all rows from local products table
  const products = localDb.prepare("SELECT * FROM products").all() as Record<string, any>[];
  console.log(`Found ${products.length} products locally.`);
  
  if (products.length === 0) {
    console.log("No products to sync.");
    return;
  }
  
  console.log("Syncing to Neon Postgres database...");
  
  // Delete existing records
  console.log("Clearing remote products table...");
  await neonDb`DELETE FROM products`;
  console.log("Remote table cleared.");
  
  // Insert new records. We can do this in batch
  const BATCH_SIZE = 5;
  let inserted = 0;
  
  // Columns out of the sqlite Database
  const columns = Object.keys(products[0]);
  
  for (let i = 0; i < products.length; i += BATCH_SIZE) {
    const batch = products.slice(i, i + BATCH_SIZE);
    
    for (const product of batch) {
      // Create parameterized query safely using the specific columns and values
      // the @neondatabase/serverless tagged template literal supports dynamic interpolation 
      // but it's simpler to use raw query if we are looping or just explicitly map.
      
      const values = columns.map(c => product[c]);
      const placeholders = columns.map((_, i) => `$${i + 1}`).join(", ");
      const quotedCols = columns.map(c => `"${c}"`).join(", ");
      
      const query = `INSERT INTO products (${quotedCols}) VALUES (${placeholders})`;
      
      await neonDb.query(query, values);
      inserted++;
    }
    
    console.log(`Inserted ${inserted} / ${products.length} products...`);
  }
  
  console.log("Sync completed successfully!");
}

sync().catch(console.error);
