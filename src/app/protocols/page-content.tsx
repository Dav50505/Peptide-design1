"use client";

import { useState, useMemo, useEffect, useCallback } from "react";
import Link from "next/link";
import { useSearchParams, useRouter, usePathname } from "next/navigation";
import { useQuery } from "@tanstack/react-query";
import { type Product } from "@shared/schema";
import PublicLayout from "@/components/public-layout";
import { staticProducts } from "@/data/static-products";

const VialIcon = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true">
    <path d="M9 3v11a3 3 0 0 0 6 0V3"/>
    <rect x="7" y="1" width="10" height="3" rx="1"/>
    <line x1="9" y1="7" x2="15" y2="7"/>
  </svg>
);

// Map the 41+ specific categories into broad filter groups
const FILTER_GROUPS: Record<string, string[]> = {
  "growth-hormone": [
    "Growth Hormone Releasing Hormone Analog",
    "Growth Hormone Releasing Peptide",
    "Growth Hormone Fragment",
    "Growth Hormone Secretagogue",
    "Growth Factor",
  ],
  "weight-loss": [
    "GLP-1 Receptor Agonist",
    "Dual GIP/GLP-1 Agonist",
    "Dual GLP-1/Glucagon Agonist",
    "Triple Agonist",
    "Amylin Analog",
    "AMPK Activator",
    "NNMT Inhibitor",
    "ERRα Agonist",
  ],
  "repair-recovery": [
    "Tissue-Repair Peptide",
    "Tissue-Protective Peptide",
    "Copper Peptide",
    "Anti-Inflammatory Peptide",
    "Antimicrobial Peptide",
    "Immunomodulator",
  ],
  "cognitive-neuro": [
    "Neuropeptide",
    "Neuropeptide Hormone",
    "Neuropeptide Complex",
    "Neuroprotective Peptide",
    "Neurotrophic Peptide",
    "Anxiolytic Peptide",
    "Nootropic Peptide",
  ],
  "blends": ["Blend"],
  "stacks": ["Stack"],
  "anti-aging": [
    "Bioregulator Peptide",
    "Mitochondrial Peptide",
    "Mitochondria-Targeted Peptide",
    "Telomerase Activator",
    "Senolytic Peptide",
    "Antioxidant",
    "Coenzyme",
  ],
  "other": [
    "Melanocortin Agonist",
    "Gonadotropin",
    "GnRH Agonist",
    "Anti-Cancer Peptide",
    "Pro-Apoptotic Peptide",
    "Investigational Peptide",
    "Amino Acid Derivative",
  ],
};

const FILTER_LABELS: Record<string, string> = {
  "all": "All",
  "growth-hormone": "Growth Hormone",
  "weight-loss": "Weight Loss",
  "repair-recovery": "Repair & Recovery",
  "cognitive-neuro": "Cognitive & Neuro",
  "blends": "Blends",
  "stacks": "Stacks",
  "anti-aging": "Anti-Aging",
  "other": "Other",
};

const LEGACY_FILTER_GROUPS: Record<string, string[]> = {
  "blends-stacks": ["blends", "stacks"],
};

function getFilterGroup(category: string): string {
  for (const [group, cats] of Object.entries(FILTER_GROUPS)) {
    if (cats.some(c => c.toLowerCase() === category.toLowerCase())) {
      return group;
    }
  }
  return "other";
}

// Badge color by filter group
function getBadgeStyle(category: string): { background: string; color: string } {
  const group = getFilterGroup(category);
  const styles: Record<string, { background: string; color: string }> = {
    "growth-hormone": { background: "#dcfce7", color: "#166534" },
    "weight-loss": { background: "#fef3c7", color: "#92400e" },
    "repair-recovery": { background: "#dbeafe", color: "#1d4ed8" },
    "cognitive-neuro": { background: "#f3e8ff", color: "#7c3aed" },
    "blends": { background: "#e0e7ff", color: "#3730a3" },
    "stacks": { background: "#ccfbf1", color: "#0f766e" },
    "anti-aging": { background: "#fce7f3", color: "#9d174d" },
    "other": { background: "#f1f5f9", color: "#475569" },
  };
  return styles[group] || styles["other"];
}

