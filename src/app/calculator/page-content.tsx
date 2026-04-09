"use client";

import { useState } from "react";
import PublicLayout from "@/components/public-layout";

export default function CalculatorPage() {
  const [peptideAmt, setPeptideAmt] = useState("");
  const [peptideUnit, setPeptideUnit] = useState("mg");
  const [bacWater, setBacWater] = useState("");
  const [doseAmt, setDoseAmt] = useState("");
  const [doseUnit, setDoseUnit] = useState("mcg");
  const [result, setResult] = useState<{
    volume: string; units: string; doses: string; concentration: string;
  } | null>(null);
  const [error, setError] = useState(false);

  function calculate() {
    const pa = parseFloat(peptideAmt);
    const bw = parseFloat(bacWater);
    const da = parseFloat(doseAmt);
    if (isNaN(pa) || isNaN(bw) || isNaN(da) || pa <= 0 || bw <= 0 || da <= 0) {
      setError(true);
      setResult(null);
      return;
    }
    setError(false);
    const totalMcg = peptideUnit === "mg" ? pa * 1000 : pa;
    const doseMcg = doseUnit === "mg" ? da * 1000 : da;
    const concentration = totalMcg / bw; // mcg/mL
    const vol = doseMcg / concentration;
    const units = vol * 100;
    const doses = totalMcg / doseMcg;
    if (!isFinite(vol) || vol <= 0) {
      setError(true);
      setResult(null);
      return;
    }

    function fmt(n: number, decimals: number) {
      return n.toLocaleString("en-US", {
        minimumFractionDigits: decimals,
        maximumFractionDigits: decimals,
      });
    }

    setResult({
      concentration: fmt(concentration, 2) + " mcg/mL (" + fmt(concentration / 1000, 4) + " mg/mL)",
      volume: fmt(vol, 3) + " mL",
      units: fmt(units, 1) + " IU",
      doses: fmt(doses, 1) + " doses",
    });
  }

  return (
    <PublicLayout>
      {/* Hero */}
      <section className="pg-hero" style={{ paddingBlock: "clamp(3rem, 6vw, 5rem)" }}>
        <div className="pg-container pg-container--narrow" style={{ textAlign: "center" }}>
          <div className="pg-hero__label">
            <svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" fill="none" viewBox="0 0 24 24" stroke="currentColor" strokeWidth="2.5" aria-hidden="true">
              <path d="M9 3H5a2 2 0 0 0-2 2v4m6-6h10a2 2 0 0 1 2 2v4M9 3v18m0 0h10a2 2 0 0 0 2-2v-4M9 21H5a2 2 0 0 1-2-2v-4m0 0h18"/>
            </svg>
            Dosage Tool
          </div>
          <h1 className="pg-hero__title" style={{ margin: "0 auto var(--pg-space-4)" }}>
            Peptide Reconstitution Calculator
          </h1>
          <p className="pg-hero__subtitle" style={{ margin: "0 auto" }}>
            Enter your peptide details to calculate exact injection volumes, syringe units, and total doses per vial.
          </p>
        </div>
      </section>

      {/* Calculator Section */}
      <section className="pg-section" style={{ paddingTop: "var(--pg-space-4)" }}>
        <div className="pg-container pg-container--narrow">
          <div className="pg-calc" id="calculator">
            <div className="pg-calc__title">Reconstitution Calculator</div>

            {/* Group 1: Total Peptide Amount */}
            <div className="pg-calc__group">
              <label className="pg-calc__label" htmlFor="peptideAmt">Total Peptide Amount</label>
              <div className="pg-calc__row">
                <input
                  className="pg-calc__input"
                  type="number"
                  id="peptideAmt"
                  placeholder="e.g. 10"
                  min="0"
                  step="any"
                  value={peptideAmt}
                  onChange={e => setPeptideAmt(e.target.value)}
                  onKeyDown={e => e.key === "Enter" && calculate()}
                  data-testid="input-peptide-amount"
                />
                <select
                  className="pg-calc__select"
                  id="peptideUnit"
                  value={peptideUnit}
                  onChange={e => setPeptideUnit(e.target.value)}
                  aria-label="Peptide unit"
                >
                  <option value="mg">mg</option>
                  <option value="mcg">mcg</option>
                </select>
              </div>
            </div>

            {/* Group 2: Bacteriostatic Water */}
            <div className="pg-calc__group">
              <label className="pg-calc__label" htmlFor="bacWater">Bacteriostatic Water Added</label>
              <div className="pg-calc__row">
                <input
                  className="pg-calc__input"
                  type="number"
                  id="bacWater"
                  placeholder="e.g. 2"
                  min="0"
                  step="any"
                  value={bacWater}
                  onChange={e => setBacWater(e.target.value)}
                  onKeyDown={e => e.key === "Enter" && calculate()}
                  data-testid="input-bac-water"
                />
                <span style={{ display: "flex", alignItems: "center", padding: "var(--pg-space-3) var(--pg-space-4)", background: "var(--pg-surface-offset)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-md)", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", whiteSpace: "nowrap" }}>
                  mL
                </span>
              </div>
            </div>

            {/* Group 3: Desired Dose */}
            <div className="pg-calc__group">
              <label className="pg-calc__label" htmlFor="doseAmt">Desired Dose Per Injection</label>
              <div className="pg-calc__row">
                <input
                  className="pg-calc__input"
                  type="number"
                  id="doseAmt"
                  placeholder="e.g. 250"
                  min="0"
                  step="any"
                  value={doseAmt}
                  onChange={e => setDoseAmt(e.target.value)}
                  onKeyDown={e => e.key === "Enter" && calculate()}
                  data-testid="input-dose-amount"
                />
                <select
                  className="pg-calc__select"
                  id="doseUnit"
                  value={doseUnit}
                  onChange={e => setDoseUnit(e.target.value)}
                  aria-label="Dose unit"
                >
                  <option value="mcg">mcg</option>
                  <option value="mg">mg</option>
                </select>
              </div>
            </div>

            {/* Calculate Button */}
            <button
              className="pg-btn pg-btn--primary pg-calc__btn"
              onClick={calculate}
              data-testid="button-calculate"
            >
              Calculate
            </button>

            {/* Results */}
            {result && (
              <div className="pg-calc__results pg-calc__results--visible" aria-live="polite" data-testid="calc-results">
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Concentration</span>
                  <span className="pg-calc__result-value" data-testid="result-concentration">{result.concentration}</span>
                </div>
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Volume Per Injection</span>
                  <span className="pg-calc__result-value" data-testid="result-volume">{result.volume}</span>
                </div>
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Syringe Units (U-100)</span>
                  <span className="pg-calc__result-value" data-testid="result-units">{result.units}</span>
                </div>
                <div className="pg-calc__result-item">
                  <span className="pg-calc__result-label">Total Doses Per Vial</span>
                  <span className="pg-calc__result-value" data-testid="result-doses">{result.doses}</span>
                </div>
              </div>
            )}

            {error && (
              <div
                role="alert"
                data-testid="calc-error"
                style={{ marginTop: "var(--pg-space-4)", padding: "var(--pg-space-3) var(--pg-space-4)", background: "var(--pg-error-highlight)", border: "1px solid var(--pg-error)", borderRadius: "var(--pg-radius-md)", fontSize: "var(--pg-text-sm)", color: "var(--pg-error)" }}
              >
                Please enter valid positive values in all fields.
              </div>
            )}
          </div>
        </div>
      </section>

      {/* How It Works */}
      <section className="pg-section" style={{ background: "var(--pg-surface-2)", borderTop: "1px solid var(--pg-divider)", borderBottom: "1px solid var(--pg-divider)" }}>
        <div className="pg-container pg-container--narrow">
          <div className="pg-section-header">
            <span className="pg-section-header__label">The Math</span>
            <h2 className="pg-section-header__title">How It Works</h2>
            <p className="pg-section-header__desc">Four straightforward calculations convert your vial size and desired dose into precise injection instructions.</p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(260px, 1fr))", gap: "var(--pg-space-4)", marginBottom: "var(--pg-space-8)" }}>
            {[
              {
                step: "1",
                title: "Concentration",
                formula: "Total Peptide ÷ BAC Water Volume",
                desc: "Dividing the total peptide in micrograms by the volume of BAC water gives you the concentration in mcg per mL.",
              },
              {
                step: "2",
                title: "Dose Volume",
                formula: "Desired Dose ÷ Concentration",
                desc: "Your desired dose in mcg divided by the concentration tells you exactly how many milliliters to draw.",
              },
              {
                step: "3",
                title: "Syringe Units (U-100)",
                formula: "Dose Volume × 100",
                desc: "A U-100 insulin syringe holds 100 units per mL, so multiplying your dose volume by 100 gives the unit marking to draw to.",
              },
              {
                step: "4",
                title: "Total Doses Per Vial",
                formula: "Total Peptide ÷ Desired Dose",
                desc: "Dividing total peptide by your desired dose shows how many complete injections a single vial provides.",
              },
            ].map(card => (
              <div
                key={card.step}
                style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)" }}
              >
                <div style={{ display: "inline-flex", alignItems: "center", justifyContent: "center", width: 28, height: 28, borderRadius: "var(--pg-radius-full)", background: "var(--pg-primary)", color: "var(--pg-text-inverse)", fontSize: "var(--pg-text-xs)", fontWeight: 700, marginBottom: "var(--pg-space-3)" }}>
                  {card.step}
                </div>
                <div style={{ fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-sm)", fontWeight: 600, color: "var(--pg-text)", marginBottom: "var(--pg-space-2)" }}>{card.title}</div>
                <div style={{ fontFamily: "monospace", fontSize: "var(--pg-text-xs)", color: "var(--pg-primary)", background: "var(--pg-primary-subtle)", borderRadius: "var(--pg-radius-sm)", padding: "var(--pg-space-2) var(--pg-space-3)", marginBottom: "var(--pg-space-2)" }}>{card.formula}</div>
                <p style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-muted)", lineHeight: 1.5 }}>{card.desc}</p>
              </div>
            ))}
          </div>

          {/* Worked Example */}
          <div style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-primary-highlight)", borderLeft: "4px solid var(--pg-primary)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-6)" }}>
            <div style={{ fontSize: "var(--pg-text-xs)", fontWeight: 700, textTransform: "uppercase", letterSpacing: "0.08em", color: "var(--pg-primary)", marginBottom: "var(--pg-space-3)" }}>
              Worked Example — BPC-157 10 mg Vial
            </div>
            <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.7 }}>
              You have a <strong style={{ color: "var(--pg-text)" }}>10 mg vial of BPC-157</strong> and add <strong style={{ color: "var(--pg-text)" }}>3 mL of BAC water</strong>. Your target dose is <strong style={{ color: "var(--pg-text)" }}>250 mcg</strong>.
            </p>
            <br />
            <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.7 }}>
              <strong style={{ color: "var(--pg-text)" }}>Step 1 — Concentration:</strong> 10,000 mcg ÷ 3 mL = <strong style={{ color: "var(--pg-text)" }}>3,333.33 mcg/mL</strong>
            </p>
            <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.7 }}>
              <strong style={{ color: "var(--pg-text)" }}>Step 2 — Dose Volume:</strong> 250 ÷ 3,333.33 = <strong style={{ color: "var(--pg-text)" }}>0.075 mL</strong>
            </p>
            <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.7 }}>
              <strong style={{ color: "var(--pg-text)" }}>Step 3 — Syringe Units:</strong> 0.075 × 100 = <strong style={{ color: "var(--pg-text)" }}>7.5 units</strong> on a U-100 syringe
            </p>
            <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.7 }}>
              <strong style={{ color: "var(--pg-text)" }}>Step 4 — Total Doses:</strong> 10,000 ÷ 250 = <strong style={{ color: "var(--pg-text)" }}>40 doses</strong> per vial
            </p>
          </div>
        </div>
      </section>

      {/* Tips Section */}
      <section className="pg-section">
        <div className="pg-container">
          <div className="pg-section-header">
            <span className="pg-section-header__label">Best Practices</span>
            <h2 className="pg-section-header__title">Reconstitution Tips</h2>
            <p className="pg-section-header__desc">Practical guidance to ensure accurate dosing and preserve peptide integrity.</p>
          </div>

          <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(280px, 1fr))", gap: "var(--pg-space-5)" }}>
            {[
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/></svg>,
                title: "Always Use Bacteriostatic Water",
                text: "BAC water contains 0.9% benzyl alcohol which prevents microbial growth. It extends the usable life of your reconstituted peptide to 25–30 days when refrigerated.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><path d="M10 2v7.527a2 2 0 0 1-.211.896L4.72 19.303A2 2 0 0 0 6.487 22h11.026a2 2 0 0 0 1.768-2.697l-5.07-8.88A2 2 0 0 1 14 9.527V2"/><path d="M8.5 2h7"/></svg>,
                title: "Never Shake the Vial",
                text: "Vigorous shaking can denature peptide molecules. Instead, gently roll the vial between your palms or swirl slowly until the powder dissolves completely.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="16" y2="10"/><line x1="8" y1="14" x2="12" y2="14"/></svg>,
                title: "Aim at the Glass Wall",
                text: "When injecting BAC water, angle the needle so the stream runs down the inside glass wall rather than directly onto the peptide powder cake.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><polyline points="20 6 9 17 4 12"/></svg>,
                title: "Label Every Vial",
                text: "Write the reconstitution date and concentration on each vial immediately after mixing. This is essential for tracking expiry and calculating accurate doses.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>,
                title: "Don't Freeze Reconstituted Solutions",
                text: "Once mixed with BAC water, never freeze the solution. Ice crystals can break peptide chains. Only lyophilized powder can be safely frozen.",
              },
              {
                icon: <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" aria-hidden="true"><circle cx="12" cy="12" r="10"/><polyline points="12 6 12 12 16 14"/></svg>,
                title: "Check Expiry",
                text: "Discard reconstituted solutions after 25–30 days even if liquid remains. Also discard if the solution appears cloudy, discoloured, or contains particles.",
              },
            ].map((tip, i) => (
              <div
                key={i}
                style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)", display: "flex", gap: "var(--pg-space-4)", alignItems: "flex-start" }}
              >
                <div style={{ flexShrink: 0, width: 36, height: 36, borderRadius: "var(--pg-radius-md)", background: "var(--pg-primary-subtle)", color: "var(--pg-primary)", display: "flex", alignItems: "center", justifyContent: "center" }}>
                  <span style={{ width: 18, height: 18, display: "flex" }}>{tip.icon}</span>
                </div>
                <div>
                  <div style={{ fontSize: "var(--pg-text-sm)", fontWeight: 600, color: "var(--pg-text)", marginBottom: "var(--pg-space-1)" }}>{tip.title}</div>
                  <p style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-muted)", lineHeight: 1.6 }}>{tip.text}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </PublicLayout>
  );
}
