import { neon } from "@neondatabase/serverless";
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

async function migrate() {
  console.log("Checking for 'protocol' column in Neon 'products' table...");
  
  try {
    // Attempt to add the column. Postgres will error if it already exists.
    // We use a try-catch to handle the case where it might already be there.
    console.log("Running: ALTER TABLE products ADD COLUMN protocol TEXT;");
    await neonDb`ALTER TABLE products ADD COLUMN protocol TEXT`;
    console.log("Column 'protocol' added successfully.");
  } catch (error: any) {
    if (error.code === '42701') { // column_already_exists
      console.log("Column 'protocol' already exists. Skipping.");
    } else {
      console.error("Migration failed:", error);
      process.exit(1);
    }
  }
}

migrate().catch(console.error);
