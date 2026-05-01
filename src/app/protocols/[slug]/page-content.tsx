"use client";

import { useState, useEffect, useRef } from "react";
import Link from "next/link";
import { useParams } from "next/navigation";
import { useQuery } from "@tanstack/react-query";
import { apiRequest } from "@/lib/queryClient";
import { type Product } from "@shared/schema";
import PublicLayout from "@/components/public-layout";
import { getStaticProductBySlug } from "@/data/static-products";
import { Atom, BookOpen, FlaskConical, ShoppingCart, FileText, Snowflake, MapPin, Beaker, Scale, Activity, Syringe, Info, ListTree } from "lucide-react";

function safeParseJSON<T>(value: string | null | undefined, fallback: T): T {
  if (!value) return fallback;
  try {
    return JSON.parse(value) as T;
  } catch {
    return fallback;
  }
}

interface DosingPhase {
  [key: string]: string | undefined;
  phase?: string;
  week?: string;
  dose?: string;
  per_injection?: string;
  volume?: string;
  units?: string;
  notes?: string;
  weekly_total?: string;
  vials?: string;
  frequency?: string;
}

interface DosingColumn {
  key: string;
  label: string;
}

interface DosingTable {
  title: string;
  columns?: DosingColumn[];
  phases: DosingPhase[];
}

interface Reference {
  title: string;
  description?: string;
  url?: string;
}

type ListItem = string | Reference;

function parseDosingData(value: string | null | undefined): {
  tables: DosingTable[];
  usesNamedTables: boolean;
} {
  if (!value) return { tables: [], usesNamedTables: false };

  try {
    const parsed = JSON.parse(value) as unknown;

    if (Array.isArray(parsed)) {
      return {
        tables: [{ title: "Dosing Schedule", phases: parsed as DosingPhase[] }],
        usesNamedTables: false,
      };
    }

    if (typeof parsed === "object" && parsed !== null) {
      const maybeTables = (parsed as Record<string, unknown>).tables;
      if (Array.isArray(maybeTables)) {
        return {
          tables: maybeTables
            .map((item, index) => {
              const row = typeof item === "object" && item !== null
                ? (item as Record<string, unknown>)
                : {};
              const phases = Array.isArray(row.phases)
                ? (row.phases as DosingPhase[])
                : [];
              const columns = Array.isArray(row.columns)
                ? row.columns.reduce<DosingColumn[]>((acc, item) => {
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
                          : key,
                    });
                    return acc;
                  }, [])
                : undefined;

              return {
                title:
                  typeof row.title === "string" && row.title.trim()
                    ? row.title
                    : `Dosing Table ${index + 1}`,
                columns,
                phases,
              };
            })
            .filter((table) => table.phases.length > 0),
          usesNamedTables: true,
        };
      }
    }
  } catch {
    return { tables: [], usesNamedTables: false };
  }

  return { tables: [], usesNamedTables: false };
}

