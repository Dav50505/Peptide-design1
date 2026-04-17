import { storage } from "./src/lib/db/storage";
async function run() {
  try {
    const product = await storage.getProduct(1);
    console.log("Got product", product ? product.id : "null");
    if(product) {
        const res = await storage.updateProduct(1, { name: product.name + " edit" });
        console.log("Update success?", res?.id);
    }
  } catch(e) {
    console.error("ERROR", e);
  }
}
run();
