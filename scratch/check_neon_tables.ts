import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function main() {
  const tables = await sql`SELECT table_name FROM information_schema.tables WHERE table_schema = 'public'`;
  console.log("Tables:", tables);
  
  for (const table of tables) {
    const count = await sql.query(`SELECT count(*) FROM ${table.table_name}`);
    console.log(`Table ${table.table_name} count:`, count.rows[0].count);
  }
}

main().catch(console.error);
