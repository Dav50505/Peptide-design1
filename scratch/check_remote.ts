import { neonDb } from "../scripts/sync_to_neon";

async function main() {
  const res = await neonDb`SELECT * FROM products`;
  console.log(JSON.stringify(res, null, 2));
}

main().catch(console.error);
