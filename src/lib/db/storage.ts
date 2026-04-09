import {
  type User, type InsertUser, users,
  type Product, type InsertProduct, products,
} from "@shared/schema";
import { drizzle } from "drizzle-orm/better-sqlite3";
import Database from "better-sqlite3";
import { eq, like, desc, asc } from "drizzle-orm";

import path from "path";

const dbPath = path.resolve(process.cwd(), "data.db");
console.log(`[Storage] Initializing database at: ${dbPath}`);

const sqlite = new Database(dbPath);
sqlite.pragma("journal_mode = WAL");

const tables = sqlite.prepare("SELECT name FROM sqlite_master WHERE type='table'").all();
console.log(`[Storage] Tables found in DB: ${JSON.stringify(tables.map((t: any) => t.name))}`);

export const db = drizzle(sqlite);

export interface IStorage {
  // Users
  getUser(id: number): Promise<User | undefined>;
  getUserByUsername(username: string): Promise<User | undefined>;
  createUser(user: InsertUser): Promise<User>;
  // Products
  getProducts(): Promise<Product[]>;
  getActiveProducts(): Promise<Product[]>;
  getProduct(id: number): Promise<Product | undefined>;
  getProductBySlug(slug: string): Promise<Product | undefined>;
  createProduct(product: InsertProduct): Promise<Product>;
  updateProduct(id: number, product: Partial<InsertProduct>): Promise<Product | undefined>;
  deleteProduct(id: number): Promise<boolean>;
  searchProducts(query: string): Promise<Product[]>;
}

export class DatabaseStorage implements IStorage {
  async getUser(id: number): Promise<User | undefined> {
    return db.select().from(users).where(eq(users.id, id)).get();
  }

  async getUserByUsername(username: string): Promise<User | undefined> {
    return db.select().from(users).where(eq(users.username, username)).get();
  }

  async createUser(insertUser: InsertUser): Promise<User> {
    return db.insert(users).values(insertUser).returning().get();
  }

  async getProducts(): Promise<Product[]> {
    return db.select().from(products).orderBy(desc(products.id)).all();
  }

  async getActiveProducts(): Promise<Product[]> {
    return db.select().from(products)
      .where(eq(products.status, "active"))
      .orderBy(asc(products.name))
      .all();
  }

  async getProduct(id: number): Promise<Product | undefined> {
    return db.select().from(products).where(eq(products.id, id)).get();
  }

  async getProductBySlug(slug: string): Promise<Product | undefined> {
    return db.select().from(products).where(eq(products.slug, slug)).get();
  }

  async createProduct(product: InsertProduct): Promise<Product> {
    return db.insert(products).values(product).returning().get();
  }

  async updateProduct(id: number, product: Partial<InsertProduct>): Promise<Product | undefined> {
    const result = db.update(products).set(product).where(eq(products.id, id)).returning().get();
    return result;
  }

  async deleteProduct(id: number): Promise<boolean> {
    const result = db.delete(products).where(eq(products.id, id)).run();
    return result.changes > 0;
  }

  async searchProducts(query: string): Promise<Product[]> {
    return db.select().from(products).where(like(products.name, `%${query}%`)).all();
  }
}

export const storage = new DatabaseStorage();
