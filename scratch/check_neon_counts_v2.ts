import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const DATABASE_URL = process.env.DATABASE_URL;
const sql = neon(DATABASE_URL);

async function main() {
  const products = await sql`SELECT count(*) FROM products`;
  console.log("Products count:", products[0].count);
  
  const users = await sql`SELECT count(*) FROM users`;
  console.log("Users count:", users[0].count);
}

main().catch(console.error);
