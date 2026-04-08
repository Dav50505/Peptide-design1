import { useState, useMemo } from "react";
import { Link } from "wouter";
import { useQuery } from "@tanstack/react-query";
import { getQueryFn } from "@/lib/queryClient";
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

export default function ProtocolsPage() {
  const [search, setSearch] = useState("");
  const [activeFilter, setActiveFilter] = useState("all");

  const { data: apiProducts, isLoading } = useQuery<Product[]>({
    queryKey: ["/api/public/products"],
    queryFn: getQueryFn({ on401: "returnNull" }),
    retry: false,
  });

  // Use API data if available, otherwise fall back to static bundled data
  const products = apiProducts && apiProducts.length > 0 ? apiProducts : staticProducts;

  // Get unique categories
  const categories = useMemo(() => {
    const cats = [...new Set(products.map(p => p.category))].sort();
    return cats;
  }, [products]);

  // Filtered products
  const filtered = useMemo(() => {
    return products.filter(p => {
      const matchesFilter = activeFilter === "all" || p.category.toLowerCase() === activeFilter.toLowerCase();
      const matchesSearch = !search || p.name.toLowerCase().includes(search.toLowerCase());
      return matchesFilter && matchesSearch;
    });
  }, [products, activeFilter, search]);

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
              onChange={e => setSearch(e.target.value)}
              aria-label="Search protocols"
              data-testid="input-search"
            />
          </div>

          {/* Count */}
          <p style={{ textAlign: "center", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-4)" }}>
            Showing <strong data-testid="text-count">{filtered.length}</strong> of {products.length} protocols
          </p>

          {/* Category Filters */}
          <div className="pg-catalog-filter" role="group" aria-label="Filter by category">
            <button
              className={`pg-catalog-filter__btn${activeFilter === "all" ? " pg-catalog-filter__btn--active" : ""}`}
              onClick={() => setActiveFilter("all")}
              data-testid="filter-all"
            >
              All
            </button>
            {categories.map(cat => (
              <button
                key={cat}
                className={`pg-catalog-filter__btn${activeFilter === cat ? " pg-catalog-filter__btn--active" : ""}`}
                onClick={() => setActiveFilter(cat)}
                data-testid={`filter-${cat.toLowerCase().replace(/\s+/g, "-")}`}
              >
                {cat}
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
              {filtered.map(product => (
                <Link
                  key={product.id}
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
                  {product.category && product.category !== "single" && (
                    <span
                      style={{
                        marginLeft: "auto",
                        fontSize: "var(--pg-text-xs)",
                        fontWeight: 600,
                        padding: "2px 8px",
                        borderRadius: "var(--pg-radius-full)",
                        background: product.category === "blend" ? "#dbeafe" : "#f3e8ff",
                        color: product.category === "blend" ? "#1d4ed8" : "#7c3aed",
                        textTransform: "capitalize",
                        flexShrink: 0,
                      }}
                    >
                      {product.category}
                    </span>
                  )}
                </Link>
              ))}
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
