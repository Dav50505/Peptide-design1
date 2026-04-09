import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";

export async function GET() {
  const products = await storage.getActiveProducts();
  return NextResponse.json(products);
}
