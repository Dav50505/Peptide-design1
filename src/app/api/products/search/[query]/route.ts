import { NextResponse } from "next/server";
import { storage } from "@/lib/db/storage";

export async function GET(
  _req: Request,
  { params }: { params: Promise<{ query: string }> }
) {
  const { query } = await params;
  const results = await storage.searchProducts(query);
  return NextResponse.json(results);
}
