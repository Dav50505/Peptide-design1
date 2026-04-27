import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";

dotenv.config();
dotenv.config({ path: ".env.local" });

const sql = neon(process.env.DATABASE_URL);

async function run() {
    const countRes = await sql`SELECT count(*) FROM products`;
    console.log("Current count in Neon:", countRes[0].count);
    
    console.log("Clearing products table...");
    await sql`DELETE FROM products`;
    
    const countResAfter = await sql`SELECT count(*) FROM products`;
    console.log("Count after DELETE:", countResAfter[0].count);
}

run().catch(console.error);
