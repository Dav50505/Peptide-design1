import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";

export async function GET() {
  const products = await storage.getActiveProducts();
  const categories = [...new Set(products.map((p) => p.category))].length;
  return NextResponse.json({ total: products.length, categories });
}
