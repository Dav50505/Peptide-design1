import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";
import { insertProductSchema } from "@shared/schema";

export async function GET() {
  try {
    const products = await storage.getProducts();
    return NextResponse.json(products);
  } catch (err: any) {
    console.error("Error loading products:", err);
    return NextResponse.json({ error: err.message }, { status: 500 });
  }
}

export async function POST(req: Request) {
  try {
    const body = await req.json();
    const parsed = insertProductSchema.safeParse(body);
    if (!parsed.success) {
      return NextResponse.json({ error: parsed.error.flatten() }, { status: 400 });
    }
    const existing = await storage.getProductBySlug(parsed.data.slug);
    if (existing) {
      return NextResponse.json(
        { error: "A product with this slug already exists" },
        { status: 409 }
      );
    }
    const product = await storage.createProduct(parsed.data);
    return NextResponse.json(product, { status: 201 });
  } catch (err: any) {
    console.error("Error creating product:", err);
    return NextResponse.json({ error: err.message }, { status: 500 });
  }
}
