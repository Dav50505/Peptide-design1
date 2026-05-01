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

async function updateRemote() {
  const slug = 'pt-141-10mg';
  console.log(`Fetching ${slug} from local database...`);
  
  const product = localDb.prepare("SELECT * FROM products WHERE slug = ?").get(slug) as Record<string, any>;
  
  if (!product) {
    console.error(`Product with slug ${slug} not found in local database.`);
    return;
  }
  
  console.log(`Upserting ${slug} in Neon Postgres...`);
  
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
    console.log(`Successfully upserted ${slug} in Neon Postgres.`);
  } catch (error) {
    console.error(`Failed to upsert ${slug} in Neon Postgres:`, error);
  } finally {
    await pool.end();
  }
}

updateRemote().catch(console.error);
