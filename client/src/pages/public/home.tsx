import { useState } from "react";
import { Link } from "wouter";
import { useQuery } from "@tanstack/react-query";
import { getQueryFn } from "@/lib/queryClient";
import PublicLayout from "@/components/public-layout";
import heroImg from "/hero-doctor.jpg";
import { getStaticStats } from "@/data/static-products";

interface Stats {
  total: number;
  categories: number;
}

const VialIcon = () => (
  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true">
    <path d="M9 3h6l1 4H8L9 3z"/>
    <path d="M8 7v10a4 4 0 0 0 8 0V7"/>
    <line x1="8" y1="12" x2="16" y2="12" strokeDasharray="2 2"/>
    <circle cx="12" cy="16" r="1" fill="currentColor" stroke="none"/>
  </svg>
);

const FAQItem = ({ question, answer }: { question: string; answer: string }) => {
  const [open, setOpen] = useState(false);
  return (
    <div className={`pg-faq-item${open ? " open" : ""}`}>
      <button className="pg-faq-question" onClick={() => setOpen(!open)} aria-expanded={open}>
        {question}
        <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
          <line x1="12" y1="5" x2="12" y2="19"/>
          <line x1="5" y1="12" x2="19" y2="12"/>
        </svg>
      </button>
      {open && (
        <div className="pg-faq-answer">
          {answer}
        </div>
      )}
    </div>
  );
};

