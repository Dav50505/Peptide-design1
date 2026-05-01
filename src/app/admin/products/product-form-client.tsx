"use client";

import { useEffect, useState } from "react";
import { useQuery, useMutation } from "@tanstack/react-query";
import { useRouter, useParams } from "next/navigation";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { queryClient, apiRequest } from "@/lib/queryClient";
import { useToast } from "@/hooks/use-toast";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import { Switch } from "@/components/ui/switch";
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
  FormDescription,
} from "@/components/ui/form";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { ArrowLeft, Loader2, Save, Plus, Trash2, Atom, BookOpen, FlaskConical, ShoppingCart, FileText, Snowflake, MapPin, Beaker, Scale, Activity, Syringe, Info, ListTree } from "lucide-react";
import type { Product } from "@shared/schema";

// ─── Dosing table types ───
type DosingColumn = { key: string; label: string };
type DosingRow = Record<string, string>;
type DosingTable = { title: string; columns: DosingColumn[]; phases: DosingRow[] };

// ─── Reference row type ───
type Reference = { title: string; description: string; url: string };

// ─── Form schema ───
const formSchema = z.object({
  name: z.string().min(1, "Name is required"),
  slug: z.string().min(1, "Slug is required").regex(/^[a-z0-9-]+$/, "Lowercase letters, numbers, hyphens only"),
  category: z.string().min(1, "Category is required"),
  dosage: z.string().min(1, "Dosage is required"),
  price: z.string().optional(),
  visible: z.boolean().default(true),
  description: z.string().optional(),
  imageUrl: z.string().optional(),

  // Quickstart
  quickstartParagraph: z.string().optional(),
  quickstartBullets: z.string().optional(),
  vialSize: z.string().optional(),
  bacWaterAmount: z.string().optional(),
  concentration: z.string().optional(),
  typicalDoseRange: z.string().optional(),
  syringeUnitsNote: z.string().optional(),
  storageQuickNote: z.string().optional(),

  // Dosing
  administrationRoute: z.string().optional(),
  concentrationMath: z.string().optional(),

  // Protocol Overview
  protocolGoal: z.string().optional(),
  protocolSchedule: z.string().optional(),
  protocolDoseRange: z.string().optional(),
  protocolStartDose: z.string().optional(),
  protocolTargetDose: z.string().optional(),

  // Storage
  storageLyophilized: z.string().optional(),
  storageReconstituted: z.string().optional(),

  // Content fields
  mechanism: z.string().optional(),
  benefits: z.string().optional(),
  sideEffects: z.string().optional(),
  lifestyleFactors: z.string().optional(),
  injectionTechnique: z.string().optional(),
});

type FormValues = z.infer<typeof formSchema>;

const CATEGORIES = [
  "AMPK Activator", "Amino Acid Derivative", "Amylin Analog", "Anti-Cancer Peptide",
  "Anti-Inflammatory Peptide", "Antimicrobial Peptide", "Antioxidant", "Anxiolytic Peptide",
  "Bioregulator Peptide", "Blend", "Coenzyme", "Copper Peptide",
  "Dual GIP/GLP-1 Agonist", "Dual GLP-1/Glucagon Agonist", "ERRα Agonist",
  "GLP-1 Receptor Agonist", "GnRH Agonist", "Gonadotropin", "Growth Factor",
  "Growth Hormone Fragment", "Growth Hormone Releasing Hormone Analog",
  "Growth Hormone Releasing Peptide", "Growth Hormone Secretagogue",
  "Immunomodulator", "Investigational Peptide", "Melanocortin Agonist",
  "Mitochondria-Targeted Peptide", "Mitochondrial Peptide", "NNMT Inhibitor",
  "Neuropeptide", "Neuropeptide Complex", "Neuropeptide Hormone",
  "Neuroprotective Peptide", "Neurotrophic Peptide", "Pro-Apoptotic Peptide",
  "Senolytic Peptide", "Stack", "Telomerase Activator", "Tissue-Protective Peptide",
  "Tissue-Repair Peptide", "Triple Agonist", "Other",
];

function slugify(text: string): string {
  return text.toLowerCase().replace(/[^a-z0-9]+/g, "-").replace(/(^-|-$)/g, "");
}

