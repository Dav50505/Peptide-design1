import {
  type User,
  type InsertUser,
  users,
  type Product,
  type InsertProduct,
  products,
} from "@shared/schema";
import { drizzle } from "drizzle-orm/better-sqlite3";
import Database from "better-sqlite3";
import { neon } from "@neondatabase/serverless";
import { asc, desc, eq, like } from "drizzle-orm";
import fs from "fs";
import path from "path";
import { fileURLToPath } from "url";

type LocalDb = ReturnType<typeof drizzle>;

type ProductRow = {
  id: number | string;
  name: string;
  slug: string;
  category: string;
  dosage: string;
  price: string | null;
  status: string;
  description: string | null;
  image_url: string | null;
  vial_size: string | null;
  bac_water_amount: string | null;
  concentration: string | null;
  typical_dose_range: string | null;
  syringe_units_note: string | null;
  storage_quick_note: string | null;
  administration_route: string | null;
  dosing_phases: string | null;
  concentration_math: string | null;
  reconstitution_steps: string | null;
  supplies: string | null;
  protocol_goal: string | null;
  protocol_schedule: string | null;
  protocol_dose_range: string | null;
  protocol_start_dose: string | null;
  protocol_target_dose: string | null;
  storage_lyophilized: string | null;
  storage_reconstituted: string | null;
  important_notes: string | null;
  mechanism: string | null;
  benefits: string | null;
  side_effects: string | null;
  lifestyle_factors: string | null;
  injection_technique: string | null;
  references: string | null;
  protocol: string | null;
  quickstart_paragraph: string | null;
  quickstart_bullets: string | null;
};

const productColumns = [
  "name",
  "slug",
  "category",
  "dosage",
  "price",
  "status",
  "description",
  "image_url",
  "vial_size",
  "bac_water_amount",
  "concentration",
  "typical_dose_range",
  "syringe_units_note",
  "storage_quick_note",
  "administration_route",
  "dosing_phases",
  "concentration_math",
  "reconstitution_steps",
  "supplies",
  "protocol_goal",
  "protocol_schedule",
  "protocol_dose_range",
  "protocol_start_dose",
  "protocol_target_dose",
  "storage_lyophilized",
  "storage_reconstituted",
  "important_notes",
  "mechanism",
  "benefits",
  "side_effects",
  "lifestyle_factors",
  "injection_technique",
  "references",
  "protocol",
  "quickstart_paragraph",
  "quickstart_bullets",
] as const;

const moduleDir = path.dirname(fileURLToPath(import.meta.url));

function findUp(
  filename: string,
  startDir: string,
  stopDir?: string,
): string | null {
  let currentDir = startDir;
  const resolvedStopDir = stopDir ? path.resolve(stopDir) : null;

  while (true) {
    const candidate = path.join(currentDir, filename);
    if (fs.existsSync(candidate)) {
      return candidate;
    }

    const parentDir = path.dirname(currentDir);
    if (parentDir === currentDir) {
      return null;
    }

    if (resolvedStopDir && currentDir === resolvedStopDir) {
      return null;
    }

    currentDir = parentDir;
  }
}

export function resolveAppRoot(): string {
  const packageJsonPath = findUp("package.json", moduleDir);
  return packageJsonPath ? path.dirname(packageJsonPath) : process.cwd();
}

export function resolveLocalDbPath(): string {
  const appRoot = resolveAppRoot();
  const explicitPath = process.env.LOCAL_DB_PATH;
  if (explicitPath) {
    return path.isAbsolute(explicitPath)
      ? explicitPath
      : path.resolve(appRoot, explicitPath);
  }

  const appDbPath = path.join(appRoot, "data.db");
  const localCandidate = findUp("data.db", appRoot, appRoot);
  if (localCandidate) {
    return localCandidate;
  }

  return appDbPath;
}

const appRoot = resolveAppRoot();
const localDbPath = resolveLocalDbPath();
const isVercelRuntime =
  process.env.VERCEL === "1" || process.env.VERCEL_ENV !== undefined;
const useRemoteProductsDb =
  process.env.USE_REMOTE_PRODUCTS_DB === "true" ||
  (isVercelRuntime && Boolean(process.env.DATABASE_URL));
const productSql =
  useRemoteProductsDb && process.env.DATABASE_URL
    ? neon(process.env.DATABASE_URL)
    : null;

function quoteIdentifier(identifier: string): string {
  return `"${identifier.replace(/"/g, "\"\"")}"`;
}

let localDbInstance: LocalDb | null = null;

