"use client";

import Link from "next/link";
import PublicLayout from "@/components/public-layout";

export default function GuideBeginnersPage() {
  function scrollTo(id: string) {
    document.getElementById(id)?.scrollIntoView({ behavior: "smooth" });
  }

  const sections = [
    { id: "what-are-peptides", label: "1. What Are Peptides?" },
    { id: "how-they-work", label: "2. How Do Peptides Work?" },
    { id: "categories", label: "3. Major Categories" },
    { id: "how-supplied", label: "4. How Peptides Are Supplied" },
    { id: "reconstitution-basics", label: "5. Reconstitution Basics" },
    { id: "understanding-units", label: "6. Understanding Units" },
    { id: "syringe-types", label: "7. Syringe Types" },
    { id: "storage-guidelines", label: "8. Storage Guidelines" },
    { id: "safety", label: "9. Safety Considerations" },
    { id: "next-steps", label: "10. Next Steps" },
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
            <span>Beginner's Guide</span>
          </div>
          <div style={{ display: "inline-flex", alignItems: "center", padding: "var(--pg-space-1) var(--pg-space-4)", background: "var(--pg-primary-subtle)", color: "var(--pg-primary)", fontSize: "var(--pg-text-xs)", fontWeight: 600, borderRadius: "var(--pg-radius-full)", marginBottom: "var(--pg-space-4)" }}>
            Foundations
          </div>
          <h1 style={{ fontFamily: "var(--pg-font-display)", fontSize: "var(--pg-text-2xl)", fontWeight: 700, color: "var(--pg-text)", marginBottom: "var(--pg-space-3)", letterSpacing: "-0.01em" }}>
            Beginner's Guide to Peptides
          </h1>
          <p style={{ fontSize: "var(--pg-text-base)", color: "var(--pg-text-muted)", maxWidth: 640 }}>
            Everything you need to know before exploring peptide research: what peptides are, how they are categorised, how to read syringe markings, and what to consider regarding safety.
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
                {sections.map(s => (
                  <button
                    key={s.id}
                    onClick={() => scrollTo(s.id)}
                    style={{ background: "none", border: "none", textAlign: "left", cursor: "pointer", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", padding: "var(--pg-space-1) 0" }}
                    className="pg-toc-btn"
                  >
                    {s.label}
                  </button>
                ))}
              </div>
            </div>

            {/* 1. What Are Peptides? */}
            <section id="what-are-peptides">
              <h2>1. What Are Peptides?</h2>
              <p>Peptides are short chains of amino acids — the same building blocks that make up proteins. By convention, a peptide is typically defined as a chain containing between 2 and around 50 amino acids. Longer chains are classified as proteins. The term "peptide" covers an enormous range of molecules: from tiny dipeptides with just two amino acid units, all the way to larger chains that approach protein-level complexity.</p>
              <p>The human body naturally produces hundreds of peptides that serve as signalling molecules. Hormones like insulin, oxytocin, and glucagon are all peptides. Neuropeptides help regulate mood and pain perception. Antimicrobial peptides form part of innate immune defence. In short, peptides are already central to virtually every physiological process — they are not foreign to biology.</p>
              <p>In the context of research and this website, "peptides" typically refers to <strong>synthetic versions</strong> of naturally occurring sequences, or novel sequences designed to mimic natural activity. These are produced in laboratory settings, usually by solid-phase peptide synthesis, and supplied as lyophilized (freeze-dried) powder. They are studied for a wide range of purposes — though it is important to understand that most remain investigational, meaning they have not been fully evaluated or approved for use in humans.</p>
            </section>

            {/* 2. How Do Peptides Work? */}
            <section id="how-they-work">
              <h2>2. How Do Peptides Work?</h2>
              <p>Most peptides exert their effects by binding to specific receptors on cell surfaces. The receptor-binding process is often described using a "lock and key" analogy: the peptide (the key) has a shape that fits precisely into a particular receptor (the lock) on a target cell. When the peptide binds, it triggers a cellular response — a cascade of biochemical events that can influence protein synthesis, gene expression, enzyme activity, hormone release, or other processes.</p>
              <p>This mechanism explains why peptides tend to be highly specific. Because the binding site is so structurally precise, a given peptide typically activates only certain receptor types rather than causing broad, nonselective effects throughout the body. That specificity is part of what makes peptides attractive for research purposes: in theory, a well-designed peptide can target a narrow biological pathway.</p>
              <p>However, specificity also depends on the delivery method, dose, and the individual's existing biology. Factors like receptor density, competing endogenous signals, and metabolic clearance rates all affect how a peptide ultimately performs. In practice, responses can vary considerably between individuals, which is one reason why human research data is so important — and why animal study results cannot be directly applied to human use without further investigation.</p>
            </section>

            {/* 3. Major Categories */}
            <section id="categories">
              <h2>3. Major Categories</h2>
              <p>Peptides studied in research settings are typically grouped by their primary area of interest. The five major categories below cover the most commonly discussed compounds. Keep in mind that categorisation is a convenience — many peptides have overlapping or secondary effects.</p>

              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(240px, 1fr))", gap: "var(--pg-space-4)", marginBottom: "var(--pg-space-6)" }}>
                {[
                  { name: "Recovery & Tissue Repair", examples: "BPC-157 · TB-500", desc: "Peptides studied in preclinical models for wound healing, tendon and ligament repair, anti-inflammatory effects, and musculoskeletal recovery." },
                  { name: "Growth Hormone Secretagogues", examples: "CJC-1295 · Ipamorelin · GHRP-2 · GHRP-6", desc: "Peptides that stimulate the pituitary to release growth hormone. Studied for potential effects on body composition, sleep, and recovery." },
                  { name: "Metabolic / Weight Management", examples: "Semaglutide · Tirzepatide · Retatrutide", desc: "GLP-1 receptor agonists and dual/triple receptor agonists. Some are approved medications for type 2 diabetes and obesity management." },
                  { name: "Skin & Cosmetic", examples: "GHK-Cu · Melanotan II", desc: "Peptides studied in cosmetic applications. Safety profiles differ significantly between compounds." },
                  { name: "Hormonal Health", examples: "HCG · PT-141 · Kisspeptin", desc: "Peptides with effects on reproductive hormones, sexual function, and the hypothalamic-pituitary axis." },
                ].map((cat, i) => (
                  <div key={i} style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)" }}>
                    <p style={{ fontWeight: 700, fontSize: "var(--pg-text-sm)", color: "var(--pg-text)", marginBottom: "var(--pg-space-2)" }}>{cat.name}</p>
                    <p style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-primary)", fontWeight: 600, marginBottom: "var(--pg-space-3)" }}>{cat.examples}</p>
                    <p style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-muted)", lineHeight: 1.5 }}>{cat.desc}</p>
                  </div>
                ))}
              </div>

              <div className="pg-note-box">
                <p className="pg-note-box__title">Regulatory Status Varies Widely</p>
                <p>Within each category, individual compounds may have very different regulatory statuses. Semaglutide is an approved prescription drug; Melanotan II is not approved for any use. Always research the specific legal and safety status of each compound in your jurisdiction before taking any action.</p>
              </div>
            </section>

            {/* 4. How Peptides Are Supplied */}
            <section id="how-supplied">
              <h2>4. How Peptides Are Supplied</h2>
              <p>Research-grade peptides are almost universally supplied as <strong>lyophilized powder</strong> sealed inside small glass vials. Lyophilization (freeze-drying) removes virtually all moisture from the peptide, dramatically improving its stability during shipping and long-term storage compared to a liquid solution.</p>
              <p>The powder in a vial is fragile and should be handled with care. The vial has a rubber stopper (septum) through which reconstitution fluid is injected using a syringe. The septum is designed for multiple punctures but should always be wiped with an alcohol swab before each use to maintain sterility. Vials are typically available in sizes ranging from 2 mg to 10 mg of peptide content, though this varies by compound.</p>
              <p>When purchasing peptides, suppliers typically specify <strong>purity</strong> as a percentage (e.g., ≥98% purity by HPLC). Higher purity is generally preferable, but independent third-party testing certificates add meaningful confidence that the label matches the actual contents.</p>
            </section>

            {/* 5. Reconstitution Basics */}
            <section id="reconstitution-basics">
              <h2>5. Reconstitution Basics</h2>
              <p>Before a lyophilized peptide can be measured and administered, it must be reconstituted — dissolved in a suitable liquid to create a solution. The standard solvent is <strong>bacteriostatic water (BAC water)</strong>, which is sterile water containing a small amount of benzyl alcohol (0.9%). The benzyl alcohol acts as a preservative, inhibiting microbial growth and extending the usable life of the reconstituted solution to approximately 25–30 days when refrigerated.</p>
              <p>The amount of BAC water added determines the <strong>concentration</strong> of the final solution, which in turn determines how much liquid volume you draw into a syringe for each dose. This is a critical calculation — getting the concentration wrong means getting the dose wrong. For a complete step-by-step walkthrough with worked examples, see the{" "}
                <Link href="/guides/reconstitution" style={{ color: "var(--pg-primary)", fontWeight: 600 }}>Reconstitution Guide</Link>.
              </p>
              <p>Two important rules to remember: first, always add liquid to the powder (not the other way around), and aim the stream against the inside glass wall rather than directly onto the powder. Second, <strong>never shake the vial</strong> — shaking can introduce air bubbles and may mechanically disrupt peptide bonds. Swirling or rolling the vial gently between the palms is the correct technique.</p>
            </section>

            {/* 6. Understanding Units */}
            <section id="understanding-units">
              <h2>6. Understanding Units</h2>
              <p>One of the most common sources of confusion for newcomers is understanding the different units used to describe peptide quantities and doses. The table below explains each unit and where it is used.</p>

              <table style={{ width: "100%", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", overflow: "hidden", marginBottom: "var(--pg-space-6)", borderCollapse: "collapse" }}>
                <thead>
                  <tr>
                    <th style={{ background: "var(--pg-surface-2)", padding: "var(--pg-space-3) var(--pg-space-4)", fontSize: "var(--pg-text-xs)", fontWeight: 700, textAlign: "left", textTransform: "uppercase", letterSpacing: "0.04em" }}>Unit</th>
                    <th style={{ background: "var(--pg-surface-2)", padding: "var(--pg-space-3) var(--pg-space-4)", fontSize: "var(--pg-text-xs)", fontWeight: 700, textAlign: "left", textTransform: "uppercase", letterSpacing: "0.04em" }}>What It Measures</th>
                    <th style={{ background: "var(--pg-surface-2)", padding: "var(--pg-space-3) var(--pg-space-4)", fontSize: "var(--pg-text-xs)", fontWeight: 700, textAlign: "left", textTransform: "uppercase", letterSpacing: "0.04em" }}>When You'll See It</th>
                  </tr>
                </thead>
                <tbody>
                  {[
                    ["mg (milligram)", "Mass", "Vial size (e.g., \"5 mg vial\") and sometimes dose"],
                    ["mcg (microgram)", "Mass (1/1000 of a mg)", "Individual doses (e.g., \"250 mcg per injection\")"],
                    ["mL (millilitre)", "Liquid volume", "Volume of BAC water added; volume drawn into syringe"],
                    ["Units (U-100)", "Syringe graduation", "Markings on an insulin syringe (100 units = 1 mL)"],
                    ["IU (International Unit)", "Biological activity", "Some peptides like HCG and HGH use IU instead of mcg"],
                  ].map(([unit, measures, when], i) => (
                    <tr key={i}>
                      <td style={{ padding: "var(--pg-space-3) var(--pg-space-4)", fontSize: "var(--pg-text-sm)", color: "var(--pg-text)", fontWeight: 600, borderTop: "1px solid var(--pg-divider)" }}>{unit}</td>
                      <td style={{ padding: "var(--pg-space-3) var(--pg-space-4)", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", borderTop: "1px solid var(--pg-divider)" }}>{measures}</td>
                      <td style={{ padding: "var(--pg-space-3) var(--pg-space-4)", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", borderTop: "1px solid var(--pg-divider)" }}>{when}</td>
                    </tr>
                  ))}
                </tbody>
              </table>

              <div style={{ background: "var(--pg-primary-subtle)", border: "1px solid var(--pg-primary-highlight)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5) var(--pg-space-6)", marginBottom: "var(--pg-space-6)" }}>
                <p style={{ fontWeight: 700, fontSize: "var(--pg-text-sm)", color: "var(--pg-primary)", marginBottom: "var(--pg-space-3)", textTransform: "uppercase", letterSpacing: "0.05em" }}>Key Conversions</p>
                <div style={{ display: "flex", flexWrap: "wrap", gap: "var(--pg-space-4)", fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)" }}>
                  <span><strong style={{ color: "var(--pg-text)" }}>1 mg</strong> = 1,000 mcg</span>
                  <span><strong style={{ color: "var(--pg-text)" }}>1 mL</strong> = 100 units on a U-100 syringe</span>
                  <span><strong style={{ color: "var(--pg-text)" }}>1 unit (U-100)</strong> = 0.01 mL</span>
                </div>
              </div>

              <p>Applying these conversions: if you reconstitute a 5 mg (5,000 mcg) vial with 2.5 mL of BAC water, you get a concentration of 2,000 mcg/mL. A dose of 250 mcg would therefore require 0.125 mL, which is 12.5 units on a U-100 syringe. The{" "}
                <Link href="/calculator" style={{ color: "var(--pg-primary)", fontWeight: 600 }}>Dose Calculator</Link> automates this arithmetic.
              </p>
            </section>

            {/* 7. Syringe Types */}
            <section id="syringe-types">
              <h2>7. Syringe Types</h2>
              <p>The standard choice for subcutaneous peptide injections is an <strong>insulin syringe</strong>. These syringes are pre-attached with thin, short needles that make sub-Q injections comfortable and easy to manage. They are sold in two main sizes relevant to peptide use.</p>

              <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr", gap: "var(--pg-space-4)", marginBottom: "var(--pg-space-6)" }}>
                {[
                  { title: "1 mL U-100 Syringe", desc: "Holds up to 1 mL (100 units). Each graduation mark represents 1 unit (0.01 mL). Useful for larger volumes or when drawing doses above 0.5 mL. Scale reads 0 to 100 in 1-unit increments." },
                  { title: "0.5 mL U-100 Syringe", desc: "Holds up to 0.5 mL (50 units). Often has finer graduations — every 0.5 units — making it easier to measure small doses precisely. The preferred choice when your dose volume is below 0.5 mL." },
                ].map((s, i) => (
                  <div key={i} style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)" }}>
                    <p style={{ fontWeight: 700, fontSize: "var(--pg-text-sm)", color: "var(--pg-text)", marginBottom: "var(--pg-space-2)" }}>{s.title}</p>
                    <p style={{ fontSize: "var(--pg-text-sm)", color: "var(--pg-text-muted)", lineHeight: 1.5 }}>{s.desc}</p>
                  </div>
                ))}
              </div>

              <p>When reading a syringe, always read from the top edge of the plunger stopper (the part closest to the needle) to the graduation line on the barrel. Ensure no air bubbles are present before injecting — small air bubbles will displace liquid and reduce your actual dose.</p>

              <div className="pg-note-box">
                <p className="pg-note-box__title">Needle gauge and length</p>
                <p>For subcutaneous injections, 28–31 gauge needles in the 4–8 mm length range are common. Higher gauge numbers indicate a thinner needle — 31g will feel finer than 28g. Avoid needles longer than 12 mm for subcutaneous use.</p>
              </div>
            </section>

            {/* 8. Storage Guidelines */}
            <section id="storage-guidelines">
              <h2>8. Storage Guidelines</h2>
              <p><strong>Before reconstitution:</strong> Lyophilized peptide vials should be stored in a cool, dry location out of direct light. For long-term storage — months to over a year — a standard freezer at approximately −20°C is ideal. For shorter-term storage, standard refrigerator temperatures of 2–8°C are generally acceptable. Never expose peptide vials to heat, humidity, or prolonged light.</p>
              <p><strong>After reconstitution:</strong> Once a peptide vial has been reconstituted with BAC water, it must be kept refrigerated at 2–8°C at all times. The benzyl alcohol in BAC water extends usable life to approximately 25–30 days, after which the solution should be discarded. Write the reconstitution date on the vial with a marker. <strong>Do not freeze reconstituted solutions</strong> — ice crystal formation can physically damage peptide chains and cause aggregation.</p>
            </section>

            {/* 9. Safety Considerations */}
            <section id="safety">
              <h2>9. Safety Considerations</h2>
              <p><strong>Dose matters.</strong> The dose of any biologically active compound determines whether it is beneficial, ineffective, or harmful. Peptides are no exception. Because many compounds in this space have limited or no controlled human safety data, determining an appropriate dose is genuinely uncertain. Starting conservatively, tracking responses carefully, and not escalating dose rapidly are prudent approaches in any research context.</p>
              <p><strong>Source quality varies.</strong> The research peptide market is not uniformly regulated. Product purity, identity, and sterility can differ significantly between suppliers. Requesting certificates of analysis (CoA) that include third-party testing — particularly HPLC purity and mass spectrometry confirmation — provides greater assurance but is not a guarantee.</p>
              <p><strong>Legal status varies by compound and pathname.</strong> Some peptides (like semaglutide) are scheduled prescription medications, while others occupy a grey area in research chemical regulations. It is the individual's responsibility to understand the applicable laws in their jurisdiction.</p>

              <div className="pg-note-box pg-note-box--warning">
                <p className="pg-note-box__title">⚠ Always Seek Professional Guidance</p>
                <p>The information on PeptideGuide is educational in nature and is not a substitute for advice from a qualified healthcare professional. If you are considering using any compound, consult with a licensed physician who is familiar with this area of medicine. Self-administration of injectable compounds carries real risks and should never be approached casually.</p>
              </div>
            </section>

            {/* 10. Next Steps */}
            <section id="next-steps">
              <h2>10. Next Steps</h2>
              <p>Now that you have a grounding in the fundamentals, use the resources below to go deeper on specific topics or get practical help with your calculations.</p>

              <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fill, minmax(220px, 1fr))", gap: "var(--pg-space-4)", marginTop: "var(--pg-space-6)" }}>
                {[
                  {
                    href: "/calculator",
                    icon: <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><rect x="4" y="2" width="16" height="20" rx="2"/><line x1="8" y1="6" x2="16" y2="6"/><line x1="8" y1="10" x2="16" y2="10"/><line x1="8" y1="14" x2="12" y2="14"/></svg>,
                    title: "Dose Calculator",
                    desc: "Enter your vial size, BAC water volume, and dose — get instant syringe unit readings.",
                    cta: "Use Calculator →",
                  },
                  {
                    href: "/guides/reconstitution",
                    icon: <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><path d="M9 3H5a2 2 0 0 0-2 2v4m6-6h10a2 2 0 0 1 2 2v4M9 3v18m0 0h10a2 2 0 0 0 2-2v-4M9 21H5a2 2 0 0 1-2-2v-4m0 0h18"/></svg>,
                    title: "Reconstitution Guide",
                    desc: "Step-by-step instructions for adding BAC water to a peptide vial, with concentration math.",
                    cta: "Read Guide →",
                  },
                  {
                    href: "/protocols",
                    icon: <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" aria-hidden="true"><circle cx="11" cy="11" r="8"/><line x1="21" y1="21" x2="16.65" y2="16.65"/></svg>,
                    title: "All Protocols",
                    desc: "Browse the complete protocols catalog, searchable and filterable by category.",
                    cta: "Browse Catalog →",
                  },
                ].map((card, i) => (
                  <Link
                    key={i}
                    href={card.href}
                    style={{ background: "var(--pg-surface)", border: "1px solid var(--pg-border)", borderRadius: "var(--pg-radius-lg)", padding: "var(--pg-space-5)", textDecoration: "none", color: "var(--pg-text)", display: "flex", flexDirection: "column", gap: "var(--pg-space-2)" }}
                    data-testid={`link-next-step-${i}`}
                  >
                    <div style={{ width: 36, height: 36, background: "var(--pg-primary-subtle)", borderRadius: "var(--pg-radius-md)", display: "flex", alignItems: "center", justifyContent: "center", color: "var(--pg-primary)", marginBottom: "var(--pg-space-2)" }}>
                      {card.icon}
                    </div>
                    <p style={{ fontWeight: 600, fontSize: "var(--pg-text-sm)", color: "var(--pg-text)" }}>{card.title}</p>
                    <p style={{ fontSize: "var(--pg-text-xs)", color: "var(--pg-text-muted)", lineHeight: 1.5 }}>{card.desc}</p>
                    <span style={{ fontSize: "var(--pg-text-sm)", fontWeight: 600, color: "var(--pg-primary)", marginTop: "auto" }}>{card.cta}</span>
                  </Link>
                ))}
              </div>
            </section>

          </div>
        </div>
      </div>
    </PublicLayout>
  );
}