function parseJsonArray(value: string | null | undefined): unknown[] {
  try {
    const parsed = JSON.parse(value || "[]");
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
}

function parseJsonValue(value: string | null | undefined): unknown {
  try {
    return JSON.parse(value || "[]");
  } catch {
    return [];
  }
}

const DOSING_COLUMN_LABELS: Record<string, string> = {
  phase: "Phase",
  week: "Week",
  dose: "Dose",
  per_injection: "Per-Injection Dose",
  units: "Volume / Units",
  volume: "Volume / Units",
  weekly_total: "Weekly Total",
  notes: "Notes",
  vials: "Vials Needed",
  frequency: "Frequency",
};

const KNOWN_DOSING_COLUMN_KEYS = [
  "phase",
  "week",
  "dose",
  "per_injection",
  "units",
  "volume",
  "weekly_total",
  "notes",
  "vials",
  "frequency",
];

const DEFAULT_DOSING_COLUMNS: DosingColumn[] = [
  { key: "phase", label: "Phase" },
  { key: "dose", label: "Dose" },
  { key: "units", label: "Volume / Units" },
];

function normalizeDosingRow(item: unknown): DosingRow {
  const row = typeof item === "object" && item !== null
    ? (item as Record<string, unknown>)
    : {};

  return Object.fromEntries(
    Object.entries(row)
      .filter(([key]) => key.trim().length > 0)
      .map(([key, value]) => [
        key,
        typeof value === "string" ? value : String(value ?? ""),
      ]),
  );
}

function inferDosingColumns(rows: DosingRow[]): DosingColumn[] {
  const keys = rows.reduce<string[]>((acc, row) => {
    Object.keys(row).forEach((key) => {
      if (!acc.includes(key)) acc.push(key);
    });
    return acc;
  }, []);

  if (keys.length === 0) return DEFAULT_DOSING_COLUMNS;

  const orderedKeys = [
    ...KNOWN_DOSING_COLUMN_KEYS.filter((key) => keys.includes(key)),
    ...keys.filter((key) => !KNOWN_DOSING_COLUMN_KEYS.includes(key)),
  ];

  return orderedKeys.map((key) => ({
    key,
    label: DOSING_COLUMN_LABELS[key] ?? key.replace(/_/g, " ").replace(/\b\w/g, (char) => char.toUpperCase()),
  }));
}

function normalizeDosingColumns(value: unknown, rows: DosingRow[]): DosingColumn[] {
  const columns = Array.isArray(value)
    ? value.reduce<DosingColumn[]>((acc, item) => {
        const column = typeof item === "object" && item !== null
          ? (item as Record<string, unknown>)
          : {};
        const key = typeof column.key === "string" ? column.key.trim() : "";
        if (!key || acc.some((existing) => existing.key === key)) return acc;

        acc.push({
          key,
          label:
            typeof column.label === "string"
              ? column.label
              : DOSING_COLUMN_LABELS[key] ?? key,
        });
        return acc;
      }, [])
    : [];

  const inferredColumns = inferDosingColumns(rows);
  inferredColumns.forEach((column) => {
    if (!columns.some((existing) => existing.key === column.key)) {
      columns.push(column);
    }
  });

  return columns.length > 0 ? columns : DEFAULT_DOSING_COLUMNS;
}

function stripDosingPrefix(phase: string, prefix: string): string {
  return phase.startsWith(prefix) ? phase.slice(prefix.length).trim() : phase;
}

function tableTitleForPrefix(prefix: string): string {
  if (prefix === "Standard:") return "Standard / Gradual Approach";
  if (prefix === "Extended:") return "Extended 12-Week Protocol (Optional)";
  if (prefix === "Aggressive:") return "Advanced / Aggressive Protocol";
  return "Advanced / Extended Approach";
}

function normalizeLegacyDosingTables(rows: unknown[]): DosingTable[] {
  const phases = rows.map(normalizeDosingRow);
  const prefixes = ["Standard:", "Extended:", "Advanced:", "Aggressive:"];
  const hasPrefixedRows = phases.some((phase) =>
    prefixes.some((prefix) => (phase.phase ?? "").startsWith(prefix)),
  );

  if (!hasPrefixedRows) {
    return [{ title: "Dosing Schedule", columns: inferDosingColumns(phases), phases }];
  }

  const tables = prefixes
    .map((prefix) => {
      const prefixedPhases = phases
        .filter((phase) => (phase.phase ?? "").startsWith(prefix))
        .map((phase) => ({
          ...phase,
          phase: stripDosingPrefix(phase.phase ?? "", prefix),
        }));

      return {
        title: tableTitleForPrefix(prefix),
        columns: inferDosingColumns(prefixedPhases),
        phases: prefixedPhases,
      };
    })
    .filter((table) => table.phases.length > 0);

  const ungroupedPhases = phases.filter((phase) =>
    !prefixes.some((prefix) => (phase.phase ?? "").startsWith(prefix)),
  );

  return ungroupedPhases.length > 0
    ? [...tables, { title: "Additional Dosing", columns: inferDosingColumns(ungroupedPhases), phases: ungroupedPhases }]
    : tables;
}

function normalizeDosingTables(value: string | null | undefined): DosingTable[] {
  const parsed = parseJsonValue(value);

  if (Array.isArray(parsed)) {
    return normalizeLegacyDosingTables(parsed);
  }

  if (typeof parsed === "object" && parsed !== null) {
    const maybeTables = (parsed as Record<string, unknown>).tables;
    if (Array.isArray(maybeTables)) {
      const tables = maybeTables.map((item, index) => {
        const row = typeof item === "object" && item !== null
          ? (item as Record<string, unknown>)
          : {};
        const phases = Array.isArray(row.phases)
          ? row.phases.map(normalizeDosingRow)
          : [];
        const columns = normalizeDosingColumns(row.columns, phases);

        return {
          title:
            typeof row.title === "string" && row.title.trim()
              ? row.title
              : `Dosing Table ${index + 1}`,
          columns,
          phases,
        };
      });

      if (tables.length > 0) return tables;
    }
  }

  return [{ title: "Dosing Schedule", columns: DEFAULT_DOSING_COLUMNS, phases: [] }];
}

function normalizeDosingTablesForSave(tables: DosingTable[]): DosingTable[] {
  return tables.map((table, index) => ({
    title: table.title.trim() || `Dosing Table ${index + 1}`,
    columns: normalizeDosingColumns(table.columns, table.phases),
    phases: table.phases.map((phase) =>
      normalizeDosingColumns(table.columns, table.phases).reduce<DosingRow>((row, column) => {
        row[column.key] = phase[column.key] ?? "";
        return row;
      }, {}),
    ),
  }));
}

function serializeDosingTables(tables: DosingTable[]): string {
  return JSON.stringify({ tables: normalizeDosingTablesForSave(tables) });
}

function createEmptyDosingTable(index: number): DosingTable {
  return { title: `Dosing Table ${index + 1}`, columns: DEFAULT_DOSING_COLUMNS, phases: [] };
}

function createBlankDosingTable(index: number): DosingTable {
  return {
    title: `Dosing Table ${index + 1}`,
    columns: [{ key: "custom_1", label: "" }],
    phases: [{ custom_1: "" }],
  };
}

function normalizeStringList(value: string | null | undefined): string[] {
  return parseJsonArray(value).map((item) =>
    typeof item === "string" ? item : String(item ?? ""),
  );
}

function normalizeReferences(value: string | null | undefined): Reference[] {
  return parseJsonArray(value).map((item) => {
    const row = typeof item === "object" && item !== null
      ? (item as Record<string, unknown>)
      : {};

    return {
      title: typeof row.title === "string" ? row.title : "",
      description: typeof row.description === "string" ? row.description : "",
      url: typeof row.url === "string" ? row.url : "",
    };
  });
}

// ─── Editable list component (for supplies, notes, reconstitution steps) ───
function EditableList({
  label,
  description,
  items,
  onChange,
  placeholder,
  testId,
}: {
  label: string;
  description?: string;
  items: string[];
  onChange: (items: string[]) => void;
  placeholder: string;
  testId: string;
}) {
  return (
    <div className="space-y-2">
      <div className="flex items-center justify-between">
        <label className="text-sm font-medium">{label}</label>
        <Button
          type="button"
          variant="ghost"
          size="sm"
          onClick={() => onChange([...items, ""])}
          data-testid={`button-add-${testId}`}
        >
          <Plus className="h-3.5 w-3.5 mr-1" /> Add
        </Button>
      </div>
      {description && <p className="text-xs text-muted-foreground">{description}</p>}
      {items.length === 0 && (
        <p className="text-sm text-muted-foreground py-2">None added yet. Click "Add" to start.</p>
      )}
      <div className="space-y-2">
        {items.map((item, i) => (
          <div key={i} className="flex items-start gap-2">
            <span className="text-xs text-muted-foreground mt-2.5 w-5 shrink-0 text-right">{i + 1}.</span>
            <Textarea
              value={item}
              onChange={(e) => {
                const next = [...items];
                next[i] = e.target.value;
                onChange(next);
              }}
              placeholder={placeholder}
              rows={2}
              className="flex-1 text-sm"
              data-testid={`${testId}-${i}`}
            />
            <Button
              type="button"
              variant="ghost"
              size="sm"
              onClick={() => onChange(items.filter((_, idx) => idx !== i))}
              className="text-destructive hover:text-destructive mt-0.5"
              data-testid={`button-remove-${testId}-${i}`}
            >
              <Trash2 className="h-3.5 w-3.5" />
            </Button>
          </div>
        ))}
      </div>
    </div>
  );
}

function createEmptyDosingRow(columns: DosingColumn[]): DosingRow {
  return columns.reduce<DosingRow>((row, column) => {
    row[column.key] = "";
    return row;
  }, {});
}

function createCustomColumnKey(table: DosingTable): string {
  const usedKeys = new Set([
    ...table.columns.map((column) => column.key),
    ...table.phases.flatMap((phase) => Object.keys(phase)),
  ]);
  let index = 1;
  while (usedKeys.has(`custom_${index}`)) index += 1;
  return `custom_${index}`;
}

function placeholderForDosingColumn(key: string): string {
  if (key === "phase" || key === "week") return "e.g. Weeks 1-2";
  if (key === "dose") return "e.g. 2.5 mg";
  if (key === "units" || key === "volume") return "e.g. 0.50 mL (50 units)";
  if (key === "frequency") return "e.g. Once daily";
  if (key === "notes") return "Optional note";
  return "";
}

// ─── Dosing tables editor ───
function DosingTablesEditor({
  tables,
  onChange,
}: {
  tables: DosingTable[];
  onChange: (tables: DosingTable[]) => void;
}) {
  const updateTable = (tableIndex: number, nextTable: DosingTable) => {
    const next = [...tables];
    next[tableIndex] = nextTable;
    onChange(next);
  };

  return (
    <div className="space-y-4">
      <div className="flex items-center justify-between">
        <label className="text-sm font-medium">Dosing Phases</label>
        <Button
          type="button"
          variant="ghost"
          size="sm"
          onClick={() => onChange([...tables, createBlankDosingTable(tables.length)])}
          data-testid="button-add-dosing-table"
        >
          <Plus className="h-3.5 w-3.5 mr-1" /> Add Table
        </Button>
      </div>
      <p className="text-xs text-muted-foreground">Each named table becomes a dosing table on the protocol page.</p>
      {tables.map((table, tableIndex) => {
        const columns = normalizeDosingColumns(table.columns, table.phases);

        return (
          <div key={tableIndex} className="rounded-md border p-3 space-y-3">
            <div className="flex flex-col gap-2 sm:flex-row sm:items-end">
              <div className="flex-1 space-y-1">
                <label className="text-xs font-medium text-muted-foreground">Table Name</label>
                <Input
                  value={table.title}
                  onChange={(e) => updateTable(tableIndex, { ...table, title: e.target.value })}
                  placeholder="e.g. Standard / Gradual Approach"
                  className="text-sm h-9"
                  data-testid={`input-dosing-table-title-${tableIndex}`}
                />
              </div>
              <div className="flex flex-wrap items-center gap-2">
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  onClick={() =>
                    updateTable(tableIndex, {
                      ...table,
                      columns,
                      phases: [...table.phases, createEmptyDosingRow(columns)],
                    })
                  }
                  data-testid={`button-add-phase-${tableIndex}`}
                >
                  <Plus className="h-3.5 w-3.5 mr-1" /> Add Row
                </Button>
                <Button
                  type="button"
                  variant="ghost"
                  size="sm"
                  onClick={() => {
                    const key = createCustomColumnKey({ ...table, columns });
                    updateTable(tableIndex, {
                      ...table,
                      columns: [...columns, { key, label: "" }],
                      phases: table.phases.map((phase) => ({ ...phase, [key]: "" })),
                    });
                  }}
                  data-testid={`button-add-column-${tableIndex}`}
                >
                  <Plus className="h-3.5 w-3.5 mr-1" /> Add Column
                </Button>
                {tables.length > 1 && (
                  <Button
                    type="button"
                    variant="ghost"
                    size="sm"
                    onClick={() => onChange(tables.filter((_, idx) => idx !== tableIndex))}
                    className="text-destructive hover:text-destructive"
                    data-testid={`button-remove-dosing-table-${tableIndex}`}
                  >
                    <Trash2 className="h-3.5 w-3.5" />
                  </Button>
                )}
              </div>
            </div>
            {table.phases.length === 0 && (
              <p className="text-sm text-muted-foreground py-2">No dosing rows added yet.</p>
            )}
            <div className="rounded-md border overflow-x-auto">
              <table className="w-full min-w-[640px] text-sm">
                <thead>
                  <tr className="bg-muted/40 border-b">
                    {columns.map((column, columnIndex) => (
                      <th key={column.key} className="text-left py-2 px-2 font-medium text-muted-foreground min-w-[150px]">
                        <div className="flex items-center gap-1.5">
                          <Input
                            value={column.label}
                            onChange={(e) => {
                              const nextColumns = [...columns];
                              nextColumns[columnIndex] = { ...column, label: e.target.value };
                              updateTable(tableIndex, { ...table, columns: nextColumns });
                            }}
                            placeholder="Column"
                            className="h-8 border-transparent bg-transparent px-0 text-xs font-bold uppercase tracking-[0.04em] text-foreground shadow-none placeholder:text-muted-foreground focus-visible:border-input focus-visible:bg-background focus-visible:px-2 focus-visible:ring-1"
                            data-testid={`input-dosing-column-label-${tableIndex}-${columnIndex}`}
                          />
                          {columns.length > 1 && (
                            <Button
                              type="button"
                              variant="ghost"
                              size="sm"
                              onClick={() => {
                                const nextColumns = columns.filter((_, idx) => idx !== columnIndex);
                                const phases = table.phases.map((phase) => {
                                  const { [column.key]: _removed, ...remaining } = phase;
                                  return remaining;
                                });
                                updateTable(tableIndex, { ...table, columns: nextColumns, phases });
                              }}
                              className="text-destructive hover:text-destructive h-8 w-8 shrink-0 p-0"
                              data-testid={`button-remove-dosing-column-${tableIndex}-${columnIndex}`}
                            >
                              <Trash2 className="h-3.5 w-3.5" />
                            </Button>
                          )}
                        </div>
                      </th>
                    ))}
                    <th className="w-10"></th>
                  </tr>
                </thead>
                <tbody>
                  {table.phases.map((phase, phaseIndex) => (
                    <tr key={phaseIndex} className="border-b last:border-0">
                      {columns.map((column) => (
                        <td key={column.key} className="py-1.5 px-2">
                          <Input
                            value={phase[column.key] ?? ""}
                            onChange={(e) => {
                              const phases = [...table.phases];
                              phases[phaseIndex] = {
                                ...phases[phaseIndex],
                                [column.key]: e.target.value,
                              };
                              updateTable(tableIndex, { ...table, columns, phases });
                            }}
                            placeholder={placeholderForDosingColumn(column.key)}
                            className="text-sm h-8"
                            data-testid={`input-dosing-cell-${tableIndex}-${phaseIndex}-${column.key}`}
                          />
                        </td>
                      ))}
                      <td className="py-1.5 px-1">
                        <Button
                          type="button"
                          variant="ghost"
                          size="sm"
                          onClick={() =>
                            updateTable(tableIndex, {
                              ...table,
                              columns,
                              phases: table.phases.filter((_, idx) => idx !== phaseIndex),
                            })
                          }
                          className="text-destructive hover:text-destructive h-8 w-8 p-0"
                          data-testid={`button-remove-phase-${tableIndex}-${phaseIndex}`}
                        >
                          <Trash2 className="h-3.5 w-3.5" />
                        </Button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        );
      })}
    </div>
  );
}

// ─── References editor ───
function ReferencesEditor({
  refs,
  onChange,
}: {
  refs: Reference[];
  onChange: (refs: Reference[]) => void;
}) {
  return (
    <div className="space-y-2">
      <div className="flex items-center justify-between">
        <label className="text-sm font-medium">References</label>
        <Button
          type="button"
          variant="ghost"
          size="sm"
          onClick={() => onChange([...refs, { title: "", description: "", url: "" }])}
          data-testid="button-add-reference"
        >
          <Plus className="h-3.5 w-3.5 mr-1" /> Add Reference
        </Button>
      </div>
      <p className="text-xs text-muted-foreground">Journal citations or source links shown at the bottom of the protocol page.</p>
      {refs.length === 0 && (
        <p className="text-sm text-muted-foreground py-2">No references added yet.</p>
      )}
      <div className="space-y-3">
        {refs.map((ref, i) => (
          <div key={i} className="rounded-md border p-3 space-y-2">
            <div className="flex items-center justify-between">
              <span className="text-xs font-medium text-muted-foreground">Reference {i + 1}</span>
              <Button
                type="button"
                variant="ghost"
                size="sm"
                onClick={() => onChange(refs.filter((_, idx) => idx !== i))}
                className="text-destructive hover:text-destructive h-7 px-2"
                data-testid={`button-remove-ref-${i}`}
              >
                <Trash2 className="h-3.5 w-3.5" />
              </Button>
            </div>
            <Input
              value={ref.title}
              onChange={(e) => {
                const next = [...refs];
                next[i] = { ...next[i], title: e.target.value };
                onChange(next);
              }}
              placeholder="Source title — e.g. Nature Medicine (2014)"
              className="text-sm"
              data-testid={`input-ref-title-${i}`}
            />
            <Input
              value={ref.description}
              onChange={(e) => {
                const next = [...refs];
                next[i] = { ...next[i], description: e.target.value };
                onChange(next);
              }}
              placeholder="Brief description — e.g. NNMT knockdown protects against obesity"
              className="text-sm"
              data-testid={`input-ref-desc-${i}`}
            />
            <Input
              value={ref.url}
              onChange={(e) => {
                const next = [...refs];
                next[i] = { ...next[i], url: e.target.value };
                onChange(next);
              }}
              placeholder="URL — e.g. https://pubmed.ncbi.nlm.nih.gov/..."
              className="text-sm"
              data-testid={`input-ref-url-${i}`}
            />
          </div>
        ))}
      </div>
    </div>
  );
}

// ─── Section wrapper ───
function Section({ title, icon: Icon, isBlueHeader, children }: { title: string; icon?: React.ElementType; isBlueHeader?: boolean; children: React.ReactNode }) {
  return (
    <section className={`pg-protocol-section ${isBlueHeader ? 'pg-protocol-section--blue-header' : ''} mb-8`}>
      {isBlueHeader ? (
        <div className="pg-protocol-section__header-blue">
          <h2>{Icon && <Icon className="pg-section-icon" />} {title}</h2>
        </div>
      ) : (
        <h2>{Icon && <Icon className="pg-section-icon" />} {title}</h2>
      )}
      <div className="space-y-5 mt-4">
        {children}
      </div>
    </section>
  );
}

// ─── Main Form ───
export default function ProductForm({
  initialProduct,
}: {
  initialProduct?: Product;
}) {
  const params = useParams<{ id: string }>();
  const router = useRouter();
  const isEdit = params.id !== undefined && params.id !== "new";
  
  const { toast } = useToast();

  // State for dynamic list fields (stored as JSON in DB)
  const [dosingTables, setDosingTables] = useState<DosingTable[]>([
    { title: "Dosing Schedule", columns: DEFAULT_DOSING_COLUMNS, phases: [] },
  ]);
  const [reconstitutionSteps, setReconstitutionSteps] = useState<string[]>([]);
  const [supplies, setSupplies] = useState<string[]>([]);
  const [importantNotes, setImportantNotes] = useState<string[]>([]);
  const [references, setReferences] = useState<Reference[]>([]);

  const {
    data: fetchedProduct,
    isLoading,
    error,
  } = useQuery<Product>({
    queryKey: [`/api/products/${params.id}`],
    enabled: isEdit && !initialProduct,
    initialData: initialProduct,
  });
  const product = initialProduct ?? fetchedProduct;

  const form = useForm<FormValues>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      name: "", slug: "", category: "", dosage: "", price: "", visible: true,
      description: "", imageUrl: "",
      quickstartParagraph: "", quickstartBullets: "",
      vialSize: "", bacWaterAmount: "", concentration: "", typicalDoseRange: "",
      syringeUnitsNote: "", storageQuickNote: "",
      administrationRoute: "", concentrationMath: "",
      protocolGoal: "", protocolSchedule: "", protocolDoseRange: "",
      protocolStartDose: "", protocolTargetDose: "",
      storageLyophilized: "", storageReconstituted: "",
      mechanism: "", benefits: "", sideEffects: "",
      lifestyleFactors: "", injectionTechnique: "",
    },
  });

  // Populate form when editing
  useEffect(() => {
    if (product) {
      form.reset({
        name: product.name ?? "",
        slug: product.slug ?? "",
        category: product.category ?? "",
        dosage: product.dosage ?? "",
        price: product.price ?? "",
        visible: product.status === "active",
        description: product.description ?? "",
        imageUrl: product.imageUrl ?? "",
        quickstartParagraph: product.quickstartParagraph ?? "",
        quickstartBullets: product.quickstartBullets ?? "",
        vialSize: product.vialSize ?? "",
        bacWaterAmount: product.bacWaterAmount ?? "",
        concentration: product.concentration ?? "",
        typicalDoseRange: product.typicalDoseRange ?? "",
        syringeUnitsNote: product.syringeUnitsNote ?? "",
        storageQuickNote: product.storageQuickNote ?? "",
        administrationRoute: product.administrationRoute ?? "",
        concentrationMath: product.concentrationMath ?? "",
        protocolGoal: product.protocolGoal ?? "",
        protocolSchedule: product.protocolSchedule ?? "",
        protocolDoseRange: product.protocolDoseRange ?? "",
        protocolStartDose: product.protocolStartDose ?? "",
        protocolTargetDose: product.protocolTargetDose ?? "",
        storageLyophilized: product.storageLyophilized ?? "",
        storageReconstituted: product.storageReconstituted ?? "",
        mechanism: product.mechanism ?? "",
        benefits: product.benefits ?? "",
        sideEffects: product.sideEffects ?? "",
        lifestyleFactors: product.lifestyleFactors ?? "",
        injectionTechnique: product.injectionTechnique ?? "",
      });
      setDosingTables(normalizeDosingTables(product.dosingPhases));
      setReconstitutionSteps(normalizeStringList(product.reconstitutionSteps));
      setSupplies(normalizeStringList(product.supplies));
      setImportantNotes(normalizeStringList(product.importantNotes));
      setReferences(normalizeReferences(product.references));
    }
  }, [product, form]);

  // Auto-slug
  const watchName = form.watch("name");
  useEffect(() => {
    if (!isEdit && watchName) {
      const auto = slugify(watchName);
      form.setValue("slug", auto);
    }
  }, [watchName, isEdit, form]);

  const createMutation = useMutation({
    mutationFn: async (data: any) => {
      const res = await apiRequest("POST", "/api/products", data);
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/products"] });
      queryClient.invalidateQueries({ queryKey: ["/api/stats"] });
      queryClient.invalidateQueries({ queryKey: ["/api/public/products"] });
      toast({ title: "Product created" });
      router.push("/admin/products");
    },
    onError: (err: Error) => {
      toast({ title: "Failed to create product", description: err.message, variant: "destructive" });
    },
  });

  const updateMutation = useMutation({
    mutationFn: async (data: any) => {
      const res = await apiRequest("PATCH", `/api/products/${params.id}`, data);
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/products"] });
      queryClient.invalidateQueries({ queryKey: [`/api/products/${params.id}`] });
      queryClient.invalidateQueries({ queryKey: ["/api/stats"] });
      queryClient.invalidateQueries({ queryKey: ["/api/public/products"] });
      toast({ title: "Product updated" });
      router.push("/admin/products");
    },
    onError: (err: Error) => {
      toast({ title: "Failed to update product", description: err.message, variant: "destructive" });
    },
  });

  const onSubmit = (data: FormValues) => {
    const { visible, ...values } = data;
    const payload = {
      ...values,
      status: visible ? "active" : "hidden",
      dosingPhases: serializeDosingTables(dosingTables),
      reconstitutionSteps: JSON.stringify(reconstitutionSteps),
      supplies: JSON.stringify(supplies),
      importantNotes: JSON.stringify(importantNotes),
      references: JSON.stringify(references),
    };
    if (isEdit) {
      updateMutation.mutate(payload);
    } else {
      createMutation.mutate(payload);
    }
  };

  const isPending = createMutation.isPending || updateMutation.isPending;

  if (isEdit && isLoading) {
    return (
      <div className="flex items-center justify-center py-20">
        <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
      </div>
    );
  }

  if (isEdit && error) {
    return (
      <div className="rounded-lg border border-destructive/40 bg-destructive/5 p-6">
        <h2 className="text-lg font-semibold text-destructive">Failed to load product</h2>
        <p className="mt-2 text-sm text-muted-foreground">{(error as Error).message}</p>
        <div className="mt-4">
          <Button variant="outline" onClick={() => router.push("/admin/products")}>
            <ArrowLeft className="h-4 w-4 mr-2" />
            Back to products
          </Button>
        </div>
      </div>
    );
  }

  if (isEdit && !product) {
    return (
      <div className="rounded-lg border bg-card p-6">
        <h2 className="text-lg font-semibold">Product not found</h2>
        <p className="mt-2 text-sm text-muted-foreground">
          The requested product could not be loaded from the live database.
        </p>
        <div className="mt-4">
          <Button variant="outline" onClick={() => router.push("/admin/products")}>
            <ArrowLeft className="h-4 w-4 mr-2" />
            Back to products
          </Button>
        </div>
      </div>
    );
  }

  // ─── Sidebar TOC for long form ───
  const sections = [
    "Basic Information",
    "Quickstart Highlights",
    "Dosing & Reconstitution",
    "Reconstitution Steps",
    "Supplies Needed",
    "Protocol Overview",
    "Storage Instructions",
    "Important Notes",
    "How This Works",
    "Benefits & Side Effects",
    "Lifestyle Factors",
    "Injection Technique",
    "References",
  ];

  return (
    <div className="flex gap-8">
      {/* Sticky TOC */}
      <aside className="pg-toc hidden xl:block shrink-0 w-48 self-start sticky top-8" style={{ border: '1px solid var(--pg-border)', borderRadius: 'var(--pg-radius-lg)', background: 'var(--pg-surface)' }}>
        <div className="pg-toc__title-wrapper">
          <ListTree className="pg-toc__icon" />
          <p className="pg-toc__title">Table of Contents</p>
        </div>
        <ul className="pg-toc__list" role="list">
          {sections.map((s) => {
            const id = s.toLowerCase().replace(/[^a-z0-9]+/g, "-");
            return (
              <li key={id}>
                <button
                  type="button"
                  onClick={() => document.getElementById(id)?.scrollIntoView({ behavior: "smooth", block: "start" })}
                  className="block text-left w-full truncate hover:text-foreground transition-colors"
                  data-testid={`toc-${id}`}
                >
                  {s}
                </button>
              </li>
            );
          })}
        </ul>
      </aside>

      {/* Form */}
      <div className="flex-1 max-w-3xl space-y-6">
        <div className="flex items-center gap-3">
          <Button variant="ghost" size="sm" onClick={() => router.push("/admin/products")} data-testid="button-back">
            <ArrowLeft className="h-4 w-4 mr-1" /> Back
          </Button>
          <h1 className="text-xl font-semibold tracking-tight" data-testid="text-page-title">
            {isEdit ? "Edit Product" : "New Product"}
          </h1>
        </div>

        <Form {...form}>
          <form 
            key={product?.id ?? "new"}
            onSubmit={form.handleSubmit(onSubmit)} 
            className="space-y-6"
          >

            {/* ━━━ 1. Basic Information ━━━ */}
            <div id="basic-information">
              <Section title="Basic Information" icon={Info}>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <FormField control={form.control} name="name" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Product Name</FormLabel>
                      <FormControl><Input placeholder="e.g. 5-Amino-1MQ 10mg" {...field} data-testid="input-name" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="slug" render={({ field }) => (
                    <FormItem>
                      <FormLabel>URL Slug</FormLabel>
                      <FormControl><Input placeholder="e.g. 5-amino-1mq-10mg" {...field} data-testid="input-slug" /></FormControl>
                      <FormDescription>Auto-generated from name</FormDescription>
                      <FormMessage />
                    </FormItem>
                  )} />
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                  <FormField control={form.control} name="category" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Category</FormLabel>
                      <Select onValueChange={field.onChange} defaultValue={field.value} key={field.value}>
                        <FormControl>
                          <SelectTrigger data-testid="select-category"><SelectValue placeholder="Select..." /></SelectTrigger>
                        </FormControl>
                        <SelectContent>
                          {CATEGORIES.map((c) => <SelectItem key={c} value={c}>{c}</SelectItem>)}
                        </SelectContent>
                      </Select>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="dosage" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Vial Dosage</FormLabel>
                      <FormControl><Input placeholder="e.g. 10mg" {...field} data-testid="input-dosage" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="price" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Price</FormLabel>
                      <FormControl><Input placeholder="e.g. $49.99" {...field} data-testid="input-price" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <FormField control={form.control} name="visible" render={({ field }) => (
                    <FormItem className="flex min-h-[74px] flex-row items-center justify-between rounded-md border p-4">
                      <div className="space-y-0.5">
                        <FormLabel>Visible</FormLabel>
                        <FormDescription>
                          Show this product in the public catalog.
                        </FormDescription>
                      </div>
                      <FormControl>
                        <Switch
                          checked={field.value}
                          onCheckedChange={field.onChange}
                          data-testid="switch-visible"
                        />
                      </FormControl>
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="imageUrl" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Image URL</FormLabel>
                      <FormControl><Input placeholder="https://..." {...field} data-testid="input-image-url" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                </div>
                <FormField control={form.control} name="description" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Short Description</FormLabel>
                    <FormControl><Textarea placeholder="Brief product description for catalog cards..." rows={3} {...field} data-testid="textarea-description" /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 2. Quickstart Highlights ━━━ */}
            <div id="quickstart-highlights">
              <Section title="Quickstart Highlights" icon={Atom}>
                <p className="text-xs text-muted-foreground -mt-2">
                  The "at a glance" box at the top of the protocol page.
                </p>
                <div className="space-y-4 mb-4">
                  <FormField control={form.control} name="quickstartParagraph" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Summary Paragraph</FormLabel>
                      <FormControl><Textarea placeholder="One big paragraph summarizing the protocol..." rows={4} {...field} data-testid="textarea-quickstart-paragraph" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <EditableList
                    label="Highlights (Bullet Points)"
                    description="Optionally add bullet points to emphasize key features."
                    items={normalizeStringList(form.watch("quickstartBullets"))}
                    onChange={(newItems) => form.setValue("quickstartBullets", JSON.stringify(newItems), { shouldValidate: true, shouldDirty: true })}
                    placeholder="e.g. Focus: Metabolic efficiency..."
                    testId="quickstart-bullet"
                  />
                </div>
                
                <p className="text-sm font-semibold mt-6 mb-2">Legacy Discrete Fields</p>
                <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
                  <FormField control={form.control} name="vialSize" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Vial Size</FormLabel>
                      <FormControl><Input placeholder="e.g. 10 mg" {...field} data-testid="input-vial-size" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="bacWaterAmount" render={({ field }) => (
                    <FormItem>
                      <FormLabel>BAC Water Amount</FormLabel>
                      <FormControl><Input placeholder="e.g. 2.0 mL" {...field} data-testid="input-bac-water" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="concentration" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Concentration</FormLabel>
                      <FormControl><Input placeholder="e.g. 5 mg/mL" {...field} data-testid="input-concentration" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                </div>
                <FormField control={form.control} name="typicalDoseRange" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Typical Dose Range</FormLabel>
                    <FormControl><Input placeholder="e.g. 2.5–5 mg once or twice daily" {...field} data-testid="input-dose-range" /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <FormField control={form.control} name="syringeUnitsNote" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Syringe Units Note</FormLabel>
                    <FormControl><Input placeholder="e.g. 1 unit = 0.01 mL = 50 mcg at this concentration" {...field} data-testid="input-syringe-note" /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <FormField control={form.control} name="storageQuickNote" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Storage Quick Note</FormLabel>
                    <FormControl><Input placeholder="e.g. Lyophilized: freeze at −20°C. After reconstitution: refrigerate 2–8°C, use within 25–30 days." {...field} data-testid="input-storage-quick" /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 3. Dosing & Reconstitution Guide ━━━ */}
            <div id="dosing---reconstitution">
              <Section title="Dosing & Reconstitution Guide" icon={BookOpen} isBlueHeader>
                <FormField control={form.control} name="administrationRoute" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Administration Route</FormLabel>
                    <FormControl><Input placeholder="e.g. Subcutaneous injection, once or twice daily" {...field} data-testid="input-admin-route" /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <DosingTablesEditor tables={dosingTables} onChange={setDosingTables} />
                <FormField control={form.control} name="concentrationMath" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Concentration Math Note</FormLabel>
                    <FormControl>
                      <Textarea placeholder="e.g. 10 mg ÷ 2.0 mL = 5 mg/mL. To find injection volume: desired dose ÷ concentration = mL to draw..." rows={3} {...field} data-testid="textarea-conc-math" />
                    </FormControl>
                    <FormDescription>Shown below the dosing table to help users calculate</FormDescription>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 4. Reconstitution Steps ━━━ */}
            <div id="reconstitution-steps">
              <Section title="Reconstitution Steps" icon={FlaskConical}>
                <EditableList
                  label="Steps"
                  description="Step-by-step instructions for reconstituting this peptide."
                  items={reconstitutionSteps}
                  onChange={setReconstitutionSteps}
                  placeholder="e.g. Draw 2.0 mL bacteriostatic water with a sterile syringe..."
                  testId="recon-step"
                />
              </Section>
            </div>

            {/* ━━━ 5. Supplies Needed ━━━ */}
            <div id="supplies-needed">
              <Section title="Supplies Needed" icon={ShoppingCart}>
                <EditableList
                  label="Supplies"
                  description="List all supplies the user needs for this protocol."
                  items={supplies}
                  onChange={setSupplies}
                  placeholder="e.g. Insulin syringes (U-100, 0.5 mL or 1 mL) — one per administration"
                  testId="supply"
                />
              </Section>
            </div>

            {/* ━━━ 6. Protocol Overview ━━━ */}
            <div id="protocol-overview">
              <Section title="Protocol Overview" icon={FileText}>
                <FormField control={form.control} name="protocolGoal" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Goal</FormLabel>
                    <FormControl><Input placeholder="e.g. NNMT Inhibitor — educational dosing reference for the 10 mg vial format" {...field} data-testid="input-protocol-goal" /></FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <FormField control={form.control} name="protocolSchedule" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Schedule</FormLabel>
                      <FormControl><Input placeholder="e.g. once or twice daily" {...field} data-testid="input-protocol-schedule" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="protocolDoseRange" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Dose Range</FormLabel>
                      <FormControl><Input placeholder="e.g. 2.5–5 mg" {...field} data-testid="input-protocol-range" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                </div>
                <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
                  <FormField control={form.control} name="protocolStartDose" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Starting Dose</FormLabel>
                      <FormControl><Input placeholder="e.g. 2.5 mg to assess tolerance" {...field} data-testid="input-protocol-start" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                  <FormField control={form.control} name="protocolTargetDose" render={({ field }) => (
                    <FormItem>
                      <FormLabel>Target Dose</FormLabel>
                      <FormControl><Input placeholder="e.g. 5 mg" {...field} data-testid="input-protocol-target" /></FormControl>
                      <FormMessage />
                    </FormItem>
                  )} />
                </div>
              </Section>
            </div>

            {/* ━━━ 7. Storage Instructions ━━━ */}
            <div id="storage-instructions">
              <Section title="Storage Instructions" icon={Snowflake}>
                <FormField control={form.control} name="storageLyophilized" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Lyophilized (Powder)</FormLabel>
                    <FormControl>
                      <Textarea placeholder="e.g. −20°C (−4°F) — Store in freezer, protected from light and moisture. Stable for up to 24 months." rows={3} {...field} data-testid="textarea-storage-lyoph" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
                <FormField control={form.control} name="storageReconstituted" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Reconstituted (Solution)</FormLabel>
                    <FormControl>
                      <Textarea placeholder="e.g. 2–8°C (36–46°F) — Refrigerate immediately after mixing. Use within 25–30 days." rows={3} {...field} data-testid="textarea-storage-recon" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 8. Important Notes ━━━ */}
            <div id="important-notes">
              <Section title="Important Notes" icon={MapPin}>
                <EditableList
                  label="Notes"
                  description="Safety reminders and practical tips shown in a highlighted box."
                  items={importantNotes}
                  onChange={setImportantNotes}
                  placeholder="e.g. Use a new sterile insulin syringe for each administration..."
                  testId="note"
                />
              </Section>
            </div>

            {/* ━━━ 9. How This Works ━━━ */}
            <div id="how-this-works">
              <Section title="How This Works" icon={Beaker}>
                <FormField control={form.control} name="mechanism" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Mechanism of Action</FormLabel>
                    <FormControl>
                      <Textarea placeholder="Explain how this peptide works at a biological level..." rows={5} {...field} data-testid="textarea-mechanism" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 10. Benefits & Side Effects ━━━ */}
            <div id="benefits---side-effects">
              <Section title="Benefits & Side Effects" icon={Scale}>
                <FormField control={form.control} name="benefits" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Potential Benefits</FormLabel>
                    <FormControl>
                      <Textarea placeholder="One benefit per line..." rows={5} {...field} data-testid="textarea-benefits" />
                    </FormControl>
                    <FormDescription>Enter one benefit per line</FormDescription>
                    <FormMessage />
                  </FormItem>
                )} />
                <FormField control={form.control} name="sideEffects" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Possible Side Effects</FormLabel>
                    <FormControl>
                      <Textarea placeholder="One side effect per line..." rows={5} {...field} data-testid="textarea-side-effects" />
                    </FormControl>
                    <FormDescription>Enter one side effect per line</FormDescription>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 11. Lifestyle Factors ━━━ */}
            <div id="lifestyle-factors">
              <Section title="Lifestyle Factors" icon={Activity}>
                <FormField control={form.control} name="lifestyleFactors" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Lifestyle Recommendations</FormLabel>
                    <FormControl>
                      <Textarea placeholder="Diet, exercise, and supplement recommendations to pair with this protocol..." rows={4} {...field} data-testid="textarea-lifestyle" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 12. Injection Technique ━━━ */}
            <div id="injection-technique">
              <Section title="Injection Technique" icon={Syringe}>
                <FormField control={form.control} name="injectionTechnique" render={({ field }) => (
                  <FormItem>
                    <FormLabel>Injection Instructions</FormLabel>
                    <FormControl>
                      <Textarea placeholder="Step-by-step injection guidance — sites, angle, technique, post-injection care..." rows={6} {...field} data-testid="textarea-injection" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )} />
              </Section>
            </div>

            {/* ━━━ 13. References ━━━ */}
            <div id="references">
              <Section title="References" icon={BookOpen}>
                <ReferencesEditor refs={references} onChange={setReferences} />
              </Section>
            </div>

            {/* ━━━ Submit ━━━ */}
            <div className="flex items-center gap-3 pt-2 pb-8">
              <Button type="submit" disabled={isPending} data-testid="button-submit">
                {isPending ? (
                  <Loader2 className="h-4 w-4 mr-1.5 animate-spin" />
                ) : (
                  <Save className="h-4 w-4 mr-1.5" />
                )}
                {isEdit ? "Save Changes" : "Create Product"}
              </Button>
              <Button type="button" variant="ghost" onClick={() => router.push("/admin/products")} data-testid="button-cancel">
                Cancel
              </Button>
            </div>
          </form>
        </Form>
      </div>
    </div>
  );
}
