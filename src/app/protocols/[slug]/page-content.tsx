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
  phase?: string;
  week?: string;
  dose?: string;
  volume?: string;
  units?: string;
  notes?: string;
  weekly_total?: string;
}

interface Reference {
  title: string;
  description?: string;
  url?: string;
}

export default function ProtocolDetailPage() {
  const params = useParams();
  const slug = params?.slug as string;
  const [activeSection, setActiveSection] = useState("");
  const contentRef = useRef<HTMLDivElement>(null);

  const { data: apiProduct, isLoading: apiLoading } = useQuery<Product>({
    queryKey: ["/api/public/products", slug],
    queryFn: async () => {
      const res = await apiRequest("GET", `/api/public/products/${slug}`);
      return res.json();
    },
    enabled: !!slug,
    retry: false,
  });

  // Use API data if available, otherwise fall back to static bundled data
  const staticProduct = slug ? getStaticProductBySlug(slug) : undefined;
  const product = apiProduct || staticProduct;
  const isLoading = apiLoading && !staticProduct;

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

  const dosingPhases = safeParseJSON<DosingPhase[]>(product.dosingPhases, []);
  const showDosingVolume = !product.slug?.includes("mazdutide");
  
  const isWeekly = 
    (slug?.includes("cagrilintide") || 
    slug?.includes("mazdutide") || 
    product.administrationRoute?.toLowerCase().includes("weekly") ||
    product.protocolSchedule?.toLowerCase().includes("weekly") ||
    (dosingPhases.length > 0 && dosingPhases.some(p => p.week !== undefined || p.phase?.toLowerCase().includes("week")))) &&
    !product.administrationRoute?.toLowerCase().includes("daily");
  
  const isDaily = !isWeekly;
  const reconstitutionSteps = safeParseJSON<string[]>(product.reconstitutionSteps, []);
  const supplies = safeParseJSON<string[]>(product.supplies, []);
  const importantNotes = safeParseJSON<string[]>(product.importantNotes, []);
  const benefits = safeParseJSON<string[]>(product.benefits, []);
  const sideEffects = safeParseJSON<string[]>(product.sideEffects, []);
  const references = safeParseJSON<Reference[]>(product.references, []);

  const tocItems = [
    { id: "quick-reference", label: "Quick Reference" },
    { id: "dosing-schedule", label: "Dosing & Reconstitution" },
    { id: "reconstitution", label: "Reconstitution Steps" },
    { id: "supplies", label: "Supplies Needed" },
    { id: "protocol-overview", label: "Protocol Overview" },
    { id: "storage", label: "Storage Instructions" },
    { id: "important-notes", label: "Important Notes" },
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
                      : (product.slug.includes("mazdutide") || product.slug.includes("cagrilintide") ? "Subcutaneous, once weekly" : "Subcutaneous, once or twice daily")
                    }
                  </p>
                </div>

                {product.administrationRoute && (
                  <p><strong>Administration Route:</strong> {product.administrationRoute}</p>
                )}

                {product.slug === 'mazdutide-5mg' && (
                  <>
                    <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~1.67 mg/mL)</h3>
                    <div style={{ background: 'var(--pg-primary-subtle)', borderLeft: '4px solid var(--pg-primary)', padding: 'var(--pg-space-4)', marginBottom: 'var(--pg-space-4)', borderRadius: 'var(--pg-radius-sm)' }}>
                      <p style={{ margin: 0, fontWeight: 600, color: 'var(--pg-primary)' }}>Frequency: Inject once weekly subcutaneously. This 8+ week protocol uses substantial 3.0 mL dilution to ensure precise measurement of small milligram doses on standard insulin syringes.</p>
                    </div>
                  </>
                )}
                {product.slug === 'mazdutide-10mg' && (
                  <h3 style={{ marginTop: '1.5rem', marginBottom: '0.5rem', fontSize: '1.1rem' }}>Standard Titration (3.0 mL = ~3.33 mg/mL)</h3>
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
                {dosingPhases.length > 0 && (
                  <table className="pg-dose-table">
                    <thead>
                      <tr>
                        {dosingPhases[0]?.phase !== undefined && <th>Phase</th>}
                        {dosingPhases[0]?.week !== undefined && <th>Week</th>}
                        <th>{isWeekly ? "Weekly Dose" : "Daily Dose"}</th>
                        {dosingPhases[0]?.units !== undefined && <th>Syringe Units (U-100)</th>}
                        {dosingPhases[0]?.weekly_total !== undefined && <th>Weekly Total</th>}
                        {dosingPhases[0]?.notes !== undefined && <th>Notes</th>}
                        {showDosingVolume && dosingPhases[0]?.volume !== undefined && <th>Volume (mL)</th>}
                      </tr>
                    </thead>
                    <tbody>
                      {dosingPhases.map((phase, i) => (
                        <tr key={i}>
                          {phase.phase !== undefined && <td><strong>{phase.phase}</strong></td>}
                          {phase.week !== undefined && <td><strong>{phase.week}</strong></td>}
                          <td>{phase.dose}</td>
                          {phase.units !== undefined && <td>{phase.units}</td>}
                          {phase.weekly_total !== undefined && <td>{phase.weekly_total}</td>}
                          {phase.notes !== undefined && <td>{phase.notes}</td>}
                          {showDosingVolume && phase.volume !== undefined && <td>{phase.volume}</td>}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                )}

                {product.slug === 'mazdutide-5mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Once weekly subcutaneous injection. Titrate gradually per the schedule above to minimize gastrointestinal side effects and assess individual response.</p>
                )}
                {product.slug === 'mazdutide-10mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>Frequency: Inject once weekly subcutaneously. This schedule mirrors clinical trial protocols with gradual titration to improve tolerability.</p>
                )}
                {product.slug === 'bpc-157-5mg' && dosingPhases.length > 0 && (
                  <p style={{ fontSize: '0.9rem', color: 'var(--pg-text-muted)', marginTop: '0.5rem', marginBottom: '1.5rem' }}>
                    Frequency: Inject once daily subcutaneously. This schedule uses the largest practical dilution (3.0 mL) to keep per-injection units well above 10 for better accuracy. Dosing is extrapolated from preclinical models; human clinical validation remains limited.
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
                      <div dangerouslySetInnerHTML={{ __html: step.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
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
                      <span dangerouslySetInnerHTML={{ __html: supply.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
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
                {product.slug === 'livagen-20mg' && (
                  <div className="pg-note-box" style={{ marginTop: "1.5rem" }}>
                    <p className="pg-note-box__title">Dosing Protocol</p>
                    <ul style={{ listStyleType: "none", padding: 0, margin: 0, display: "flex", flexDirection: "column", gap: "0.5rem" }}>
                      <li><strong>Start:</strong> 0.5 mg once daily for Weeks 1–2 (Tolerance)</li>
                      <li><strong>Titrate:</strong> Incrementally increase dose every 2 weeks as tolerated</li>
                      <li><strong>Target:</strong> 1.0–2.0 mg daily for Weeks 5–12</li>
                      <li><strong>Frequency:</strong> Once per day (subcutaneous)</li>
                      <li><strong>Timing:</strong> Morning administration preferred; rotate injection sites</li>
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
                    <li key={i} dangerouslySetInnerHTML={{ __html: note.replace(/\*\*(.*?)\*\*/g, "<strong>$1</strong>") }} />
                  ))}
                </ul>
              </section>
            )}

            {/* 8. How This Works (Mechanism) */}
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
                        {benefits.map((b, i) => <li key={i}>{b}</li>)}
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
                        {sideEffects.map((s, i) => <li key={i}>{s}</li>)}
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
                      <strong>{ref.title}</strong>
                      {ref.description && <span> — {ref.description}</span>}
                      {ref.url && (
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
