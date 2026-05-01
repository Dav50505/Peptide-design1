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

async function updateRemote() {
  const slug = 'ovagen-20mg';
  console.log(`Fetching ${slug} from local database...`);
  
  const product = localDb.prepare("SELECT * FROM products WHERE slug = ?").get(slug) as Record<string, any>;
  
  if (!product) {
    console.error(`Product with slug ${slug} not found in local database.`);
    return;
  }
  
  console.log(`Updating ${slug} in Neon Postgres...`);
  
  // Remove id from product for the insert/update if it's auto-incrementing on remote
  // Actually, the remote might have a different ID.
  // But sync_to_neon.ts seems to preserve IDs.
  // Let's check the columns.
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
    await neonDb.query(query, values);
    console.log(`Successfully updated ${slug} in Neon Postgres.`);
  } catch (error) {
    console.error(`Failed to update ${slug} in Neon Postgres:`, error);
  }
}

updateRemote().catch(console.error);
