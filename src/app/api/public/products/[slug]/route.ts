import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ slug: string }> }
) {
  const { slug } = await params;
  const product = await storage.getProductBySlug(slug);
  if (!product || product.status !== "active") {
    return NextResponse.json({ error: "Product not found" }, { status: 404 });
  }
  return NextResponse.json(product);
}
