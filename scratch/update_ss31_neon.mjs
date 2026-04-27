import { neon } from "@neondatabase/serverless";
import * as dotenv from "dotenv";
import fs from "fs";
const json = JSON.parse(fs.readFileSync("./src/data/products.json", "utf8"));

dotenv.config();
dotenv.config({ path: ".env.local" });

const sql = neon(process.env.DATABASE_URL);

async function run() {
    const slug = "ss-31-30mg";
    const p = json.find(x => x.slug === slug);
    
    if (!p) {
        console.error("Product not found in JSON");
        return;
    }
    
    console.log("Updating SS-31 30mg in Neon...");
    
    const query = `
        UPDATE products SET
            description = $1, bac_water_amount = $2, concentration = $3,
            typical_dose_range = $4, syringe_units_note = $5, storage_quick_note = $6,
            administration_route = $7, dosing_phases = $8, concentration_math = $9,
            reconstitution_steps = $10, supplies = $11, protocol_goal = $12,
            protocol_schedule = $13, protocol_dose_range = $14, protocol_start_dose = $15,
            protocol_target_dose = $16, storage_lyophilized = $17, storage_reconstituted = $18,
            important_notes = $19, mechanism = $20, benefits = $21, side_effects = $22,
            lifestyle_factors = $23, injection_technique = $24, "references" = $25,
            protocol = $26, status = $27
        WHERE slug = $28
    `;
    
    const values = [
        p.description, p.bac_water_amount, p.concentration,
        p.typical_dose_range, p.syringe_units_note, p.storage_quick_note,
        p.administration_route, p.dosing_phases, p.concentration_math,
        p.reconstitution_steps, p.supplies, p.protocol_goal,
        p.protocol_schedule, p.protocol_dose_range, p.protocol_start_dose,
        p.protocol_target_dose, p.storage_lyophilized, p.storage_reconstituted,
        p.important_notes, p.mechanism, p.benefits, p.side_effects,
        p.lifestyle_factors, p.injection_technique, p.references,
        p.protocol, p.status, slug
    ];
    
    await sql.query(query, values);
    console.log("Successfully updated SS-31 30mg in Neon.");
}

run().catch(console.error);