export default function HomePage() {
  const { data: apiStats } = useQuery<Stats>({
    queryKey: ["/api/public/stats"],
    queryFn: getQueryFn({ on401: "returnNull" }),
    retry: false,
  });

  // Fallback to static stats if API is unavailable
  const fallbackStats = getStaticStats();
  const stats = apiStats || { total: fallbackStats.totalProducts, categories: Object.keys(fallbackStats.categories).length };

  // Calculator state
  const [peptideAmt, setPeptideAmt] = useState("");
  const [peptideUnit, setPeptideUnit] = useState("mg");
  const [bacWater, setBacWater] = useState("");
  const [doseAmt, setDoseAmt] = useState("");
  const [doseUnit, setDoseUnit] = useState("mcg");
  const [calcResult, setCalcResult] = useState<{
    volume: string; units: string; doses: string;
  } | null>(null);
  const [calcError, setCalcError] = useState(false);

  function handleCalculate() {
    const pa = parseFloat(peptideAmt);
    const bw = parseFloat(bacWater);
    const da = parseFloat(doseAmt);
    if (isNaN(pa) || isNaN(bw) || isNaN(da) || pa <= 0 || bw <= 0 || da <= 0) {
      setCalcError(true);
      setCalcResult(null);
      return;
    }
    setCalcError(false);
    const totalMcg = peptideUnit === "mg" ? pa * 1000 : pa;
    const doseMcg = doseUnit === "mg" ? da * 1000 : da;
    const conc = totalMcg / bw;
    const vol = doseMcg / conc;
    const units = vol * 100;
    const doses = totalMcg / doseMcg;
    if (!isFinite(vol) || vol <= 0) {
      setCalcError(true);
      setCalcResult(null);
      return;
    }
    setCalcResult({
      volume: vol.toFixed(3) + " mL",
      units: units.toFixed(1) + " IU",
      doses: doses.toFixed(1) + " doses",
    });
  }

  const faqs = [
    {
      question: "What is bacteriostatic water and why do I need it?",
      answer: "Bacteriostatic water (BAC water) is sterile water containing 0.9% benzyl alcohol. The benzyl alcohol acts as a preservative, preventing microbial growth in the vial after it has been punctured. This extends the usable life of your reconstituted peptide solution to approximately 25–30 days when refrigerated. It is the standard solvent for research peptide reconstitution.",
    },
    {
      question: "How do I calculate my injection volume?",
      answer: "The injection volume depends on your peptide concentration (how much peptide per mL of water). If you add 2.5 mL of BAC water to a 5 mg vial, your concentration is 2 mg/mL (2,000 mcg/mL). A 250 mcg dose would then require 0.125 mL, which equals 12.5 units on a U-100 insulin syringe. Use the calculator above to automate this arithmetic.",
    },
    {
      question: "How long does reconstituted peptide last?",
      answer: "When stored refrigerated at 2–8°C (36–46°F), a reconstituted peptide solution in bacteriostatic water remains usable for approximately 25–30 days. Always label your vial with the reconstitution date. Do not freeze reconstituted solutions — ice crystals can damage peptide chains. Lyophilized (dry) peptide powder can be stored frozen at −20°C for 1–2 years.",
    },
    {
      question: "What is the difference between mg, mcg, and mL?",
      answer: "Milligrams (mg) and micrograms (mcg) are units of mass — 1 mg = 1,000 mcg. Peptide vials are typically described by their total mass in mg (e.g., a '5 mg vial'). Individual doses are often expressed in mcg. Millilitres (mL) is a volume measure describing the liquid you draw into a syringe. The conversion between mass and volume depends on your solution concentration.",
    },
    {
      question: "Can I use sterile water instead of bacteriostatic water?",
      answer: "For single-dose use, plain sterile water (water for injection) is acceptable. However, for multi-dose vials — which is the typical scenario — bacteriostatic water is strongly preferred because it inhibits microbial growth across multiple punctures. Without benzyl alcohol, a solution can develop contamination within 24–48 hours of opening. Saline (0.9% sodium chloride) can be used as a single-use diluent but is not ideal for peptides due to osmolarity considerations.",
    },
    {
      question: "What syringes should I use?",
      answer: "U-100 insulin syringes (1 mL or 0.5 mL) with 28–31 gauge needles are standard for subcutaneous peptide injections. On a U-100 syringe, 100 units = 1 mL, so each graduation mark represents 0.01 mL. Use a separate drawing syringe to transfer BAC water during reconstitution, then use a fresh insulin syringe for each dose. Never reuse syringes.",
    },
  ];

  return (
    <PublicLayout>
      {/* Hero Section */}
      <section className="pg-hero pg-hero--split">
        <div className="pg-container">
          <div className="pg-hero__grid">
            <div className="pg-hero__text">
              <div className="pg-hero__label">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor" aria-hidden="true">
                  <path d="M12 2a10 10 0 1 0 0 20A10 10 0 0 0 12 2zm0 18a8 8 0 1 1 0-16 8 8 0 0 1 0 16zm-1-11h2v2h-2zm0 4h2v6h-2z"/>
                </svg>
                Research-Grade Education
              </div>
              <h1 className="pg-hero__title">Evidence-Based<br />Peptide Protocols</h1>
              <p className="pg-hero__subtitle">
                Comprehensive dosage guides, reconstitution instructions, and a precision calculator — all backed by peer-reviewed research.
              </p>
              <div className="pg-hero__actions">
                <Link href="/protocols" className="pg-btn pg-btn--primary" data-testid="link-browse-protocols">
                  Browse Protocols
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
                </Link>
                <Link href="/calculator" className="pg-btn pg-btn--secondary" data-testid="link-use-calculator">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="16" y2="10"/><line x1="8" y1="14" x2="12" y2="14"/></svg>
                  Use Calculator
                </Link>
              </div>
            </div>
            <div className="pg-hero__image">
              <img
                src={heroImg}
                alt="Medical professional presenting a peptide dosing calculator"
                width="640"
                height="427"
                loading="eager"
              />
            </div>
          </div>
        </div>
      </section>

      {/* Stats Bar */}
      <section aria-label="Site statistics" style={{ background: "var(--pg-surface-2)", borderTop: "1px solid var(--pg-divider)", borderBottom: "1px solid var(--pg-divider)" }}>
        <div className="pg-stats-bar">
          <div className="pg-stat">
            <div className="pg-stat__number" data-testid="stat-protocols">{stats ? `${stats.total}+` : "96+"}</div>
            <div className="pg-stat__label">Protocols</div>
          </div>
          <div className="pg-stat">
            <div className="pg-stat__number" data-testid="stat-categories">{stats ? `${stats.categories}+` : "10+"}</div>
            <div className="pg-stat__label">Categories</div>
          </div>
          <div className="pg-stat">
            <div className="pg-stat__number">Free</div>
            <div className="pg-stat__label">Calculator Tool</div>
          </div>
          <div className="pg-stat">
            <div className="pg-stat__number">Peer</div>
            <div className="pg-stat__label">Reviewed Sources</div>
          </div>
        </div>
      </section>

      {/* Featured Protocols */}
      <section className="pg-section" aria-labelledby="featured-heading">
        <div className="pg-container">
          <div className="pg-section-header">
            <span className="pg-section-header__label">Featured Protocols</span>
            <h2 className="pg-section-header__title" id="featured-heading">Widely Researched Peptide Protocols</h2>
            <p className="pg-section-header__desc">
              Start with our most comprehensive protocols, each with full reconstitution math, dosing schedules, and sourced references.
            </p>
          </div>

          <div className="pg-card-grid">
            <article className="pg-card">
              <div className="pg-card__icon"><VialIcon /></div>
              <h3 className="pg-card__title">BPC-157 + TB-500 (20mg Blend)</h3>
              <p className="pg-card__desc">
                A popular recovery blend combining two well-researched tissue-support peptides in a single vial. Full reconstitution math and split-dose protocols included.
              </p>
              <Link href="/protocols" className="pg-card__link" data-testid="link-featured-bpc157">
                View Protocol
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
              </Link>
            </article>

            <article className="pg-card">
              <div className="pg-card__icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true">
                  <path d="M9 3h6l1 4H8L9 3z"/>
                  <path d="M8 7v10a4 4 0 0 0 8 0V7"/>
                  <line x1="10" y1="11" x2="14" y2="11"/>
                  <line x1="10" y1="14" x2="14" y2="14"/>
                </svg>
              </div>
              <h3 className="pg-card__title">Semaglutide (10mg)</h3>
              <p className="pg-card__desc">
                Complete dosage protocol for the widely-studied GLP-1 receptor agonist peptide. Includes titration schedule, injection volume calculations, and storage guidance.
              </p>
              <Link href="/protocols" className="pg-card__link" data-testid="link-featured-semaglutide">
                View Protocol
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
              </Link>
            </article>

            <article className="pg-card">
              <div className="pg-card__icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" aria-hidden="true">
                  <path d="M9 3h6l1 4H8L9 3z"/>
                  <path d="M8 7v10a4 4 0 0 0 8 0V7"/>
                  <path d="M10 10 Q12 8 14 10 Q12 12 10 10z" fill="currentColor" stroke="none" opacity="0.5"/>
                  <circle cx="12" cy="15" r="1.2" fill="currentColor" stroke="none"/>
                </svg>
              </div>
              <h3 className="pg-card__title">CJC-1295 + Ipamorelin (10mg Blend)</h3>
              <p className="pg-card__desc">
                Growth hormone secretagogue blend with full reconstitution math and dosing schedules. Covers timing windows, injection sites, and cycling considerations.
              </p>
              <Link href="/protocols" className="pg-card__link" data-testid="link-featured-cjc">
                View Protocol
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
              </Link>
            </article>
          </div>

          <div style={{ textAlign: "center", marginTop: "var(--pg-space-8)" }}>
            <Link href="/protocols" className="pg-btn pg-btn--ghost" data-testid="link-all-protocols">
              View All Protocols
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
            </Link>
          </div>
        </div>
      </section>

      {/* Why PeptideGuide */}
      <section className="pg-section pg-features" aria-labelledby="features-heading">
        <div className="pg-container">
          <div className="pg-section-header">
            <span className="pg-section-header__label">Why PeptideGuide</span>
            <h2 className="pg-section-header__title" id="features-heading">Built for Accuracy, Not Clicks</h2>
            <p className="pg-section-header__desc">
              Every guide is structured, sourced, and kept free from marketing influence.
            </p>
          </div>

          <div className="pg-features__grid">
            {[
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><path d="M12 20h9"/><path d="M16.5 3.5a2.121 2.121 0 1 1 3 3L7 19l-4 1 1-4 12.5-12.5z"/></svg>,
                title: "Peer-Reviewed Sources",
                desc: "Every protocol is built from published academic literature, not forum posts or marketing copy.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><line x1="8" y1="6" x2="21" y2="6"/><line x1="8" y1="12" x2="21" y2="12"/><line x1="8" y1="18" x2="21" y2="18"/><line x1="3" y1="6" x2="3.01" y2="6"/><line x1="3" y1="12" x2="3.01" y2="12"/><line x1="3" y1="18" x2="3.01" y2="18"/></svg>,
                title: "Clear Reconstitution Math",
                desc: "Step-by-step mixing instructions with exact volumes, concentrations, and syringe measurements.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/></svg>,
                title: "Consistent Format",
                desc: "Every protocol follows the same structure so you always know where to find what you need.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="7" x2="16" y2="7"/><line x1="8" y1="11" x2="16" y2="11"/><line x1="8" y1="15" x2="12" y2="15"/></svg>,
                title: "Free Calculator",
                desc: "Enter any vial size, water volume, and target dose to get exact injection volumes instantly.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><polyline points="23 4 23 10 17 10"/><polyline points="1 20 1 14 7 14"/><path d="M3.51 9a9 9 0 0 1 14.85-3.36L23 10M1 14l4.64 4.36A9 9 0 0 0 20.49 15"/></svg>,
                title: "Regular Updates",
                desc: "Protocols are reviewed and updated as new research is published.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>,
                title: "No Hidden Agenda",
                desc: "No clinic marketing, no paid sponsorships influencing our dosage recommendations.",
              },
            ].map((feature, i) => (
              <div className="pg-feature" key={i}>
                <div className="pg-feature__icon">{feature.icon}</div>
                <div>
                  <div className="pg-feature__title">{feature.title}</div>
                  <p className="pg-feature__desc">{feature.desc}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>

      {/* Essential Guides */}
      <section className="pg-section" aria-labelledby="guides-heading">
        <div className="pg-container">
          <div className="pg-section-header">
            <span className="pg-section-header__label">Essential Guides</span>
            <h2 className="pg-section-header__title" id="guides-heading">Start Here</h2>
            <p className="pg-section-header__desc">
              New to peptides or need a refresher on handling procedures? These guides cover the fundamentals.
            </p>
          </div>
          <div className="pg-card-grid">
            <article className="pg-card">
              <div className="pg-card__icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
                  <path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/>
                  <path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/>
                </svg>
              </div>
              <h3 className="pg-card__title">Beginner's Guide to Peptides</h3>
              <p className="pg-card__desc">
                What peptides are, how they work, major categories, and handling basics. The essential starting point for anyone new to the subject.
              </p>
              <Link href="/guides/beginners" className="pg-card__link" data-testid="link-guide-beginners">
                Read Guide
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
              </Link>
            </article>

            <article className="pg-card">
              <div className="pg-card__icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
                  <path d="M10 2v7.527a2 2 0 0 1-.211.896L4.72 19.303A2 2 0 0 0 6.487 22h11.026a2 2 0 0 0 1.768-2.697l-5.07-8.88A2 2 0 0 1 14 9.527V2"/>
                  <path d="M8.5 2h7"/>
                  <path d="M7 16h10"/>
                </svg>
              </div>
              <h3 className="pg-card__title">Reconstitution Guide</h3>
              <p className="pg-card__desc">
                Step-by-step process for mixing lyophilized peptides with bacteriostatic water. Covers sterile technique, measurement, and storage after mixing.
              </p>
              <Link href="/guides/reconstitution" className="pg-card__link" data-testid="link-guide-reconstitution">
                Read Guide
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
              </Link>
            </article>

            <article className="pg-card">
              <div className="pg-card__icon">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true">
                  <circle cx="12" cy="12" r="10"/>
                  <line x1="2" y1="12" x2="22" y2="12"/>
                  <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
                </svg>
              </div>
              <h3 className="pg-card__title">Syringe & Measurement Guide</h3>
              <p className="pg-card__desc">
                How to read insulin syringes accurately. Units vs mg vs mcg explained clearly with worked examples. Essential before any calculation.
              </p>
              <Link href="/guides/beginners" className="pg-card__link" data-testid="link-guide-syringe">
                Read Guide
                <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
              </Link>
            </article>
          </div>
        </div>
      </section>

      {/* Calculator CTA Section */}
      <section
        className="pg-section"
        style={{ background: "var(--pg-surface-2)", borderTop: "1px solid var(--pg-divider)", borderBottom: "1px solid var(--pg-divider)" }}
        aria-labelledby="calc-heading"
      >
        <div className="pg-container pg-container--narrow">
          <div className="pg-section-header">
            <span className="pg-section-header__label">Quick Tool</span>
            <h2 className="pg-section-header__title" id="calc-heading">Peptide Reconstitution Calculator</h2>
            <p className="pg-section-header__desc">
              Quick-calculate your injection volume. For the full calculator, visit the dedicated page.
            </p>
          </div>

          <div className="pg-calc" role="region" aria-label="Peptide reconstitution calculator">
            <div className="pg-calc__title">Reconstitution Calculator</div>

            <div className="pg-calc__group">
              <label className="pg-calc__label" htmlFor="home-peptide-amount">Peptide Amount</label>
              <div className="pg-calc__row">
                <input
                  className="pg-calc__input"
                  type="number"
                  id="home-peptide-amount"
                  min="0"
                  step="any"
                  placeholder="e.g. 5"
                  value={peptideAmt}
                  onChange={e => setPeptideAmt(e.target.value)}
                  data-testid="input-peptide-amount"
                />
                <select
                  className="pg-calc__select"
                  id="home-peptide-unit"
                  value={peptideUnit}
                  onChange={e => setPeptideUnit(e.target.value)}
                  aria-label="Peptide unit"
                >
                  <option value="mg">mg</option>
                  <option value="mcg">mcg</option>
                </select>
              </div>
              <span style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-faint)", marginTop: "var(--pg-space-1)", display: "block" }}>Total peptide in the vial</span>
            </div>

            <div className="pg-calc__group">
              <label className="pg-calc__label" htmlFor="home-bac-water">Bacteriostatic Water</label>
              <div className="pg-calc__row">
                <input
                  className="pg-calc__input"
                  type="number"
                  id="home-bac-water"
                  min="0"
                  step="any"
                  placeholder="e.g. 2"
                  value={bacWater}
                  onChange={e => setBacWater(e.target.value)}
                  data-testid="input-bac-water"
                />
                <span style={{ display: "flex", alignItems: "center", padding: "var(--pg-space-3) var(--pg-space-4)", background: "var(--pg-surface-offset)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-md)", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", whiteSpace: "nowrap" }}>mL</span>
              </div>
              <span style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-faint)", marginTop: "var(--pg-space-1)", display: "block" }}>Volume of BAC water to add</span>
            </div>

            <div className="pg-calc__group">
              <label className="pg-calc__label" htmlFor="home-desired-dose">Desired Dose</label>
              <div className="pg-calc__row">
                <input
                  className="pg-calc__input"
                  type="number"
                  id="home-desired-dose"
                  min="0"
                  step="any"
                  placeholder="e.g. 250"
                  value={doseAmt}
                  onChange={e => setDoseAmt(e.target.value)}
                  data-testid="input-desired-dose"
                  onKeyDown={e => e.key === "Enter" && handleCalculate()}
                />
                <select
                  className="pg-calc__select"
                  id="home-dose-unit"
                  value={doseUnit}
                  onChange={e => setDoseUnit(e.target.value)}
                  aria-label="Dose unit"
                >
                  <option value="mcg">mcg</option>
                  <option value="mg">mg</option>
                </select>
              </div>
              <span style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-faint)", marginTop: "var(--pg-space-1)", display: "block" }}>Amount per injection</span>
            </div>

            <button
              className="pg-btn pg-btn--primary pg-calc__btn"
              onClick={handleCalculate}
              data-testid="button-calculate"
            >
              Calculate Injection Volume
            </button>

            {calcResult && (
              <div className="pg-calc__results pg-calc__results--visible" aria-live="polite" data-testid="calc-results">
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Dose Volume</span>
                  <span className="pg-calc__result-value" data-testid="result-volume">{calcResult.volume}</span>
                </div>
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Syringe Units (U-100)</span>
                  <span className="pg-calc__result-value" data-testid="result-units">{calcResult.units}</span>
                </div>
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Total Doses</span>
                  <span className="pg-calc__result-value" data-testid="result-doses">{calcResult.doses}</span>
                </div>
              </div>
            )}

            {calcError && (
              <div
                role="alert"
                style={{ marginTop: "var(--pg-space-4)", padding: "var(--pg-space-3) var(--pg-space-4)", background: "var(--pg-error-highlight)", border: "1px solid var(--pg-error)", borderRadius: "var(--pg-radius-md)", fontSize: "var(--pg-text-sm)", color: "var(--pg-error)" }}
                data-testid="calc-error"
              >
                Please enter valid positive values in all fields.
              </div>
            )}
          </div>

          <div style={{ textAlign: "center", marginTop: "var(--pg-space-8)" }}>
            <Link href="/calculator" className="pg-btn pg-btn--ghost" data-testid="link-full-calculator">
              Open Full Calculator
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" aria-hidden="true"><polyline points="9 18 15 12 9 6"/></svg>
            </Link>
          </div>
        </div>
      </section>

      {/* FAQ Section */}
      <section className="pg-section" aria-labelledby="faq-heading">
        <div className="pg-container pg-container--narrow">
          <div className="pg-section-header">
            <span className="pg-section-header__label">Common Questions</span>
            <h2 className="pg-section-header__title" id="faq-heading">Frequently Asked Questions</h2>
          </div>
          <div>
            {faqs.map((faq, i) => (
              <FAQItem key={i} question={faq.question} answer={faq.answer} />
            ))}
          </div>
        </div>
      </section>
    </PublicLayout>
  );
}
