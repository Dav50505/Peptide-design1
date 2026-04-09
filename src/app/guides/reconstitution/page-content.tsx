"use client";

import Link from "next/link";
import PublicLayout from "@/components/public-layout";

export default function GuideReconstitutionPage() {
  function scrollTo(id: string) {
    document.getElementById(id)?.scrollIntoView({ behavior: "smooth" });
  }

  const steps = [
    {
      num: "1",
      title: "Wash Your Hands",
      desc: "Wash with soap and water for a minimum of 20 seconds. Dry thoroughly with a clean towel. Alternatively, use medical-grade nitrile gloves if available. This step is non-negotiable — contamination introduced at this stage cannot be corrected later.",
    },
    {
      num: "2",
      title: "Clean Both Vial Stoppers",
      desc: "Use a fresh alcohol swab to wipe the rubber stopper (septum) on top of the peptide vial. Use a second swab to clean the stopper on the BAC water vial. Allow both stoppers to air-dry for 15–20 seconds. Do not fan or blow on them to speed drying — this can reintroduce contaminants.",
    },
    {
      num: "3",
      title: "Determine Your Water Volume",
      desc: "Calculate how much BAC water to add based on the desired concentration (see the Concentration Math section below). A common example: adding 2.5 mL to a 5 mg vial yields 2 mg/mL (2,000 mcg/mL). Decide your target concentration before drawing the water.",
    },
    {
      num: "4",
      title: "Draw Up BAC Water",
      desc: "Insert your drawing syringe needle through the clean stopper of the BAC water vial. Invert the vial and withdraw the required volume. Once you have the correct amount, hold the syringe needle-up and tap the barrel to bring any air bubbles to the top. Push the plunger gently until the bubbles are expelled and liquid appears at the needle tip.",
    },
    {
      num: "5",
      title: "Inject Water Against the Glass Wall",
      desc: "Insert the needle through the cleaned stopper of the peptide vial at a slight angle so the needle tip is positioned near the inside glass wall. Slowly depress the plunger, directing the stream of water to run down the glass — not directly onto the powder cake. This slow, angled approach minimises mechanical stress on the peptide chains. Take 20–30 seconds to add the full volume.",
    },
    {
      num: "6",
      title: "Swirl Gently — Never Shake",
      desc: "After removing the needle, gently roll the vial between your palms or slowly swirl it in a circular motion. The powder should gradually dissolve and the solution should become clear and colourless. If some powder remains after 30 seconds of swirling, allow the vial to sit for 2–3 minutes and swirl again. Do not vortex or shake vigorously — shaking can denature peptide molecules.",
    },
    {
      num: "7",
      title: "Inspect the Solution",
      desc: "Hold the vial up to a light source and examine the solution carefully. It should be completely clear, with no visible particles, cloudiness, or unusual colour. If the solution is milky, cloudy, or contains floating particles, do not use it.",
    },
    {
      num: "8",
      title: "Label the Vial",
      desc: 'Write the reconstitution date and the concentration on the vial or on a piece of medical tape. For example: "BPC-157 · 2 mg/mL · Reconstituted 2025-07-01 · Discard by 2025-07-31." This information is essential for safe, accurate dosing.',
    },
    {
      num: "9",
      title: "Refrigerate Immediately",
      desc: "Place the vial in the refrigerator at 2–8°C. Lay it on its side or stand it upright — either is acceptable. Do not freeze. The vial is now ready for use for the next 25–30 days.",
    },
  ];

  return (
    <PublicLayout>
      {/* Guide Hero */}
      <section style={{ paddingTop: "var(--pg-space-12)", paddingBottom: "var(--pg-space-8)", background: "var(--pg-surface-2)", borderBottom: "1px solid var(--pg-divider)" }}>
        <div className="pg-container pg-container--narrow">
          <div style={{ display: "flex", gap: "var(--pg-space-2)", fontSize: "var(--pg-text-xs)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-4)" }}>
            <Link href="/" style={{ color: "var(--pg-primary)", textDecoration: "none" }}>Home</Link>
            <span>/</span>
            <span>Guides</span>
            <span>/</span>
            <span>Reconstitution Guide</span>
          </div>
          <div style={{ display: "inline-flex", alignItems: "center", padding: "var(--pg-space-1) var(--pg-space-4)", background: "var(--pg-primary-subtle)", color: "var(--pg-primary)", fontSize: "var(--pg-text-xs)", fontWeight: 600, borderRadius: "var(--pg-radius-full)", marginBottom: "var(--pg-space-4)" }}>
            Step-by-Step
          </div>
          <h1 style={{ fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-2xl)", fontWeight: 700, color: "var(--pg-text)", marginBottom: "var(--pg-space-3)", letterSpacing: "-0.01em" }}>
            How to Reconstitute Peptides
          </h1>
          <p style={{ fontSize: "var(--pg-text-base)", color: "var(--pg-text-muted)", maxWidth: 640 }}>
            A complete walkthrough of peptide reconstitution: what supplies you need, why bacteriostatic water is used, how to perform the mix correctly, and how to calculate the resulting concentration.
          </p>
        </div>
      </section>

      {/* Guide Body */}
      <div style={{ paddingBlock: "var(--pg-space-10)" }}>
        <div className="pg-container pg-container--narrow">
          <div className="pg-guide-content">

            {/* TOC */}
            <div style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)", marginBottom: "var(--pg-space-8)" }}>
              <p style={{ fontSize: "var(--pg-text-xs)", fontWeight: 700, textTransform: "uppercase", letterSpacing: "0.07em", color: "var(--pg-text-faint)", marginBottom: "var(--pg-space-3)" }}>Contents</p>
              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(280px, 1fr))", gap: "var(--pg-space-1)" }}>
                {[
                  { id: "what-you-need", label: "1. What You Need" },
                  { id: "why-bac-water", label: "2. Why Bacteriostatic Water?" },
                  { id: "step-by-step", label: "3. Step-by-Step Process" },
                  { id: "concentration-math", label: "4. Concentration Math" },
                  { id: "common-mistakes", label: "5. Common Mistakes" },
                  { id: "after-reconstitution", label: "6. After Reconstitution" },
                  { id: "calculator-link", label: "7. Use the Calculator" },
                ].map(s => (
                  <button
                    key={s.id}
                    onClick={() => scrollTo(s.id)}
                    style={{ background: "none", border: "none", textAlign: "left", cursor: "pointer", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", padding: "var(--pg-space-1) 0" }}
                  >
                    {s.label}
                  </button>
                ))}
              </div>
            </div>

            {/* 1. What You Need */}
            <section id="what-you-need">
              <h2>1. What You Need</h2>
              <p>Before you begin, assemble all supplies on a clean, dry surface. Having everything within reach before you start minimises the risk of setting down a syringe in an unsterile spot mid-process.</p>

              <ul style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(220px, 1fr))", gap: "var(--pg-space-3)", marginBottom: "var(--pg-space-6)", listStyle: "none", padding: 0 }}>
                {[
                  { label: "Peptide Vial", desc: "The sealed glass vial containing lyophilized (freeze-dried) peptide powder. Confirm the label matches what you intend to use." },
                  { label: "Bacteriostatic Water (BAC Water)", desc: "Sterile water with 0.9% benzyl alcohol. Sold in multi-dose vials. Do not substitute with sterile water or saline for multi-day use." },
                  { label: "Drawing Syringe", desc: "A 1–3 mL syringe used to measure and transfer BAC water into the peptide vial. Use a separate syringe from your dosing syringe." },
                  { label: "Insulin Syringe (U-100)", desc: "Used for measuring and administering individual doses from the reconstituted solution. Have enough for one per injection." },
                  { label: "Alcohol Swabs", desc: "70% isopropyl alcohol swabs for disinfecting vial stoppers before each puncture. Have at least two ready." },
                  { label: "Marker & Label", desc: "To record the reconstitution date and concentration directly on the vial." },
                ].map((item, i) => (
                  <li key={i} style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-4)", display: "flex", gap: "var(--pg-space-3)", alignItems: "flex-start" }}>
                    <svg style={{ flexShrink: 0, width: 18, height: 18, color: "var(--pg-primary)", marginTop: 2 }} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true">
                      <polyline points="20 6 9 17 4 12"/>
                    </svg>
                    <div style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.5 }}>
                      <strong style={{ display: "block", color: "var(--pg-text)", marginBottom: "var(--pg-space-1)" }}>{item.label}</strong>
                      {item.desc}
                    </div>
                  </li>
                ))}
              </ul>
            </section>

            {/* 2. Why BAC Water? */}
            <section id="why-bac-water">
              <h2>2. Why Bacteriostatic Water?</h2>
              <p>Bacteriostatic water (BAC water) is the standard solvent for peptide reconstitution because it contains <strong>0.9% benzyl alcohol</strong> by volume. Benzyl alcohol is a recognised antimicrobial preservative that inhibits the growth of bacteria, fungi, and other microorganisms within the solution. This is critically important for multi-dose vials — every time you insert a needle to draw a dose, there is a small risk of introducing microbial contamination.</p>
              <p>Without benzyl alcohol, even a sterile solution can develop microbial growth within 24–48 hours of the first puncture. BAC water extends the safe usable life of a reconstituted peptide solution to approximately <strong>25–30 days</strong> when refrigerated at 2–8°C.</p>
              <p>Plain sterile water (WFI — water for injection) contains no preservative and is intended for single-dose use only. For convenience, safety, and stability over the course of a protocol, BAC water is the correct choice for multi-dose peptide vials.</p>

              <div className="pg-note-box">
                <p className="pg-note-box__title">Benzyl Alcohol Allergy</p>
                <p>A small number of people have sensitivities to benzyl alcohol. If you are aware of such a sensitivity, consult a healthcare professional before using BAC water. Single-use sterile water vials can be an alternative, but require a fresh vial for each injection.</p>
              </div>
            </section>

            {/* 3. Step-by-Step Process */}
            <section id="step-by-step">
              <h2>3. Step-by-Step Process</h2>
              <p>Follow these steps in order. Take your time — rushed technique is the primary cause of errors.</p>

              <ol style={{ listStyle: "none", padding: 0, display: "flex", flexDirection: "column", gap: 0, position: "relative", marginBottom: "var(--pg-space-6)" }}>
                <div style={{ position: "absolute", left: 15, top: 32, bottom: 32, width: 2, background: "var(--pg-divider)" }} aria-hidden="true" />
                {steps.map((step, i) => (
                  <li key={i} style={{ display: "flex", gap: "var(--pg-space-5)", position: "relative", paddingBottom: i === steps.length - 1 ? 0 : "var(--pg-space-6)", alignItems: "flex-start" }}>
                    <span style={{ flexShrink: 0, width: 32, height: 32, background: "var(--pg-primary)", color: "var(--pg-text-inverse)", borderRadius: "50%", display: "flex", alignItems: "center", justifyContent: "center", fontSize: "var(--pg-text-sm)", fontWeight: 700, position: "relative", zIndex: 1, boxShadow: "0 0 0 4px var(--pg-bg)" }}>
                      {step.num}
                    </span>
                    <div style={{ paddingTop: "var(--pg-space-1)" }}>
                      <h4 style={{ fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-base)", fontWeight: 700, color: "var(--pg-text)", marginBottom: "var(--pg-space-2)" }}>{step.title}</h4>
                      <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.65 }}>{step.desc}</p>
                    </div>
                  </li>
                ))}
              </ol>
            </section>

            {/* 4. Concentration Math */}
            <section id="concentration-math">
              <h2>4. Concentration Math</h2>
              <p>Getting the concentration right is the most mathematically important step. The formula is simple.</p>

              <div style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-xl)", padding: "var(--pg-space-6)", marginBottom: "var(--pg-space-6)" }}>
                <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)" }}>The formula for concentration is:</p>
                <div style={{ background: "var(--pg-surface-2)", borderRadius: "var(--pg-radius-md)", padding: "var(--pg-space-4) var(--pg-space-6)", marginBlock: "var(--pg-space-4)", textAlign: "center", fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-lg)", fontWeight: 700, color: "var(--pg-text)" }}>
                  Concentration = <span style={{ color: "var(--pg-primary)" }}>Total Peptide</span> ÷ <span style={{ color: "var(--pg-primary)" }}>Water Volume</span>
                </div>
                <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)" }}>Where concentration is in mcg/mL, total peptide is in mcg, and water volume is in mL.</p>

                <div style={{ background: "var(--pg-primary-subtle)", border: "1px solid var(--pg-primary-highlight)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)", marginTop: "var(--pg-space-5)" }}>
                  <p style={{ fontWeight: 700, fontSize: "var(--pg-text-sm)", color: "var(--pg-primary)", textTransform: "uppercase", letterSpacing: "0.06em", marginBottom: "var(--pg-space-3)" }}>Worked Example — 5 mg Vial</p>
                  <ol style={{ paddingLeft: "var(--pg-space-5)" }}>
                    <li style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-2)", lineHeight: 1.6 }}><strong style={{ color: "var(--pg-text)" }}>Start with the vial:</strong> 5 mg of peptide = 5,000 mcg total</li>
                    <li style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-2)", lineHeight: 1.6 }}><strong style={{ color: "var(--pg-text)" }}>Choose your water volume:</strong> Adding 2.5 mL of BAC water</li>
                    <li style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-2)", lineHeight: 1.6 }}><strong style={{ color: "var(--pg-text)" }}>Calculate:</strong> 5,000 mcg ÷ 2.5 mL = <strong style={{ color: "var(--pg-text)" }}>2,000 mcg/mL (2 mg/mL)</strong></li>
                    <li style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", marginBottom: "var(--pg-space-2)", lineHeight: 1.6 }}><strong style={{ color: "var(--pg-text)" }}>To dose 250 mcg:</strong> 250 ÷ 2,000 = 0.125 mL = <strong style={{ color: "var(--pg-text)" }}>12.5 units on a U-100 syringe</strong></li>
                    <li style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.6 }}><strong style={{ color: "var(--pg-text)" }}>To dose 500 mcg:</strong> 500 ÷ 2,000 = 0.25 mL = <strong style={{ color: "var(--pg-text)" }}>25 units on a U-100 syringe</strong></li>
                  </ol>
                </div>
              </div>
            </section>

            {/* 5. Common Mistakes */}
            <section id="common-mistakes">
              <h2>5. Common Mistakes</h2>
              <p>Most reconstitution errors fall into a small number of recurring categories. Understanding these in advance makes them easy to avoid.</p>

              <div style={{ display: "flex", flexDirection: "column", gap: "var(--pg-space-3)", marginBottom: "var(--pg-space-6)" }}>
                {[
                  { title: "Shaking the Vial", problem: "Vigorous shaking applies mechanical force that can denature (unfold and inactivate) fragile peptide molecules. It also introduces air bubbles that make accurate dosing difficult.", fix: "Always swirl or roll gently instead" },
                  { title: "Too Little Water (Too High Concentration)", problem: "Adding very little BAC water results in a highly concentrated solution where small measurement errors produce large dose errors.", fix: "Use enough water to make doses fall in the 0.05–0.25 mL range" },
                  { title: "Too Much Water (Too Low Concentration)", problem: "Adding excessive water means each dose requires a much larger injection volume — uncomfortable for subcutaneous injections.", fix: "Keep the final solution volume to 1–5 mL per vial" },
                  { title: "Injecting Water Directly onto the Powder", problem: "Shooting water straight at the lyophilized cake causes it to foam and may damage the peptide structure.", fix: "Aim the water stream at the inner glass wall of the vial" },
                  { title: "Freezing Reconstituted Solution", problem: "Once a peptide has been reconstituted in BAC water, it must not be frozen. Ice crystals can physically break peptide chains.", fix: "Only the lyophilized powder may be frozen; solutions stay at 2–8°C" },
                  { title: "Not Labelling the Vial", problem: "Without a recorded reconstitution date and concentration, it becomes impossible to know how old the solution is or how to accurately calculate each dose.", fix: "Label every vial immediately after reconstitution" },
                ].map((mistake, i) => (
                  <div key={i} style={{ display: "grid", gridTemplateColumns: "auto 1fr", gap: "var(--pg-space-4)", background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-4) var(--pg-space-5)", alignItems: "flex-start" }}>
                    <div style={{ width: 36, height: 36, background: "var(--pg-error-highlight)", color: "var(--pg-error)", borderRadius: "var(--pg-radius-md)", display: "flex", alignItems: "center", justifyContent: "center", flexShrink: 0 }}>
                      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2.5" strokeLinecap="round" style={{ width: 18, height: 18 }} aria-hidden="true">
                        <line x1="18" y1="6" x2="6" y2="18"/>
                        <line x1="6" y1="6" x2="18" y2="18"/>
                      </svg>
                    </div>
                    <div>
                      <p style={{ fontWeight: 700, fontSize: "var(--pg-text-sm)", color: "var(--pg-text)", marginBottom: "var(--pg-space-1)" }}>{mistake.title}</p>
                      <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.5 }}>{mistake.problem}</p>
                      <p style={{ fontSize: "var(--pg-text-xs)", fontWeight: 600, color: "var(--pg-success)", marginTop: "var(--pg-space-1)" }}>→ {mistake.fix}</p>
                    </div>
                  </div>
                ))}
              </div>
            </section>

            {/* 6. After Reconstitution */}
            <section id="after-reconstitution">
              <h2>6. After Reconstitution</h2>
              <p>Proper handling after reconstitution is as important as the reconstitution process itself. Follow this checklist for every reconstituted vial.</p>

              <ul style={{ listStyle: "none", padding: 0, display: "flex", flexDirection: "column", gap: "var(--pg-space-3)", marginBottom: "var(--pg-space-6)" }}>
                {[
                  "Confirm the solution is clear, colourless, and free of particulates before the first use",
                  "Label the vial with peptide name, concentration (e.g., \"2 mg/mL\"), reconstitution date, and discard date (30 days out)",
                  "Store upright or on its side at 2–8°C — the back of a refrigerator shelf (not the door) is the most temperature-stable location",
                  "Wipe the stopper with a fresh alcohol swab before every draw and allow it to dry briefly",
                  "Use a fresh insulin syringe for each injection — never reuse a syringe",
                  "After the 25–30 day window has passed, discard the vial even if solution remains",
                  "Discard immediately if the solution becomes cloudy, changes colour, or contains visible particles at any point",
                  "Discard if the vial was accidentally left at room temperature for an extended period (more than a few hours)",
                ].map((item, i) => (
                  <li key={i} style={{ display: "flex", gap: "var(--pg-space-3)", alignItems: "flex-start", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.6 }}>
                    <span style={{ flexShrink: 0, width: 22, height: 22, background: "var(--pg-success-highlight)", color: "var(--pg-success)", borderRadius: "var(--pg-radius-sm)", display: "flex", alignItems: "center", justifyContent: "center", fontSize: "0.7rem", fontWeight: 700, marginTop: 1 }}>✓</span>
                    {item}
                  </li>
                ))}
              </ul>

              <div className="pg-note-box pg-note-box--warning">
                <p className="pg-note-box__title">⚠ When in Doubt, Throw It Out</p>
                <p>A reconstituted peptide solution that has been stored improperly, left too long, or shows any sign of contamination or degradation should always be discarded. The cost of replacing a vial is far lower than the risk of injecting a compromised solution. Never inject a solution that looks or smells unusual.</p>
              </div>
            </section>

            {/* 7. Calculator CTA */}
            <section id="calculator-link">
              <h2>7. Use the Calculator</h2>
              <p>The concentration and dose calculations above are straightforward, but it is easy to make arithmetic errors — especially when working across different units (mg, mcg, mL, syringe units). The PeptideGuide Dose Calculator handles all of this for you automatically.</p>
              <p>Enter three values — vial size, volume of BAC water added, and your target dose — and the calculator returns the exact volume in mL and the syringe units to draw.</p>

              <div style={{ background: "var(--pg-primary-subtle)", border: "1px solid var(--pg-primary-highlight)", borderRadius: "var(--pg-radius-xl)", padding: "var(--pg-space-6)", display: "flex", alignItems: "center", justifyContent: "space-between", gap: "var(--pg-space-6)", flexWrap: "wrap", marginTop: "var(--pg-space-8)" }}>
                <div>
                  <h3 style={{ fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-base)", fontWeight: 700, color: "var(--pg-text)", marginBottom: "var(--pg-space-1)" }}>Dose Calculator</h3>
                  <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)" }}>Enter vial size, water volume, and dose → get instant syringe unit readings. No arithmetic required.</p>
                </div>
                <Link href="/calculator" className="pg-btn pg-btn--primary" data-testid="link-open-calculator">
                  Open Calculator →
                </Link>
              </div>

              <div className="pg-note-box" style={{ marginTop: "var(--pg-space-6)" }}>
                <p className="pg-note-box__title">Educational Content Only</p>
                <p>All information on PeptideGuide is for educational reference only and does not constitute medical advice, a clinical recommendation, or a treatment protocol. Always consult a qualified healthcare professional before using any injectable compound.</p>
              </div>
            </section>

          </div>
        </div>
      </div>
    </PublicLayout>
  );
}
