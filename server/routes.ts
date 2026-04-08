import type { Express } from "express";
import { createServer, type Server } from "http";
import { storage } from "./storage";
import { insertProductSchema } from "@shared/schema";
import { clerkMiddleware, requireAuth } from "@clerk/express";

export async function registerRoutes(
  httpServer: Server,
  app: Express
): Promise<Server> {

  // Initialize Clerk middleware globally
  app.use(clerkMiddleware());

  // ─────────────────────────────────────────────────────────────────────────
  // PUBLIC API ROUTES — no auth required
  // ─────────────────────────────────────────────────────────────────────────

  // Get all active products (public)
  app.get("/api/public/products", async (_req, res) => {
    const products = await storage.getActiveProducts();
    res.json(products);
  });

  // Get single product by slug (public)
  app.get("/api/public/products/:slug", async (req, res) => {
    const product = await storage.getProductBySlug(req.params.slug);
    if (!product || product.status !== "active") {
      return res.status(404).json({ error: "Product not found" });
    }
    res.json(product);
  });

  // Public stats
  app.get("/api/public/stats", async (_req, res) => {
    const products = await storage.getActiveProducts();
    const categories = [...new Set(products.map(p => p.category))].length;
    res.json({
      total: products.length,
      categories,
    });
  });

  // ─────────────────────────────────────────────────────────────────────────
  // ADMIN API ROUTES — require Clerk auth
  // ─────────────────────────────────────────────────────────────────────────

  // Protect all /api routes — require authentication
  app.use("/api", requireAuth());

  // Get all products
  app.get("/api/products", async (_req, res) => {
    const products = await storage.getProducts();
    res.json(products);
  });

  // Get single product
  app.get("/api/products/:id", async (req, res) => {
    const id = parseInt(req.params.id);
    if (isNaN(id)) return res.status(400).json({ error: "Invalid ID" });
    const product = await storage.getProduct(id);
    if (!product) return res.status(404).json({ error: "Product not found" });
    res.json(product);
  });

  // Create product
  app.post("/api/products", async (req, res) => {
    const parsed = insertProductSchema.safeParse(req.body);
    if (!parsed.success) {
      return res.status(400).json({ error: parsed.error.flatten() });
    }
    // Check slug uniqueness
    const existing = await storage.getProductBySlug(parsed.data.slug);
    if (existing) {
      return res.status(409).json({ error: "A product with this slug already exists" });
    }
    const product = await storage.createProduct(parsed.data);
    res.status(201).json(product);
  });

  // Update product
  app.patch("/api/products/:id", async (req, res) => {
    const id = parseInt(req.params.id);
    if (isNaN(id)) return res.status(400).json({ error: "Invalid ID" });
    const product = await storage.updateProduct(id, req.body);
    if (!product) return res.status(404).json({ error: "Product not found" });
    res.json(product);
  });

  // Delete product
  app.delete("/api/products/:id", async (req, res) => {
    const id = parseInt(req.params.id);
    if (isNaN(id)) return res.status(400).json({ error: "Invalid ID" });
    const deleted = await storage.deleteProduct(id);
    if (!deleted) return res.status(404).json({ error: "Product not found" });
    res.json({ success: true });
  });

  // Search products
  app.get("/api/products/search/:query", async (req, res) => {
    const results = await storage.searchProducts(req.params.query);
    res.json(results);
  });

  // Dashboard stats
  app.get("/api/stats", async (_req, res) => {
    const products = await storage.getProducts();
    const active = products.filter(p => p.status === "active").length;
    const draft = products.filter(p => p.status === "draft").length;
    const categories = [...new Set(products.map(p => p.category))].length;
    res.json({
      total: products.length,
      active,
      draft,
      categories,
    });
  });

  return httpServer;
}
