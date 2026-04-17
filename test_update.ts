import { storage } from "./src/lib/db/storage";
async function run() {
  try {
    const product = await storage.getProduct(1);
    if(product) {
        // try update with an empty object?
        // or a populated one?
        const res = await storage.updateProduct(1, { name: product.name });
        console.log("Update success?", res?.name);
    }
  } catch(e: any) {
    console.error("ERROR", e.message, e.stack);
  }
}
run();