function getLocalDb(): LocalDb {
  if (localDbInstance) {
    return localDbInstance;
  }

  console.log(`[Storage] App root: ${appRoot}`);
  console.log(`[Storage] Initializing local SQLite database at: ${localDbPath}`);

  if (!fs.existsSync(localDbPath)) {
    throw new Error(
      `Local SQLite database was not found at ${localDbPath}. Set LOCAL_DB_PATH to override the default database location.`,
    );
  }

  const sqlite = new Database(localDbPath);
  sqlite.pragma("journal_mode = WAL");

  const tables = sqlite
    .prepare("SELECT name FROM sqlite_master WHERE type='table'")
    .all() as Array<{ name: string }>;
  console.log(
    `[Storage] Local SQLite tables: ${JSON.stringify(
      tables.map((table) => table.name),
    )}`,
  );

  localDbInstance = drizzle(sqlite);
  return localDbInstance;
}

if (process.env.DATABASE_URL && !useRemoteProductsDb) {
  console.log(
    "[Storage] DATABASE_URL is set, but using local SQLite for products. Set USE_REMOTE_PRODUCTS_DB=true to opt into the remote database.",
  );
}

if (isVercelRuntime && process.env.DATABASE_URL && useRemoteProductsDb) {
  console.log("[Storage] Vercel runtime detected; using remote products database.");
}

function mapProductInputToColumns(product: Partial<InsertProduct>): Record<string, unknown> {
  return {
    name: product.name,
    slug: product.slug,
    category: product.category,
    dosage: product.dosage,
    price: product.price ?? null,
    status: product.status,
    description: product.description ?? null,
    image_url: product.imageUrl ?? null,
    vial_size: product.vialSize ?? null,
    bac_water_amount: product.bacWaterAmount ?? null,
    concentration: product.concentration ?? null,
    typical_dose_range: product.typicalDoseRange ?? null,
    syringe_units_note: product.syringeUnitsNote ?? null,
    storage_quick_note: product.storageQuickNote ?? null,
    administration_route: product.administrationRoute ?? null,
    dosing_phases: product.dosingPhases ?? null,
    concentration_math: product.concentrationMath ?? null,
    reconstitution_steps: product.reconstitutionSteps ?? null,
    supplies: product.supplies ?? null,
    protocol_goal: product.protocolGoal ?? null,
    protocol_schedule: product.protocolSchedule ?? null,
    protocol_dose_range: product.protocolDoseRange ?? null,
    protocol_start_dose: product.protocolStartDose ?? null,
    protocol_target_dose: product.protocolTargetDose ?? null,
    storage_lyophilized: product.storageLyophilized ?? null,
    storage_reconstituted: product.storageReconstituted ?? null,
    important_notes: product.importantNotes ?? null,
    mechanism: product.mechanism ?? null,
    benefits: product.benefits ?? null,
    side_effects: product.sideEffects ?? null,
    lifestyle_factors: product.lifestyleFactors ?? null,
    injection_technique: product.injectionTechnique ?? null,
    references: product.references ?? null,
    protocol: product.protocol ?? null,
    quickstart_paragraph: product.quickstartParagraph ?? null,
    quickstart_bullets: product.quickstartBullets ?? null,
  };
}

function mapProductRow(row: ProductRow): Product {
  return {
    id: Number(row.id),
    name: row.name,
    slug: row.slug,
    category: row.category,
    dosage: row.dosage,
    price: row.price,
    status: row.status,
    description: row.description,
    imageUrl: row.image_url,
    vialSize: row.vial_size,
    bacWaterAmount: row.bac_water_amount,
    concentration: row.concentration,
    typicalDoseRange: row.typical_dose_range,
    syringeUnitsNote: row.syringe_units_note,
    storageQuickNote: row.storage_quick_note,
    administrationRoute: row.administration_route,
    dosingPhases: row.dosing_phases,
    concentrationMath: row.concentration_math,
    reconstitutionSteps: row.reconstitution_steps,
    supplies: row.supplies,
    protocolGoal: row.protocol_goal,
    protocolSchedule: row.protocol_schedule,
    protocolDoseRange: row.protocol_dose_range,
    protocolStartDose: row.protocol_start_dose,
    protocolTargetDose: row.protocol_target_dose,
    storageLyophilized: row.storage_lyophilized,
    storageReconstituted: row.storage_reconstituted,
    importantNotes: row.important_notes,
    mechanism: row.mechanism,
    benefits: row.benefits,
    sideEffects: row.side_effects,
    lifestyleFactors: row.lifestyle_factors,
    injectionTechnique: row.injection_technique,
    references: row.references,
    protocol: row.protocol,
    quickstartParagraph: row.quickstart_paragraph,
    quickstartBullets: row.quickstart_bullets,
  };
}

