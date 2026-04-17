import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";

export async function GET() {
  try {
    const products = await storage.getProducts();
    const active = products.filter((p) => p.status === "active").length;
    const draft = products.filter((p) => p.status === "draft").length;
    const categories = [...new Set(products.map((p) => p.category))].length;
    return NextResponse.json({ total: products.length, active, draft, categories });
  } catch (err: any) {
    console.error("Error loading dashboard stats:", err);
    return NextResponse.json({ error: err.message }, { status: 500 });
  }
}
