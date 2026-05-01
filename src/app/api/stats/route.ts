import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";

export async function GET() {
  try {
    const products = await storage.getProducts();
    const visible = products.filter((p) => p.status === "active").length;
    const hidden = products.filter((p) => p.status !== "active").length;
    const categories = [...new Set(products.map((p) => p.category))].length;
    return NextResponse.json({
      total: products.length,
      visible,
      hidden,
      active: visible,
      draft: hidden,
      categories,
    });
  } catch (err: any) {
    console.error("Error loading dashboard stats:", err);
    return NextResponse.json({ error: err.message }, { status: 500 });
  }
}