export default function ProtocolDetailPage() {
  const params = useParams();
  const slug = params?.slug as string;
  const [activeSection, setActiveSection] = useState("");
  const contentRef = useRef<HTMLDivElement>(null);

  const { data: apiProduct, isLoading: apiLoading, isFetched } = useQuery<Product>({
    queryKey: ["/api/public/products", slug],
    queryFn: async () => {
      const res = await apiRequest("GET", `/api/public/products/${slug}`);
      return res.json();
    },
    enabled: !!slug,
    retry: false,
  });

  // Only fall back to static data after the API call has settled (not while loading)
  // This prevents the flash of stale static content during the API fetch.
  const staticProduct = slug ? getStaticProductBySlug(slug) : undefined;
  const product = apiProduct || (isFetched ? staticProduct : undefined);
  const isLoading = apiLoading;

  // TOC scroll spy
  useEffect(() => {
    const sections = contentRef.current?.querySelectorAll("section[id]");
    if (!sections) return;
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach(entry => {
          if (entry.isIntersecting) {
            setActiveSection(entry.target.id);
          }
        });
      },
      { rootMargin: "-20% 0px -70% 0px" }
    );
    sections.forEach(s => observer.observe(s));
    return () => observer.disconnect();
  }, [product]);

  if (isLoading) {
    return (
      <PublicLayout>
        <div style={{ padding: "var(--pg-space-16)", textAlign: "center", color: "var(--pg-text-muted)" }}>
          Loading protocol...
        </div>
      </PublicLayout>
    );
  }

  if (!product) {
    return (
      <PublicLayout>
        <div style={{ padding: "var(--pg-space-16)", textAlign: "center" }}>
          <h1 style={{ fontSize: "var(--pg-text-2xl)", marginBottom: "var(--pg-space-4)" }}>Protocol Not Found</h1>
          <p style={{ color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-6)" }}>
            This protocol doesn't exist or may have been removed.
          </p>
          <Link href="/protocols" className="pg-btn pg-btn--primary">Browse All Protocols</Link>
        </div>
      </PublicLayout>
    );
  }

  const dosingData = parseDosingData(product.dosingPhases);
  const dosingTables = dosingData.tables;
  const usesNamedDosingTables = dosingData.usesNamedTables;
  const dosingPhases = dosingTables.flatMap((table) => table.phases);
  const showDosingVolume = slug?.includes("tirzepatide") || slug?.includes("mazdutide") || slug?.includes("cagrilintide") || slug?.includes("retatrutide") || slug?.includes("selank") || slug?.includes("semax") || slug?.includes("semaglutide") || slug?.includes("survodutide") || slug?.includes("sermorelin") || slug?.includes("slu-pp-332") || slug?.includes("ss-31") || slug?.includes("tb-500") || slug?.includes("tesamorelin") || slug?.includes("testagen") || slug?.includes("bpc-157") || slug?.includes("ghk-cu-50mg") || slug?.includes("cjc-1295-dac") || slug?.includes("cjc-1295-no-dac") || slug?.includes("cjc-1295-ghrp-2") || slug?.includes("gonadorelin") || slug?.includes("hmg") || slug?.includes("ipamorelin") || slug === "kisspeptin-10mg" || slug === "ll-37-5mg" || slug?.includes("thymosin-alpha-1") || slug?.includes("tri-heal");
  
  const isWeekly = 
    (slug?.includes("tirzepatide") || 
    slug?.includes("cagrilintide") || 
    slug?.includes("mazdutide") || 
    slug?.includes("semaglutide") || 
    slug?.includes("survodutide") || 
    product.administrationRoute?.toLowerCase().includes("weekly") ||
    product.protocolSchedule?.toLowerCase().includes("weekly") ||
    (dosingPhases.length > 0 && dosingPhases.some(p => p.week !== undefined || p.phase?.toLowerCase().includes("week")))) &&
    !product.administrationRoute?.toLowerCase().includes("daily");
  
  const isDaily = !isWeekly;
  const reconstitutionSteps = safeParseJSON<ListItem[]>(product.reconstitutionSteps, []);
  const supplies = safeParseJSON<ListItem[]>(product.supplies, []);
  const importantNotes = safeParseJSON<ListItem[]>(product.importantNotes, []);
  const benefits = safeParseJSON<ListItem[]>(product.benefits, []);
  const sideEffects = safeParseJSON<ListItem[]>(product.sideEffects, []);
  const references = safeParseJSON<ListItem[]>(product.references, []);
  const quickstartBullets = safeParseJSON<string[]>(product.quickstartBullets, []);

  const DoseTable = ({ phases, prefix = "" }: { phases: DosingPhase[], prefix?: string }) => {
    if (phases.length === 0) return null;
    return (
      <table className="pg-dose-table">
        <thead>
          <tr>
            {phases[0]?.phase !== undefined && <th>{slug?.includes('hmg') ? "WEEK/PHASE" : (product.slug?.includes('kpv') ? "PHASE" : "Phase")}</th>}
            {phases[0]?.week !== undefined && <th>Week</th>}
            <th>{slug?.includes('gonadorelin') ? "Dose per Injection (mcg)" : (slug?.includes('hmg') ? "DOSE PER INJECTION" : (product.slug?.includes('kpv') ? "DAILY DOSE (MCG)" : (product.slug?.includes('mots-c') ? "Daily Dose (mcg)" : (isWeekly ? "Weekly Dose" : "Daily Dose"))))}</th>
            {phases[0]?.per_injection !== undefined && <th>{isWeekly ? "WEEKLY DOSE (MCG)" : "PER-INJECTION DOSE (MCG)"}</th>}
            {phases[0]?.units !== undefined && (
              <th>{product.slug?.includes('gonadorelin') ? "Units (mL)" : (product.slug?.includes('mots-c') ? "Units (per injection) (mL)" : (product.slug === 'testagen-20mg' ? "UNITS (PER INJECTION) (ML) (20 MG)" : ((product.slug?.includes('tirzepatide') || product.slug?.includes('mazdutide') || product.slug === 'oxytocin-10mg' || product.slug === 'oxytocin-5mg' || product.slug === 'pe-22-28-10mg' || product.slug?.includes('retatrutide') || product.slug?.includes('semaglutide') || product.slug?.includes('survodutide') || product.slug === 'prostamax-20mg' || product.slug === 'pt-141-10mg' || product.slug === 'selank-10mg' || product.slug === 'selank-5mg' || product.slug === 'semax-5mg' || product.slug?.includes('sermorelin') || product.slug?.includes('ss-31') || product.slug?.includes('tb-500') || product.slug?.includes('testagen') || product.slug?.includes('cagrilintide') || product.slug?.includes('vilon') || product.slug === 'cerebrolysin-60mg' || product.slug === 'ghk-cu-50mg' || product.slug?.includes('cjc-1295-dac') || product.slug?.includes('cjc-1295-ghrp-2') || product.slug?.includes('ipamorelin') || product.slug === 'kisspeptin-10mg' || product.slug?.includes('kpv') || product.slug === 'll-37-5mg' || product.slug?.includes('thymosin-alpha-1')) ? "UNITS (PER INJECTION) (ML)" : "Syringe Units (U-100)")))}</th>
            )}
            {phases[0]?.weekly_total !== undefined && (
              <th>
                {product.slug?.includes('cjc-1295-dac') ? "WEEKLY TOTAL" : "Weekly Total"}
              </th>
            )}
            {phases[0]?.notes !== undefined && <th>Notes</th>}
            {showDosingVolume && phases[0]?.volume !== undefined && (
              <th>{product.slug?.includes('gonadorelin') ? "UNITS (ML)" : (product.slug?.includes('hmg') ? "VOLUME PER INJECTION" : (product.slug === 'testagen-20mg' ? "UNITS (PER INJECTION) (ML) (20 MG)" : ((product.slug?.includes('tirzepatide') || product.slug?.includes('retatrutide') || product.slug?.includes('semaglutide') || product.slug?.includes('survodutide') || product.slug === 'prostamax-20mg' || product.slug === 'pt-141-10mg' || product.slug === 'selank-5mg' || product.slug === 'semax-5mg' || product.slug?.includes('sermorelin') || product.slug?.includes('slu-pp-332') || product.slug?.includes('ss-31') || product.slug?.includes('tb-500') || product.slug?.includes('tesamorelin') || product.slug?.includes('testagen') || product.slug?.includes('cagrilintide') || product.slug?.includes('vilon') || product.slug?.includes('bpc-157') || product.slug?.includes('cjc-1295-ghrp-2') || product.slug === 'cerebrolysin-60mg' || product.slug === 'ghk-cu-50mg' || product.slug?.includes('cjc-1295-no-dac') || product.slug?.includes('ipamorelin') || product.slug === 'kisspeptin-10mg' || product.slug?.includes('kpv') || product.slug === 'll-37-5mg' || product.slug?.includes('thymosin-alpha-1')) ? "UNITS (PER INJECTION) (ML)" : "Volume (mL)")))}</th>
            )}
            {phases[0]?.vials !== undefined && <th>VIALS NEEDED</th>}
          </tr>
        </thead>
        <tbody>
          {phases.map((phase, i) => (
            <tr key={i}>
              {phase.phase !== undefined && <td><strong>{prefix ? phase.phase.replace(prefix, "") : phase.phase}</strong></td>}
              {phase.week !== undefined && <td><strong>{phase.week}</strong></td>}
              <td>{phase.dose}</td>
              {phase.per_injection !== undefined && <td>{phase.per_injection}</td>}
              {phase.units !== undefined && <td>{phase.units}</td>}
              {phase.weekly_total !== undefined && <td>{phase.weekly_total}</td>}
              {phase.notes !== undefined && <td>{phase.notes}</td>}
              {showDosingVolume && phase.volume !== undefined && <td>{phase.volume}</td>}
              {phase.vials !== undefined && <td>{phase.vials}</td>}
            </tr>
          ))}
        </tbody>
      </table>
    );
  };

  const ConfiguredDoseTable = ({ table }: { table: DosingTable }) => {
    if (table.phases.length === 0 || !table.columns || table.columns.length === 0) return null;

    return (
      <table className="pg-dose-table">
        <thead>
          <tr>
            {table.columns.map((column) => (
              <th key={column.key}>{column.label}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {table.phases.map((phase, rowIndex) => (
            <tr key={rowIndex}>
              {table.columns?.map((column, columnIndex) => (
                <td key={column.key}>
                  {columnIndex === 0 ? <strong>{phase[column.key]}</strong> : phase[column.key]}
                </td>
              ))}
            </tr>
          ))}
        </tbody>
      </table>
    );
  };

  const tocItems = [
    { id: "quick-reference", label: "Quick Reference" },
    { id: "dosing-schedule", label: "Dosing & Reconstitution" },
    ...(product.slug === 'ghk-cu-50mg' ? [{ id: "alternative-protocol", label: "Alternative Protocol" }] : []),
    { id: "reconstitution", label: "Reconstitution Steps" },
    { id: "supplies", label: "Supplies Needed" },
    { id: "protocol-overview", label: "Protocol Overview" },
    { id: "storage", label: "Storage Instructions" },
    { id: "important-notes", label: "Important Notes" },
    { id: "research-protocol", label: "Detailed Protocol" },
    { id: "how-it-works", label: "How It Works" },
    { id: "benefits-risks", label: "Benefits & Side Effects" },
    { id: "lifestyle", label: "Lifestyle Factors" },
    { id: "injection-technique", label: "Injection Technique" },
    { id: "references", label: "References" },
  ].filter(item => {
    // Only show sections that have data
    if (item.id === "quick-reference") return true;
    if (item.id === "dosing-schedule") return dosingPhases.length > 0 || product.administrationRoute || product.concentrationMath;
    if (item.id === "reconstitution") return reconstitutionSteps.length > 0;
    if (item.id === "supplies") return supplies.length > 0;
    if (item.id === "protocol-overview") return product.protocolGoal || product.protocolSchedule;
    if (item.id === "storage") return product.storageLyophilized || product.storageReconstituted;
    if (item.id === "important-notes") return importantNotes.length > 0;
    if (item.id === "research-protocol") return !!product.protocol;
    if (item.id === "how-it-works") return !!product.mechanism;
    if (item.id === "benefits-risks") return benefits.length > 0 || sideEffects.length > 0;
    if (item.id === "lifestyle") return !!product.lifestyleFactors;
    if (item.id === "injection-technique") return !!product.injectionTechnique;
    if (item.id === "references") return references.length > 0;
    return false;
  });

  function scrollToSection(id: string) {
    const el = document.getElementById(id);
    if (el) {
      el.scrollIntoView({ behavior: "smooth", block: "start" });
    }
  }

  return (
    <PublicLayout>
      {/* Protocol Hero */}
      <section className="pg-protocol-hero">
        <div className="pg-container">
          <div className="pg-protocol-hero__breadcrumb">
            <Link href="/">Home</Link>
            <span>/</span>
            <Link href="/protocols">Protocols</Link>
            <span>/</span>
            <span>{product.name}</span>
          </div>
          <h1 className="pg-protocol-hero__title" data-testid="text-protocol-title">{product.name} Dosage Protocol</h1>
          <p className="pg-protocol-hero__desc">
            {product.description || `Complete reconstitution guide and dosing schedule for ${product.name}.`}
          </p>
        </div>
      </section>

      {/* Protocol Layout */}
      <div className="pg-container">
        <div className="pg-protocol-layout">

          {/* Sticky TOC Sidebar */}
          <aside className="pg-toc" id="toc" aria-label="Table of contents">
            <div className="pg-toc__title-wrapper">
              <ListTree className="pg-toc__icon" />
              <p className="pg-toc__title">Table of Contents</p>
            </div>
            <ul className="pg-toc__list" role="list">
              {tocItems.map(item => (
                <li key={item.id}>
                  <button
                    className={`pg-toc__link${activeSection === item.id ? " pg-toc__link--active" : ""}`}
                    onClick={() => scrollToSection(item.id)}
                    style={{ background: "none", border: "none", cursor: "pointer", textAlign: "left", width: "100%" }}
                  >
                    {item.label}
                  </button>
                </li>
              ))}
            </ul>
          </aside>

          {/* Main Content */}
          <main className="pg-protocol-content" id="protocol-main" ref={contentRef}>

            {/* 1. Quickstart Highlights Box */}
            <section id="quick-reference" className="pg-protocol-section">
              <h2><Atom className="pg-section-icon" /> Quickstart Highlights</h2>
              <div className="pg-quickstart">
                <p className="pg-quickstart__title">{product.name} — At a Glance</p>

                {product.quickstartParagraph && (
                  <p className="pg-quickstart__desc" style={{ marginBottom: "1rem" }}>{product.quickstartParagraph}</p>
                )}
                
                {quickstartBullets.length > 0 && (
                  <ul className="pg-quickstart__list pg-quickstart__list--bullets" style={{ listStyleType: "disc", paddingLeft: "1.5rem", marginBottom: "1rem" }}>
                    {quickstartBullets.map((bullet, i) => (
                      <li key={i} style={{ marginBottom: "0.5rem" }} dangerouslySetInnerHTML={{ __html: bullet }} />
                    ))}
                  </ul>
                )}

                {/* Legacy Fields Fallback */}
                {(!product.quickstartParagraph && quickstartBullets.length === 0) && (
                  <ul className="pg-quickstart__list">
                    {product.vialSize && (
                      <li className="pg-quickstart__item">
                        <span className="pg-quickstart__label">Vial Size</span>
                        <span><strong>{product.vialSize}</strong></span>
                      </li>
                    )}
                    {product.bacWaterAmount && (
                      <li className="pg-quickstart__item">
                        <span className="pg-quickstart__label">Reconstitute</span>
                        <span>Add <strong>{product.bacWaterAmount}</strong> bacteriostatic water</span>
                      </li>
                    )}
                    {product.concentration && (
                      <li className="pg-quickstart__item">
                        <span className="pg-quickstart__label">Concentration</span>
                        <span><strong>{product.concentration}</strong></span>
                      </li>
                    )}
                    {product.typicalDoseRange && (
                      <li className="pg-quickstart__item">
                        <span className="pg-quickstart__label">Typical Range</span>
                        <span><strong>{product.typicalDoseRange}</strong></span>
                      </li>
                    )}
                    {product.syringeUnitsNote && (
                      <li className="pg-quickstart__item">
                        <span className="pg-quickstart__label">Syringe Units</span>
                        <span>{product.syringeUnitsNote}</span>
                      </li>
                    )}
                    {product.storageQuickNote && (
                      <li className="pg-quickstart__item">
                        <span className="pg-quickstart__label">Storage</span>
                        <span>{product.storageQuickNote}</span>
                      </li>
                    )}
                  </ul>
                )}
              </div>
            </section>

            {/* 2. Dosing & Reconstitution Guide */}
            {(dosingPhases.length > 0 || product.administrationRoute || product.concentrationMath) && (
              <section id="dosing-schedule" className="pg-protocol-section pg-protocol-section--blue-header">
                <div className="pg-protocol-section__header-blue">
                  <h2><BookOpen className="pg-section-icon" /> Dosing &amp; Reconstitution Guide</h2>
                  <p>
                    {product.slug === 'hcg-5000-iu' 
                      ? "Subcutaneous, 3× weekly (Mon/Wed/Fri)" 
                      : (product.slug.includes("tirzepatide") || product.slug.includes("mazdutide") || product.slug.includes("cagrilintide") || product.slug.includes("semaglutide") || product.slug.includes("survodutide")
                        ? "Subcutaneous, once weekly"
                      : (product.slug.includes("mots-c") || product.slug.includes("tri-heal") ? "Subcutaneous, once daily" : "Subcutaneous, once or twice daily"))
                    }
                  </p>
                </div>

                {product.administrationRoute && (
                  <p><strong>Administration Route:</strong> {product.administrationRoute}</p>
                )}


                {product.slug === 'retatrutide-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (1.0 mL = 10.0 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Retatrutide is a potent triple agonist requiring gradual titration over 12–48 weeks to optimize weight-loss efficacy and minimize gastrointestinal side effects. Standard reconstitution uses 1.0 mL bacteriostatic water for precise 100 mcg per unit measurements.</p>
                    </div>
                  </>
                )}
                {product.slug === 'retatrutide-20mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (2.0 mL = 10.0 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Retatrutide 20mg vials provide an efficient bridge for mid-to-high titration protocols. Standard reconstitution uses 2.0 mL bacteriostatic water for precise 10.0 mg/mL concentration (100 mcg per unit).</p>
                    </div>
                  </>
                )}
                {product.slug === 'retatrutide-30mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = 10.0 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Retatrutide 30mg vials offer efficient supply for complete protocols. Standard reconstitution uses 3.0 mL bacteriostatic water for precise 10.0 mg/mL concentration (100 mcg per unit).</p>
                    </div>
                  </>
                )}
                {product.slug === 'retatrutide-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (1.0 mL = 5.0 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Retatrutide is a potent triple agonist requiring gradual titration over 12–48 weeks to optimize weight-loss efficacy and minimize gastrointestinal side effects. Standard reconstitution uses 1.0 mL bacteriostatic water for precise 50 mcg per unit measurements.</p>
                    </div>
                  </>
                )}
                {product.slug === 'melanotan-ii-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously during loading. This 8+ week protocol uses 3.0 mL reconstitution to ensure precise measurement of microgram doses on standard insulin syringes. Gradual titration is critical to minimize nausea and facial flushing.</p>
                    </div>
                  </>
                )}
                {product.slug === 'pt-141-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This 16-week protocol uses a 3.0 mL dilution to ensure precise measurement of microgram doses on standard insulin syringes. Gradual titration is recommended to assess individual response and minimize potential side effects.</p>
                    </div>
                  </>
                )}
                {product.slug === 'selank-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This educational protocol presents a once-daily subcutaneous approach using practical 3.0 mL dilution (~3.33 mg/mL) for accurate insulin-syringe measurements of 300–500 mcg doses.</p>
                    </div>
                  </>
                )}
                {product.slug === 'selank-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~1.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This educational protocol presents a once‑daily subcutaneous approach using practical 3.0 mL dilution (~1.67 mg/mL) for accurate insulin‑syringe measurements of 300–500 mcg doses.</p>
                    </div>
                  </>
                )}
                {product.slug === 'semax-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~1.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This educational protocol presents a once‑daily subcutaneous approach using practical 3.0 mL dilution (~1.67 mg/mL) for accurate insulin‑syringe measurements of 200–500 mcg doses.</p>
                    </div>
                  </>
                )}
                {product.slug === 'semaglutide-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Semaglutide 10mg requires precise 3.0 mL reconstitution for standard insulin syringe measurements. Titrate gradually every 4 weeks to optimize weight loss results and minimize gastrointestinal effects.</p>
                    </div>
                  </>
                )}
                {product.slug === 'semaglutide-20mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~6.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Semaglutide 20mg requires precise 3.0 mL reconstitution for standard insulin syringe measurements. Titrate gradually every 4 weeks to optimize weight loss results and minimize gastrointestinal effects.</p>
                    </div>
                  </>
                )}
                {product.slug === 'semaglutide-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (2.0 mL = 2.5 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Semaglutide 5mg requires 2.0 mL reconstitution for standard insulin syringe measurements. Titrate gradually every 4 weeks to optimize weight loss results and minimize gastrointestinal effects.</p>
                    </div>
                  </>
                )}
                {product.slug === 'survodutide-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (2.0 mL = 5.0 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. Survodutide (BI 456906) is a dual GLP‑1/glucagon agonist. This 12+ week titration protocol uses a 2.0 mL dilution (5.0 mg/mL) for precise 50 mcg per unit measurements. Titrate gradually to maximize metabolic benefits and improve gastrointestinal tolerability.</p>
                    </div>
                  </>
                )}
                {product.slug?.includes('mots-c') && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration ({product.bacWaterAmount} = {product.concentration})</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This 8+ week daily titration uses a {product.bacWaterAmount} dilution to ensure precise measurement of small milligram doses on standard insulin syringes while maintaining steady mitochondrial signaling.</p>
                    </div>
                  </>
                )}
                {product.slug === 'mgf-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~1.67 mg/mL)</h3>
                    <div className="pg-note-box" style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', marginBottom: 'var(--pg-space-6)' }}>
                       <p className="pg-note-box__title" style={{ color: 'var(--pg-primary)' }}>DOSAGE GUIDE: EXTRA EMPHASIS</p>
                       <p style={{ fontWeight: 600 }}>MGF research highlights the importance of the MECHANICAL window. For optimal results in satellite cell signaling, administration should occur immediately (within 30–60 minutes) following resistance training or mechanical loading of the target tissue.</p>
                    </div>
                  </>
                )}
                {product.slug === '5-amino-1mq-50mg' && (
                  <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Subcutaneous Protocol (2.0 mL = 25.0 mg/mL)</h3>
                )}
                {product.slug === 'bpc-157-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)</h3>
                    <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginBottom: '1rem' }}>Route: Subcutaneous | Frequency: Once daily</p>
                  </>
                )}
                {product.slug === 'cagrilintide-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)</h3>
                    <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginBottom: '1rem' }}>Route: Subcutaneous injection. Frequency: Once weekly on a consistent day.</p>
                  </>
                )}
                {product.slug === 'cjc-1295-dac-2mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Weekly Approach (1.0 mL = 2.0 mg/mL)</h3>
                    <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginBottom: '1rem' }}>Route: Subcutaneous | Frequency: Once weekly</p>
                  </>
                )}
                {product.slug === 'cjc-1295-ghrp-2-10mg-blend' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Advanced Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once or twice daily subcutaneously. This 10 mg blend leverages the synergistic GH-releasing effects of CJC-1295 (GHRH analog) and GHRP-2 (ghrelin-mimetic). Reconstitution with 3.0 mL ensures accurate dosing of both the Standard (once-daily) and Advanced (twice-daily) protocols.</p>
                    </div>
                  </>
                )}
                {product.slug === 'cjc-1295-no-dac-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously (typically evening or upon waking). This 8+ week protocol uses a 3.0 mL dilution (~1.67 mg/mL) to ensure precise measurement of 100–300 mcg doses on standard insulin syringes.</p>
                    </div>
                  </>
                )}
                {product.slug === 'ghrp-6-2mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard 3x Daily Approach (3.0 mL = ~0.67 mg/mL)</h3>
                    <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginBottom: '1rem' }}>Route: Subcutaneous | Frequency: 3x per day (Morning, Midday, Bedtime)</p>
                  </>
                )}
                {product.slug === 'hcg-5000-iu' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard &amp; High-Dose Protocols (2.0 mL = 2,500 IU/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Schedule: Inject 3 times weekly subcutaneously (e.g., Monday/Wednesday/Friday). This yields a total weekly dose of 1,500 IU (Standard) or up to 6,000 IU (High-Dose).</p>
                    </div>
                  </>
                )}
                {product.slug === 'igf-1-lr3-1mg' && (
                  <>
                    <div style={{ background: 'var(--pg-amber-subtle)', borderLeft: '4px solid var(--pg-amber)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 700, color: 'var(--pg-text-primary)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                        <span style={{ fontSize: '1.2rem' }}>⚠️</span> HYPOGLYCEMIA ALERT
                      </p>
                      <p style={{ margin: '0.5rem 0 0 0', fontSize: '0.95rem' }}>
                        IGF-1 LR3 significantly increases glucose disposal. <strong>Always administer with food</strong> (preferably post-workout with carbohydrate/protein meal) and have fast-acting carbohydrates (glucose tablets/juice) immediately available.
                      </p>
                    </div>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Gradual Approach (3.0 mL = ~0.333 mg/mL)</h3>
                    <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginBottom: '1rem' }}>Route: Subcutaneous | Frequency: Once daily</p>
                  </>
                )}
                {product.slug === 'livagen-20mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration Approach (3.0 mL = ~6.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This 12-week protocol uses gradual titration to assess individual sensitivity to epigenetic signaling bioregulators.</p>
                    </div>
                  </>
                )}
                {product.slug === 'll-37-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)</h3>
                    <div className="pg-note-box" style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', marginBottom: 'var(--pg-space-6)' }}>
                       <p className="pg-note-box__title" style={{ color: 'var(--pg-primary)' }}>DOSAGE GUIDE: EXTRA EMPHASIS</p>
                       <p style={{ fontWeight: 600 }}>Adhere strictly to the reconstitution volume of 3.0 mL to ensure the unit measurements remain accurate for the 50 µg starting dose.</p>
                    </div>
                  </>
                )}
                {product.slug === 'nad-500mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = 166.7 mg/mL)</h3>
                    <div className="pg-note-box" style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', marginBottom: 'var(--pg-space-6)' }}>
                       <p className="pg-note-box__title" style={{ color: 'var(--pg-primary)' }}>DOSAGE GUIDE: TITRATION & CONCENTRATION</p>
                       <p style={{ fontWeight: 600 }}>Frequency: Once Daily Subcutaneous Injection. This 16-week protocol uses a standardized 3.0 mL dilution (166.7 mg/mL) to ensure precise measurement of milligram doses on a U-100 syringe while employing gradual titration for improved cellular adaptation and tolerability.</p>
                    </div>
                  </>
                )}
                {product.slug === 'oxytocin-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This 12-week protocol uses a 3.0 mL dilution to ensure precise measurement of microgram doses on standard insulin syringes. Gradual titration is recommended to assess social and physiological response.</p>
                    </div>
                  </>
                )}
                {product.slug === 'pnc-27-30mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = 10 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This protocol uses a 3.0 mL dilution (10 mg/mL) to ensure precise measurement of small microgram doses (100–500 mcg) on standard insulin syringes. Gradual titration is recommended to assess individual cellular response.</p>
                    </div>
                  </>
                )}
                {product.slug === 'pe-22-28-10mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This 12–16 week protocol uses a 3.0 mL dilution for precise measurement of low microgram doses (~33.3 µg per unit) on standard insulin syringes.</p>
                    </div>
                  </>
                )}
                {product.slug === 'slu-pp-332-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Murine-Equivalent Protocol (3.0 mL = ~1.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-amber-subtle)', borderLeft: '4px solid var(--pg-amber)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 700, color: 'var(--pg-text-primary)', display: 'flex', alignItems: 'center', gap: '0.5rem' }}>
                        <span style={{ fontSize: '1.2rem' }}>⚠️</span> PRECLINICAL RESEARCH COMPOUND
                      </p>
                      <p style={{ margin: '0.5rem 0 0 0', fontSize: '0.95rem' }}>
                        SLU-PP-332 has <strong>no human safety data</strong> as of November 2025. This educational protocol is extrapolated from published murine studies using intraperitoneal administration. No reputable sources support once-daily subcutaneous use for this compound.
                      </p>
                    </div>
                  </>
                )}
                {product.slug === 'prostamax-20mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (2.0 mL = 10 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily intramuscularly. This educational protocol uses a practical 2.0 mL dilution (10 mg/mL) for clear insulin‑syringe measurements. Titrate gradually to support prostate tissue health through bioregulatory signaling.</p>
                    </div>
                  </>
                )}
                {product.slug === 'tb-500-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. This schedule uses the largest practical dilution (3.0 mL) to keep per‑injection units ≥30 for excellent accuracy. Total weekly dose averages ~5 mg, consistent with research protocols[3][4].</p>
                    </div>
                  </>
                )}
                {product.slug === 'tesamorelin-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard FDA-Approved Protocol (2.5 mL = 2.0 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously, preferably in the evening to coincide with nocturnal GH release. The 2 mg daily dose is the standard FDA-approved regimen for HIV lipodystrophy. A one-week titration at 1 mg may improve tolerability before advancing to the full 2 mg dose.</p>
                    </div>
                  </>
                )}
                {product.slug?.includes('ss-31') && (
                  <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)', marginTop: '1.5rem' }}>
                    <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. SS-31 (elamipretide) is a cardiolipin-binding peptide that stabilizes mitochondrial electron transport. This protocol uses a concentrated {product.bacWaterAmount} reconstitution for single-syringe convenience during daily administration.</p>
                  </div>
                )}
                {(() => {
                  if (usesNamedDosingTables) {
                    return dosingTables.map((table, index) => (
                      <div
                        key={`${table.title}-${index}`}
                        style={index > 0 ? { marginTop: '2rem' } : undefined}
                      >
                        <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>
                          {table.title}
                        </h3>
                        {table.columns && table.columns.length > 0 ? (
                          <ConfiguredDoseTable table={table} />
                        ) : (
                          <DoseTable phases={table.phases} />
                        )}
                      </div>
                    ));
                  }

                  const standardPhases = dosingPhases.filter(p => p.phase?.startsWith('Standard:'));
                  const advancedPhases = dosingPhases.filter(p => p.phase?.startsWith('Advanced:') || p.phase?.startsWith('Aggressive:'));
                  const extendedPhases = dosingPhases.filter(p => p.phase?.startsWith('Extended:'));
                  const hasSplitPhases = standardPhases.length > 0 || advancedPhases.length > 0 || extendedPhases.length > 0;

                  if (hasSplitPhases) {
                    return (
                      <>
                        {standardPhases.length > 0 && (
                          <>
                            <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>
                              {product.slug === 'ghk-cu-50mg' ? 'Standard / Conservative Approach (3 mL = 16.67 mg/mL; 5 days/week)' : product.slug === 'hgh-191aa-10-iu' ? 'Standard / Gradual Titration (3 mL = ~1.11 mg/mL)' : product.slug?.includes('kpv') ? 'Standard / Gradual Approach (3 mL = ~3.33 mg/mL)' : product.slug === 'll-37-5mg' ? 'Standard / Gradual Approach (3.0 mL = ~1.67 mg/mL)' : product.slug === 'mazdutide-5mg' ? 'Standard / Gradual Titration (3.0 mL = ~1.67 mg/mL)' : (product.slug === 'mazdutide-10mg' || product.slug === 'retatrutide-10mg') ? 'Standard / Gradual Approach (1.0 mL = 10.0 mg/mL)' : product.slug === 'bpc-157-tb-500-10mg-blend' ? 'Standard / Gradual Approach (3 mL = ~3.33 mg/mL)' : product.slug === 'bpc-157-tb-500-20mg-blend' ? 'Standard / Gradual Approach (3 mL = ~6.67 mg/mL total)' : 'Standard / Gradual Approach'}
                            </h3>
                            <DoseTable phases={standardPhases} prefix="Standard: " />
                            {product.slug === 'ghk-cu-50mg' && (
                              <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily, 5 days per week subcutaneously. This gradual titration allows assessment of individual tolerance while maintaining practical injection volumes. For ≤10‑unit (≤0.10 mL) administrations, consider 30‑ or 50‑unit insulin syringes for improved readability.</p>
                              </div>
                            )}
                            {product.slug === 'hgh-191aa-10-iu' && (
                              <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously, preferably at bedtime to mimic physiological GH secretion. Rotate injection sites to prevent lipoatrophy. This 8-week protocol represents a conservative approach with gradual dose escalation by approximately 100 mcg per week.</p>
                              </div>
                            )}
                            {product.slug === 'll-37-5mg' && (
                              <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once daily subcutaneously. For ≤10-unit (≤0.10 mL) administrations during early titration, consider 30- or 50-unit insulin syringes for improved readability.</p>
                              </div>
                            )}
                            {product.slug === 'mazdutide-5mg' && (
                              <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. This 8+ week protocol uses substantial 3.0 mL dilution to ensure precise measurement of small milligram doses on standard insulin syringes.</p>
                              </div>
                            )}
                            {product.slug === 'mazdutide-10mg' && (
                              <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. This schedule mirrors clinical trial protocols with gradual titration to improve tolerability.[1][2] The 3.0 mL dilution provides practical unit measurements for standard maintenance doses.</p>
                              </div>
                            )}
                          </>
                        )}
                        {extendedPhases.length > 0 && (
                          <div style={{ marginTop: '3rem', paddingTop: '2rem', borderTop: '1px solid var(--pg-border-subtle)' }}>
                            <h3 style={{ marginTop: '0', marginBottom: '0.5rem', fontSize: '1.1rem' }}>
                              Extended 12-Week Protocol (Optional)
                            </h3>
                            <DoseTable phases={extendedPhases} prefix="Extended: " />
                            <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                              <p style={{ margin: 0, fontSize: '0.9rem', color: 'var(--pg-text-primary)' }}>Note: The 12-week extension reaches higher daily doses (1000–1300 mcg) that have been explored in performance and metabolic research settings. These doses yield more significant physiological effects but also increase the potential for side effects. Further extension to 16 weeks (reaching 1700 mcg daily) may be considered in advanced protocols, though such aggressive regimens should be undertaken with appropriate monitoring.</p>
                            </div>
                          </div>
                        )}
                        {advancedPhases.length > 0 && (
                          <div id={product.slug === 'ghk-cu-50mg' ? "alternative-protocol" : undefined} style={product.slug === 'ghk-cu-50mg' ? { marginTop: '3rem', paddingTop: '2rem', borderTop: '1px solid var(--pg-border-subtle)' } : undefined}>
                            <h3 style={{ marginTop: product.slug === 'ghk-cu-50mg' ? '0' : '2rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>
                              {product.slug === 'ghk-cu-50mg' ? 'Alternative Protocol (3 mL = 16.67 mg/mL; 3× weekly)' : (product.slug === 'mazdutide-5mg' || product.slug === 'retatrutide-5mg' || product.slug === 'retatrutide-10mg') ? 'Advanced / Aggressive Protocol (1.0 mL = 10.0 mg/mL)' : product.slug === 'mazdutide-10mg' ? 'Advanced / High‑Dose Protocol (2.0 mL = 5.0 mg/mL)' : product.slug === 'bpc-157-tb-500-10mg-blend' ? 'Advanced / Aggressive Approach (Acute Injury Support)' : product.slug === 'bpc-157-tb-500-20mg-blend' ? 'Advanced / Loading Phase (Optional)' : 'Advanced / Extended Approach'}
                            </h3>
                            <DoseTable phases={advancedPhases} prefix={advancedPhases[0]?.phase?.startsWith('Aggressive:') ? "Aggressive: " : "Advanced: "} />
                            {product.slug === 'ghk-cu-50mg' && (
                              <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: 2 mg three times per week (Mon/Wed/Fri).</p>
                              </div>
                            )}
                            {product.slug === 'mazdutide-10mg' && (
                              <div style={{ background: 'var(--pg-amber-subtle)', borderLeft: '4px solid var(--pg-amber)', padding: 'var(--pg-space-4)', marginTop: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-6)', borderRadius: 'var(--pg-radius-sm)' }}>
                                <p style={{ margin: 0, fontSize: '0.9rem', color: 'var(--pg-text-primary)' }}><strong>Caution:</strong> High‑dose protocols (7.5–10 mg weekly) have been explored in phase 1b research but require careful monitoring and clinical oversight.[1] Doses above 6 mg increase the risk of gastrointestinal side effects. The 2.0 mL reconstitution provides higher concentration to reduce injection volume. For doses requiring &gt;3.0 mL total volume, split into two separate injections at different sites.</p>
                              </div>
                            )}
                          </div>
                        )}
                        {product.slug?.includes('ss-31') && (
                          <div style={{ background: 'var(--pg-amber-subtle)', borderLeft: '4px solid var(--pg-amber)', padding: 'var(--pg-space-4)', marginTop: '1rem', marginBottom: '1.5rem', borderRadius: 'var(--pg-radius-sm)' }}>
                            <p style={{ margin: 0, fontSize: '0.9rem', color: 'var(--pg-text-primary)' }}><strong>Note:</strong> Advanced dosing (15–20 mg/day) is based on short-term clinical trial protocols and should only be pursued under medical oversight. Doses above 10 mg require splitting into two separate subcutaneous injections at different sites.</p>
                          </div>
                        )}
                      </>
                    );
                  }

                  return dosingPhases.length > 0 && <DoseTable phases={dosingPhases} />;
                })()} 


                {product.slug === 'retatrutide-10mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This schedule follows clinical trial protocols with 4-week titration steps to assess tolerance. For doses &gt;10 mg (Aggressive), split into two separate injections at different sites for better absorption.</p>
                )}
                {product.slug === 'retatrutide-20mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This 20mg vial protocol uses 2.0 mL reconstitution for accurate unit measurements. For doses &gt;10 mg (Aggressive), split into two separate injections at different sites for better absorption.</p>
                )}
                {product.slug === 'retatrutide-30mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This 30mg vial protocol uses 3.0 mL reconstitution for accurate unit measurements. For doses &gt;10 mg (Aggressive), split into two separate injections at different sites for better absorption.</p>
                )}
                {product.slug === 'retatrutide-5mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This schedule follows clinical trial protocols with 4-week titration steps to assess tolerance. For doses &gt;5 mg, multiple vials must be reconstituted. Split volumes &gt;1.0 mL into two separate injections at different sites for better absorption.</p>
                )}
                {(product.slug === 'bpc-157-5mg' || product.slug === 'bpc-157-tb-500-20mg-blend') && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Inject once daily subcutaneously. This schedule uses {product.slug === 'bpc-157-tb-500-20mg-blend' ? '3.0 mL' : 'the largest practical'} dilution to keep per-injection {product.slug === 'bpc-157-tb-500-20mg-blend' ? 'volumes ≥7.5 units' : 'units well above 10'} for better accuracy. {product.slug === 'bpc-157-tb-500-20mg-blend' ? 'Rotate injection sites systematically.' : 'Dosing is extrapolated from preclinical models; human clinical validation remains limited.'}
                  </p>
                )}
                {product.slug === 'cagrilintide-5mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Note: Doses above 1.0 mL (100 units) require a 3 mL syringe with an appropriate subcutaneous needle (e.g., 25–27G, ½–⅝ inch) rather than a standard U-100 insulin syringe. For lower starting doses (≤72 units), a U-100 insulin syringe provides excellent accuracy.
                  </p>
                )}
                {product.slug === 'ghrp-6-2mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Note: For optimal effectiveness, injections should be administered on an empty stomach (wait 2–3 hours after meals) and at least 30 minutes before the next meal. Spacing doses at least 4 hours apart ensures sustained growth hormone elevation throughout the day.
                  </p>
                )}
                {product.slug?.includes('5-amino-1mq') && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Inject once or twice daily subcutaneously. Due to the compound's plasma half-life of approximately 3.8–6.9 hours, twice-daily (BID) dosing may provide more sustained NNMT inhibition. A single {product.slug.includes('50mg') ? '50 mg' : '10 mg'} vial provides {product.slug.includes('50mg') ? 'approximately 10 days of material at 5 mg/day.' : '2–4 days of material at these doses.'}
                  </p>
                )}
                {product.slug === 'hcg-5000-iu' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Note: Maintain consistent days (e.g., Mon/Wed/Fri) for stable blood levels. High-dose protocols (1,500–2,500 IU per injection) are typically used for recovery, while 500 IU is standard for maintenance.
                  </p>
                )}
                {product.slug === 'igf-1-lr3-1mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Inject once daily subcutaneously, typically in the morning or post-workout with food intake to mitigate insulin-like effects on blood glucose. This schedule uses the maximum practical dilution (3.0 mL) to keep per-injection units well above 5 for improved accuracy. For administrations ≤10 units, consider 30- or 50-unit syringes.
                  </p>
                )}
                {product.slug === 'livagen-20mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Inject once daily subcutaneously. This 12-week schedule is designed for gradual bioregulation, allowing the body to adapt to the epigenetic resets signaled by the Lys-Glu-Asp-Ala tetrapeptide. Spacing cycles at least 4–6 months apart is standard for bioregulator research.
                  </p>
                )}
                {product.slug === 'mgf-5mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Administer once daily subcutaneously. Best results are observed when administered immediately post-training to leverage endogenous mechanical signaling pathways.
                  </p>
                )}
                {product.slug === 'nad-500mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Once daily subcutaneous injection. Titrate gradually to assess individual tolerance. This 3.0 mL dilution ensures that even the starting 50 mg dose is easy to measure accurately on a standard insulin syringe.
                  </p>
                )}
                {product.slug === 'pe-22-28-10mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Once daily subcutaneous injection. Titrate gradually to assess individual response. Replace vials every 4 weeks to maintain potency and sterility.</p>
                )}
                {product.slug === 'pt-141-10mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once daily subcutaneously. Titrate gradually per the 16-week schedule to assess tolerance and minimize side effects like nausea or flushing.</p>
                )}
                {(product.slug === 'selank-10mg' || product.slug === 'selank-5mg' || product.slug === 'semax-5mg') && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once daily subcutaneously. A common cycling pattern is 4 weeks on, 4 weeks off to prevent tachyphylaxis, though continuous daily use has been studied in clinical trials for up to 14 days with good tolerability.</p>
                )}
                {product.slug?.includes('semaglutide') && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This gradual titration protocol improves tolerability and is consistent with FDA-approved dosing strategies for weight management.</p>
                )}
                {product.slug === 'survodutide-10mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This schedule mirrors clinical trial protocols for BI 456906, employing gradual titration to minimize gastrointestinal effects while maximizing metabolic benefit.</p>
                )}
                {product.slug === 'prostamax-20mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once daily intramuscularly. For administrations ≤10 units (≤0.10 mL), consider 30‑ or 50‑unit insulin syringes for improved readability. Rotate injection sites among large muscle groups.</p>
                )}

                {product.concentrationMath && (
                  <div className="pg-note-box">
                    <p className="pg-note-box__title">Concentration Math</p>
                    {product.concentrationMath.split('\n\n').map((para, i) => (
                      <p key={i}>{para}</p>
                    ))}
                  </div>
                )}
              </section>
            )}

            {/* 3. Reconstitution Steps */}
            {reconstitutionSteps.length > 0 && (
              <section id="reconstitution" className="pg-protocol-section">
                <h2><FlaskConical className="pg-section-icon" /> Reconstitution Steps</h2>
                <p>Reconstitution converts the lyophilized (freeze-dried) powder in the vial into a stable liquid solution suitable for injection. Gentle handling is important — never shake.</p>
                <ol className="pg-step-list">
                  {reconstitutionSteps.map((step, i) => (
                    <li key={i}>
                      <div dangerouslySetInnerHTML={{ 
                        __html: (typeof step === 'string' ? step : `${step.title}${step.description ? ' — ' + step.description : ''}`)
                          .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") 
                      }} />
                    </li>
                  ))}
                </ol>
              </section>
            )}

            {/* 4. Supplies Needed */}
            {supplies.length > 0 && (
              <section id="supplies" className="pg-protocol-section">
                <h2><ShoppingCart className="pg-section-icon" /> Supplies Needed</h2>
                <div className="pg-supplies-grid">
                  {supplies.map((supply, i) => (
                    <div className="pg-supply-item" key={i}>
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
                        <polyline points="20 6 9 17 4 12"/>
                      </svg>
                      <span dangerouslySetInnerHTML={{ 
                        __html: (typeof supply === 'string' ? supply : `${supply.title}${supply.description ? ' — ' + supply.description : ''}`)
                          .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") 
                      }} />
                    </div>
                  ))}
                </div>
              </section>
            )}

            {/* 5. Protocol Overview */}
            {(product.protocolGoal || product.protocolSchedule || product.protocolDoseRange || product.protocolStartDose || product.protocolTargetDose) && (
              <section id="protocol-overview" className="pg-protocol-section">
                <h2><FileText className="pg-section-icon" /> Protocol Overview</h2>
                <table className="pg-dose-table">
                  <tbody>
                    {product.protocolGoal && (
                      <tr>
                        <td><strong>Goal</strong></td>
                        <td>{product.protocolGoal}</td>
                      </tr>
                    )}
                    {product.protocolSchedule && (
                      <tr>
                        <td><strong>Schedule</strong></td>
                        <td>{product.protocolSchedule}</td>
                      </tr>
                    )}
                    {product.protocolDoseRange && (
                      <tr>
                        <td><strong>Dose Range</strong></td>
                        <td>{product.protocolDoseRange}</td>
                      </tr>
                    )}
                    {product.protocolStartDose && (
                      <tr>
                        <td><strong>Starting Dose</strong></td>
                        <td>{product.protocolStartDose}</td>
                      </tr>
                    )}
                    {product.protocolTargetDose && (
                      <tr>
                        <td><strong>Target Dose</strong></td>
                        <td>{product.protocolTargetDose}</td>
                      </tr>
                    )}
                  </tbody>
                </table>
                {product.slug?.includes('5-amino-1mq') && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 2.5 mg once daily to assess tolerance</li>
                      <li><strong>Target:</strong> 5 mg once daily or 2.5 mg twice daily (BID)</li>
                      <li><strong>Frequency:</strong> Once or twice per day (subcutaneous)</li>
                      <li><strong>Vial Duration:</strong> Single {product.slug.includes('50mg') ? '50 mg vial lasts approximately 10 days at 5 mg/day' : '10 mg vial lasts 2–4 days at standard doses'}</li>
                      <li><strong>Timing:</strong> Morning administration preferred; BID dosing may be split AM/PM</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'bpc-157-5mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 200 mcg daily; increase by ~200 mcg every 2 weeks as tolerated</li>
                      <li><strong>Target:</strong> 400–600 mcg daily by Weeks 5–8+</li>
                      <li><strong>Frequency:</strong> Once per day (subcutaneous)</li>
                      <li><strong>Cycle Length:</strong> 8–12 weeks; optional extension to 16 weeks</li>
                      <li><strong>Timing:</strong> Any consistent time daily; rotate injection sites each dose</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'cagrilintide-5mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 0.6 mg weekly for the first 2 weeks to assess tolerability</li>
                      <li><strong>Escalate:</strong> Double the dose every 2 weeks (0.6 &rarr; 1.2 &rarr; 2.4 &rarr; 4.5 mg) as tolerated</li>
                      <li><strong>Target:</strong> 4.5 mg weekly by Weeks 7–8; maintain at this dose</li>
                      <li><strong>Frequency:</strong> Once per week (subcutaneous) on the same day each week</li>
                      <li><strong>Timing:</strong> Any consistent time; rotate injection sites each week</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'cjc-1295-dac-2mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Weekly Dosing Summary</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Concentration:</strong> 2.0 mg/mL (2,000 mcg/mL)</li>
                      <li><strong>Weekly Dose:</strong> 2,000 mcg (2 mg) once weekly</li>
                      <li><strong>Syringe Volume:</strong> 1.00 mL (100 units) per injection</li>
                      <li><strong>Timing:</strong> Evening administration preferred; inject 2+ hours after the last meal of the day.</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'igf-1-lr3-1mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 20 mcg daily to assess tolerance, particularly regarding blood glucose effects</li>
                      <li><strong>Titrate:</strong> Increase to 40 mcg daily if tolerated with no significant hypoglycemic symptoms</li>
                      <li><strong>Maintain:</strong> 50 mcg daily (conservative upper end for research protocols)</li>
                      <li><strong>Frequency:</strong> Once per day subcutaneously; rotate sites (abdomen, thighs, upper arms)</li>
                      <li><strong>Cycle Length:</strong> 8 weeks is standard; 12-week protocols show diminished returns beyond Week 8</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'pnc-27-30mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 100 mcg daily for 1–2 weeks; increase by ~100 mcg every 2 weeks as tolerated</li>
                      <li><strong>Target:</strong> 300–500 mcg daily by Weeks 5–16</li>
                      <li><strong>Frequency:</strong> Once per day (subcutaneous)</li>
                      <li><strong>Cycle Length:</strong> 8–12 weeks; optional extension to 16 weeks</li>
                      <li><strong>Timing:</strong> Any consistent time; rotate injection sites each dose</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'livagen-20mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 0.5 mg daily for 2 weeks; increase by ~0.25 mg every 2 weeks as tolerated</li>
                      <li><strong>Target:</strong> 1.0–2.0 mg daily by Weeks 5–12</li>
                      <li><strong>Frequency:</strong> Once per day (subcutaneous)</li>
                      <li><strong>Cycle Length:</strong> 8–12 weeks; typical cycles spaced 4–6 months apart</li>
                      <li><strong>Timing:</strong> Any consistent time daily; rotate injection sites each dose</li>
                    </ul>
                  </div>
                )}
                {product.slug === 'slu-pp-332-5mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Murine Research Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Phase 1:</strong> 1250 mcg daily (625 mcg BID) for Weeks 1–2</li>
                      <li><strong>Phase 2:</strong> 2500 mcg daily (1250 mcg BID) for Weeks 3–8</li>
                      <li><strong>Frequency:</strong> Twice daily (BID) — mirrors preclinical murine dosing</li>
                      <li><strong>Route:</strong> Intraperitoneal (as used in published research)</li>
                      <li><strong>Vial Duration:</strong> One 5 mg vial lasts 2–4 days at research doses</li>
                    </ul>
                  </div>
                )}
              </section>
            )}

            {/* 6. Storage Instructions */}
            {(product.storageLyophilized || product.storageReconstituted) && (
              <section id="storage" className="pg-protocol-section">
                <h2><Snowflake className="pg-section-icon" /> Storage Instructions</h2>
                <p>Correct storage is essential for preserving peptide integrity. Lyophilized powder is relatively stable, but reconstituted solutions are more fragile.</p>
                <div className="pg-storage-row">
                  {product.storageLyophilized && (
                    <div className="pg-storage-card">
                      <p className="pg-storage-card__label">Lyophilized Powder</p>
                      <p className="pg-storage-card__value">Before Reconstitution</p>
                      <p>{product.storageLyophilized}</p>
                    </div>
                  )}
                  {product.storageReconstituted && (
                    <div className="pg-storage-card">
                      <p className="pg-storage-card__label">Reconstituted Solution</p>
                      <p className="pg-storage-card__value">After Mixing</p>
                      <p>{product.storageReconstituted}</p>
                    </div>
                  )}
                </div>
              </section>
            )}

            {/* 7. Important Notes */}
            {importantNotes.length > 0 && (
              <section id="important-notes" className="pg-protocol-section">
                <h2><MapPin className="pg-section-icon" /> Important Notes</h2>
                <ul>
                  {importantNotes.map((note, i) => (
                    <li key={i} dangerouslySetInnerHTML={{ 
                      __html: (typeof note === 'string' ? note : `${note.title}${note.description ? ' — ' + note.description : ''}`)
                        .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") 
                    }} />
                  ))}
                </ul>
              </section>
            )}

            {/* 8. Detailed Research Protocol */}
            {product.protocol && (
              <section id="research-protocol" className="pg-protocol-section">
                <h2><Activity className="pg-section-icon" /> Detailed Research Protocol</h2>
                <div 
                  className="pg-protocol-markdown prose prose-sm max-w-none dark:prose-invert"
                  dangerouslySetInnerHTML={{ 
                    __html: product.protocol
                      .replace(/\n\n/g, "</p><p>")
                      .replace(/\n/g, "<br />")
                      .replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>")
                      .replace(/^# (.*$)/gm, "<h3>$1</h3>")
                      .replace(/^## (.*$)/gm, "<h4>$1</h4>")
                      .replace(/^- (.*$)/gm, "<li>$1</li>")
                      .replace(/(<li>.*<\/li>)/gs, "<ul>$1</ul>")
                  }} 
                />
              </section>
            )}

            {/* 9. How This Works (Mechanism) */}
            {product.mechanism && (
              <section id="how-it-works" className="pg-protocol-section">
                <h2><Beaker className="pg-section-icon" /> How It Works</h2>
                {product.mechanism.split("\n\n").map((para, i) => (
                  <p key={i}>{para}</p>
                ))}
              </section>
            )}

            {/* 9. Benefits & Side Effects */}
            {(benefits.length > 0 || sideEffects.length > 0) && (
              <section id="benefits-risks" className="pg-protocol-section">
                <h2><Scale className="pg-section-icon" /> Potential Benefits &amp; Side Effects</h2>
                <p>The following summary reflects findings from preclinical literature. These outcomes have not been confirmed in large, controlled human clinical trials.</p>
                <div className="pg-benefits-grid">
                  {benefits.length > 0 && (
                    <div className="pg-benefit-panel pg-benefit-panel--green">
                      <p className="pg-benefit-panel__title">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>
                        Potential Benefits (Preclinical)
                      </p>
                      <ul>
                        {benefits.map((b, i) => (
                          <li key={i}>
                            {typeof b === 'string' ? (
                              <span dangerouslySetInnerHTML={{ __html: b.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                            ) : (
                              <>
                                <strong dangerouslySetInnerHTML={{ __html: b.title.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                                {b.description && (
                                  <> — <span dangerouslySetInnerHTML={{ __html: b.description.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} /></>
                                )}
                              </>
                            )}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                  {sideEffects.length > 0 && (
                    <div className="pg-benefit-panel pg-benefit-panel--amber">
                      <p className="pg-benefit-panel__title">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" aria-hidden="true"><path d="M10.29 3.86L1.82 18a2 2 0 0 0 1.71 3h16.94a2 2 0 0 0 1.71-3L13.71 3.86a2 2 0 0 0-3.42 0z"/><line x1="12" y1="9" x2="12" y2="13"/><line x1="12" y1="17" x2="12.01" y2="17"/></svg>
                        Risks &amp; Limitations
                      </p>
                      <ul>
                        {sideEffects.map((s, i) => (
                          <li key={i}>
                            {typeof s === 'string' ? (
                              <span dangerouslySetInnerHTML={{ __html: s.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                            ) : (
                              <>
                                <strong dangerouslySetInnerHTML={{ __html: s.title.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                                {s.description && (
                                  <> — <span dangerouslySetInnerHTML={{ __html: s.description.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} /></>
                                )}
                              </>
                            )}
                          </li>
                        ))}
                      </ul>
                    </div>
                  )}
                </div>
              </section>
            )}

            {/* 10. Lifestyle Factors */}
            {product.lifestyleFactors && (
              <section id="lifestyle" className="pg-protocol-section">
                <h2><Activity className="pg-section-icon" /> Lifestyle Factors</h2>
                {product.lifestyleFactors.split("\n\n").map((para, i) => (
                  <p key={i}>{para}</p>
                ))}
              </section>
            )}

            {/* 11. Injection Technique */}
            {product.injectionTechnique && (
              <section id="injection-technique" className="pg-protocol-section">
                <h2><Syringe className="pg-section-icon" /> Subcutaneous Injection Technique</h2>
                {product.injectionTechnique.split("\n\n").map((para, i) => (
                  <p key={i}>{para}</p>
                ))}
              </section>
            )}

            {/* 12. References */}
            {references.length > 0 && (
              <section id="references" className="pg-protocol-section">
                <h2><BookOpen className="pg-section-icon" /> References</h2>
                <ol>
                  {references.map((ref, i) => (
                    <li key={i} style={{ marginBottom: "var(--pg-space-4)" }}>
                      {typeof ref === 'string' ? (
                        <span dangerouslySetInnerHTML={{ __html: ref.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                      ) : (
                        <>
                          <strong dangerouslySetInnerHTML={{ __html: ref.title.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                          {ref.description && (
                            <> — <span dangerouslySetInnerHTML={{ __html: ref.description.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} /></>
                          )}
                        </>
                      )}
                      {typeof ref !== 'string' && ref.url && (
                        <>
                          {" "}
                          <a
                            href={ref.url}
                            target="_blank"
                            rel="noopener noreferrer"
                            style={{ color: "var(--pg-primary)", wordBreak: "break-all" }}
                          >
                            {ref.url}
                          </a>
                        </>
                      )}
                    </li>
                  ))}
                </ol>
              </section>
            )}

            {/* Disclaimer */}
            <section id="disclaimer" className="pg-protocol-section">
              <h2><Info className="pg-section-icon" /> Disclaimer</h2>
              <div className="pg-note-box pg-note-box--warning">
                <p className="pg-note-box__title">⚠ Educational Content Only</p>
                <p>
                  This page is intended for educational and informational purposes only and does not constitute medical advice, a diagnosis, or a treatment recommendation. This is an investigational compound with limited controlled human clinical data. It is not approved by the FDA, EMA, or equivalent regulatory bodies for therapeutic use. Always consult a qualified and licensed healthcare professional before making any decisions about your health or before using any investigational compound.
                </p>
              </div>
            </section>

          </main>
        </div>
      </div>
    </PublicLayout>
  );
}