export default function ProtocolsPage() {
  const searchParams = useSearchParams();
  const router = useRouter();
  const pathname = usePathname();

  const filterParam = searchParams?.get("filter") || "all";
  const qParam = searchParams?.get("q") || "";

  const [search, setSearch] = useState(qParam);
  const [activeFilter, setActiveFilter] = useState(filterParam);

  // Sync filter + search with URL params when they change (e.g. back/forward)
  useEffect(() => {
    setActiveFilter(filterParam);
  }, [filterParam]);

  useEffect(() => {
    setSearch(qParam);
  }, [qParam]);

  // Update the URL ?q= param when the user types, so back-navigation restores query
  const handleSearchChange = useCallback((value: string) => {
    setSearch(value);
    const params = new URLSearchParams(searchParams?.toString() ?? "");
    if (value) {
      params.set("q", value);
    } else {
      params.delete("q");
    }
    // Replace rather than push so back-button goes to the previous page, not each keystroke
    router.replace(`${pathname}?${params.toString()}`, { scroll: false });
  }, [searchParams, router, pathname]);

  const { data: apiProducts, isLoading } = useQuery<Product[]>({
    queryKey: ["/api/public/products"],
    retry: false,
  });

  // Use API data if available, otherwise fall back to static bundled data
  const products = apiProducts && apiProducts.length > 0 ? apiProducts : staticProducts;

  // Filtered products
  const filtered = useMemo(() => {
    const legacyGroups = LEGACY_FILTER_GROUPS[activeFilter];

    return products.filter(p => {
      const group = getFilterGroup(p.category);
      const matchesFilter = activeFilter === "all" || group === activeFilter || legacyGroups?.includes(group);
      const matchesSearch = !search || p.name.toLowerCase().includes(search.toLowerCase());
      return matchesFilter && matchesSearch;
    });
  }, [products, activeFilter, search]);

  // Count per group
  const groupCounts = useMemo(() => {
    const counts: Record<string, number> = {};
    for (const p of products) {
      const group = getFilterGroup(p.category);
      counts[group] = (counts[group] || 0) + 1;
    }
    return counts;
  }, [products]);

  const filterKeys = Object.keys(FILTER_LABELS);

  return (
    <PublicLayout>
      {/* Hero */}
      <section className="pg-hero" style={{ paddingBlock: "clamp(3rem, 6vw, 5rem)" }}>
        <div className="pg-container pg-container--narrow" style={{ textAlign: "center" }}>
          <div className="pg-hero__label">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true">
              <path d="M9 3H5a2 2 0 0 0-2 2v4m6-6h10a2 2 0 0 1 2 2v4M9 3v18m0 0h10a2 2 0 0 0 2-2v-4M9 21H5a2 2 0 0 1-2-2v-4m0 0h18"/>
            </svg>
            Complete Catalog
          </div>
          <h1 className="pg-hero__title" style={{ margin: "0 auto var(--pg-space-4)" }}>All Peptide Protocols</h1>
          <p className="pg-hero__subtitle" style={{ margin: "0 auto var(--pg-space-6)" }}>
            Browse our complete catalog of peptide dosage protocols. Each entry includes full reconstitution instructions, dosing schedules, and peer-reviewed references.
          </p>
        </div>
      </section>

      {/* Catalog Section */}
      <section className="pg-section" style={{ paddingTop: "var(--pg-space-8)" }}>
        <div className="pg-container">

          {/* Search */}
          <div className="pg-catalog-search">
            <svg
              className="pg-catalog-search__icon"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              aria-hidden="true"
            >
              <circle cx="11" cy="11" r="8"/>
              <line x1="21" y1="21" x2="16.65" y2="16.65"/>
            </svg>
            <input
              className="pg-catalog-search__input"
              type="search"
              placeholder="Search protocols..."
              value={search}
              onChange={e => handleSearchChange(e.target.value)}
              aria-label="Search protocols"
              data-testid="input-search"
            />
          </div>

          {/* Count */}
          <p style={{ textAlign: "center", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-4)" }}>
            Showing <strong data-testid="text-count">{filtered.length}</strong> of {products.length} protocols
          </p>

          {/* Simplified Category Filters */}
          <div className="pg-catalog-filter" role="group" aria-label="Filter by category">
            {filterKeys.map(key => (
              <button
                key={key}
                className={`pg-catalog-filter__btn${activeFilter === key ? " pg-catalog-filter__btn--active" : ""}`}
                onClick={() => setActiveFilter(key)}
                data-testid={`filter-${key}`}
              >
                {FILTER_LABELS[key]}
                {key !== "all" && groupCounts[key] ? (
                  <span style={{ marginLeft: 4, opacity: 0.6, fontSize: "0.85em" }}>
                    {groupCounts[key]}
                  </span>
                ) : null}
              </button>
            ))}
          </div>

          {/* Protocol Grid */}
          {isLoading ? (
            <div style={{ textAlign: "center", padding: "var(--pg-space-16)", color: "var(--pg-text-muted)" }}>
              Loading protocols...
            </div>
          ) : filtered.length === 0 ? (
            <div style={{ textAlign: "center", padding: "var(--pg-space-16)", color: "var(--pg-text-muted)" }}>
              <svg style={{ width: 48, height: 48, margin: "0 auto var(--pg-space-4)", color: "var(--pg-text-faint)" }} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.5">
                <circle cx="11" cy="11" r="8"/>
                <line x1="21" y1="21" x2="16.65" y2="16.65"/>
              </svg>
              <h3 style={{ fontSize: "var(--pg-text-lg)", marginBottom: "var(--pg-space-2)" }}>No protocols found</h3>
              <p>Try a different search term or select a different category filter.</p>
            </div>
          ) : (
            <div className="pg-protocol-grid">
              {filtered.map(product => {
                const badge = getBadgeStyle(product.category);
                return (
                  <div key={product.id} id={product.slug} style={{ scrollMarginTop: "6rem" }}>
                    <Link
                      href={`/protocols/${product.slug}`}
                      className="pg-protocol-card"
                      data-testid={`card-protocol-${product.id}`}
                    >
                      <div className="pg-protocol-card__icon">
                        <VialIcon />
                      </div>
                      <div className="pg-protocol-card__meta">
                        <span className="pg-protocol-card__name">{product.name}</span>
                        <span className="pg-protocol-card__vial">{product.dosage}</span>
                      </div>
                      <span
                        style={{
                          marginLeft: "auto",
                          fontSize: "var(--pg-text-xs)",
                          fontWeight: 600,
                          padding: "2px 8px",
                          borderRadius: "var(--pg-radius-full)",
                          background: badge.background,
                          color: badge.color,
                          textTransform: "capitalize",
                          flexShrink: 0,
                          whiteSpace: "nowrap",
                        }}
                      >
                        {FILTER_LABELS[getFilterGroup(product.category)] || product.category}
                      </span>
                    </Link>
                  </div>
                );
              })}
            </div>
          )}

          {/* CTA Banner */}
          {!isLoading && filtered.length > 0 && (
            <div style={{
              marginTop: "var(--pg-space-16)",
              background: "var(--pg-primary-subtle)",
              border: "1px solid var(--pg-primary-highlight)",
              borderRadius: "var(--pg-radius-xl)",
              padding: "var(--pg-space-10) var(--pg-space-6)",
              textAlign: "center",
            }}>
              <h2 style={{ fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-xl)", fontWeight: 700, color: "var(--pg-text)", marginBottom: "var(--pg-space-3)" }}>
                Calculate Your Exact Injection Volume
              </h2>
              <p style={{ color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-6)", maxWidth: 480, marginInline: "auto" }}>
                Use the free reconstitution calculator to determine precise syringe units and total doses for any peptide vial size.
              </p>
              <Link href="/calculator" className="pg-btn pg-btn--primary" data-testid="link-calculator-cta">
                Open Calculator
              </Link>
            </div>
          )}
        </div>
      </section>
    </PublicLayout>
  );
}