async function getRemoteProducts(query: string, params: unknown[] = []): Promise<Product[]> {
  if (!productSql) {
    throw new Error("DATABASE_URL is not configured");
  }

  const rows = await productSql.query(query, params);
  return (rows as ProductRow[]).map(mapProductRow);
}

async function getRemoteProduct(query: string, params: unknown[] = []): Promise<Product | undefined> {
  const rows = await getRemoteProducts(query, params);
  return rows[0];
}

export interface IStorage {
  getUser(id: number): Promise<User | undefined>;
  getUserByUsername(username: string): Promise<User | undefined>;
  createUser(user: InsertUser): Promise<User>;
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
    return getLocalDb().select().from(users).where(eq(users.id, id)).get();
  }

  async getUserByUsername(username: string): Promise<User | undefined> {
    return getLocalDb()
      .select()
      .from(users)
      .where(eq(users.username, username))
      .get();
  }

  async createUser(insertUser: InsertUser): Promise<User> {
    return getLocalDb().insert(users).values(insertUser).returning().get();
  }

  async getProducts(): Promise<Product[]> {
    if (!productSql) {
      return getLocalDb().select().from(products).orderBy(desc(products.id)).all();
    }

    return getRemoteProducts("SELECT * FROM products ORDER BY id DESC");
  }

  async getActiveProducts(): Promise<Product[]> {
    if (!productSql) {
      return getLocalDb()
        .select()
        .from(products)
        .where(eq(products.status, "active"))
        .orderBy(asc(products.name))
        .all();
    }

    return getRemoteProducts(
      "SELECT * FROM products WHERE status = $1 ORDER BY name ASC",
      ["active"],
    );
  }

  async getProduct(id: number): Promise<Product | undefined> {
    if (!productSql) {
      return getLocalDb().select().from(products).where(eq(products.id, id)).get();
    }

    return getRemoteProduct("SELECT * FROM products WHERE id = $1", [id]);
  }

  async getProductBySlug(slug: string): Promise<Product | undefined> {
    if (!productSql) {
      return getLocalDb().select().from(products).where(eq(products.slug, slug)).get();
    }

    return getRemoteProduct("SELECT * FROM products WHERE slug = $1", [slug]);
  }

  async createProduct(product: InsertProduct): Promise<Product> {
    if (!productSql) {
      return getLocalDb().insert(products).values(product).returning().get();
    }

    const mappedProduct = mapProductInputToColumns(product);
    const values = productColumns.map((column) => mappedProduct[column]);
    const placeholders = productColumns.map((_, index) => `$${index + 1}`).join(", ");
    const quotedColumns = productColumns.map(quoteIdentifier).join(", ");
    const query = `
      INSERT INTO products (${quotedColumns})
      VALUES (${placeholders})
      RETURNING *
    `;
    const created = await getRemoteProduct(query, values);

    if (!created) {
      throw new Error("Failed to create product");
    }

    return created;
  }

  async updateProduct(
    id: number,
    product: Partial<InsertProduct>,
  ): Promise<Product | undefined> {
    if (!productSql) {
      return getLocalDb()
        .update(products)
        .set(product)
        .where(eq(products.id, id))
        .returning()
        .get();
    }

    const mappedProduct = mapProductInputToColumns(product);
    const entries = Object.entries(mappedProduct).filter(([, value]) => value !== undefined);
    if (entries.length === 0) {
      return this.getProduct(id);
    }

    const setClause = entries
      .map(([column], index) => `${quoteIdentifier(column)} = $${index + 1}`)
      .join(", ");
    const params = entries.map(([, value]) => value);
    params.push(id);

    return getRemoteProduct(
      `UPDATE products SET ${setClause} WHERE id = $${entries.length + 1} RETURNING *`,
      params,
    );
  }

  async deleteProduct(id: number): Promise<boolean> {
    if (!productSql) {
      const result = getLocalDb().delete(products).where(eq(products.id, id)).run();
      return result.changes > 0;
    }

    const rows = await getRemoteProducts(
      "DELETE FROM products WHERE id = $1 RETURNING *",
      [id],
    );
    return rows.length > 0;
  }

  async searchProducts(query: string): Promise<Product[]> {
    if (!productSql) {
      return getLocalDb()
        .select()
        .from(products)
        .where(like(products.name, `%${query}%`))
        .all();
    }

    return getRemoteProducts(
      "SELECT * FROM products WHERE name ILIKE $1 ORDER BY id DESC",
      [`%${query}%`],
    );
  }
}

export const storage = new DatabaseStorage();
