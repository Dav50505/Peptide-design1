import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";
import { insertProductSchema } from "@shared/schema";

export async function GET() {
  const products = await storage.getProducts();
  return NextResponse.json(products);
}

export async function POST(req: Request) {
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
}
