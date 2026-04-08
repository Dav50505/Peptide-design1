// Static product data bundled at build time for Vercel/static deployment
// When the API backend is available, pages still try the API first
// This module provides the fallback data so pages work without a backend

import productsData from "./products.json";
import { type Product } from "@shared/schema";

// Cast JSON data to Product type
export const staticProducts: Product[] = productsData as Product[];

// Lookup by slug for individual protocol pages
export function getStaticProductBySlug(slug: string): Product | undefined {
  return staticProducts.find(p => p.slug === slug);
}

// Stats derived from static data
export function getStaticStats() {
  const categories: Record<string, number> = {};
  for (const p of staticProducts) {
    categories[p.category] = (categories[p.category] || 0) + 1;
  }
  return {
    totalProducts: staticProducts.length,
    categories,
  };
}
