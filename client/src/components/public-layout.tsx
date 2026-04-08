import { useState, useEffect } from "react";
import { Link, useLocation } from "wouter";
import { Sun, Moon, Menu, X, ChevronDown } from "lucide-react";

// Logo SVG as a component
function PeptideLogo({ size = 32 }: { size?: number }) {
  return (
    <svg
      width={size}
      height={size}
      viewBox="0 0 32 32"
      fill="none"
      aria-hidden="true"
      xmlns="http://www.w3.org/2000/svg"
    >
      {/* Backbone chain */}
      <circle cx="4" cy="16" r="3" fill="currentColor" />
      <line x1="7" y1="16" x2="11" y2="16" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
      <circle cx="14" cy="16" r="3.5" fill="currentColor" />
      <line x1="17.5" y1="16" x2="21" y2="16" stroke="currentColor" strokeWidth="2" strokeLinecap="round" />
      <circle cx="24" cy="16" r="3" fill="currentColor" />
      {/* Side chains */}
      <line x1="14" y1="12.5" x2="14" y2="8" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
      <circle cx="14" cy="6.5" r="2" fill="none" stroke="currentColor" strokeWidth="1.5" />
      <line x1="24" y1="19" x2="28" y2="23" stroke="currentColor" strokeWidth="1.5" strokeLinecap="round" />
      <circle cx="29.5" cy="24.5" r="1.5" fill="currentColor" opacity="0.6" />
    </svg>
  );
}

interface PublicLayoutProps {
  children: React.ReactNode;
}

export default function PublicLayout({ children }: PublicLayoutProps) {
  const [dark, setDark] = useState(
    () => window.matchMedia("(prefers-color-scheme: dark)").matches
  );
  const [mobileOpen, setMobileOpen] = useState(false);
  const [guidesOpen, setGuidesOpen] = useState(false);
  const [protocolsOpen, setProtocolsOpen] = useState(false);
  const [scrolled, setScrolled] = useState(false);
  const [location] = useLocation();

  useEffect(() => {
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 8);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  // Close mobile menu on route change
  useEffect(() => {
    setMobileOpen(false);
    setGuidesOpen(false);
    setProtocolsOpen(false);
  }, [location]);

  const isActive = (path: string) =>
    path === "/" ? location === "/" : location.startsWith(path);

  return (
    <div className="pg-site">
      {/* Disclaimer Banner */}
      <div className="pg-disclaimer" role="note">
        <strong>Important:</strong> For educational and research purposes only. Not medical advice. Always consult a qualified healthcare professional.
      </div>

      {/* Sticky Header */}
      <header className={`pg-header${scrolled ? " pg-header--scrolled" : ""}`} id="site-header">
        <div className="pg-header__inner">
          {/* Logo */}
          <Link href="/" className="pg-header__logo" aria-label="PeptideGuide Home" data-testid="link-public-logo">
            <PeptideLogo size={32} />
            PeptideGuide
          </Link>

          {/* Desktop Nav */}
          <nav className={`pg-nav${mobileOpen ? " pg-nav--open" : ""}`} id="main-nav" aria-label="Main navigation">
            <Link
              href="/"
              className={`pg-nav__link${isActive("/") && location === "/" ? " pg-nav__link--active" : ""}`}
              data-testid="nav-home"
            >
              Home
            </Link>

            {/* Protocols Dropdown */}
            <div className={`pg-nav__dropdown${protocolsOpen ? " open" : ""}`} onMouseLeave={() => setProtocolsOpen(false)}>
              <button
                className="pg-nav__dropdown-trigger"
                onClick={() => setProtocolsOpen(!protocolsOpen)}
                aria-haspopup="true"
                aria-expanded={protocolsOpen}
                data-testid="nav-protocols-trigger"
              >
                Protocols
                <ChevronDown size={14} aria-hidden="true" />
              </button>
              <div className="pg-nav__dropdown-menu pg-nav__dropdown-menu--wide" role="menu">
                <Link
                  href="/protocols"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-all"
                >
                  All Protocols
                </Link>
                <Link
                  href="/protocols?filter=growth-hormone"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-gh"
                >
                  Growth Hormone
                </Link>
                <Link
                  href="/protocols?filter=weight-loss"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-weight"
                >
                  Weight Loss
                </Link>
                <Link
                  href="/protocols?filter=repair-recovery"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-repair"
                >
                  Repair &amp; Recovery
                </Link>
                <Link
                  href="/protocols?filter=cognitive-neuro"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-neuro"
                >
                  Cognitive &amp; Neuro
                </Link>
                <Link
                  href="/protocols?filter=blends-stacks"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-blends"
                >
                  Blends &amp; Stacks
                </Link>
                <Link
                  href="/protocols?filter=anti-aging"
                  className="pg-nav__dropdown-item"
                  role="menuitem"
                  data-testid="nav-protocols-antiaging"
                >
                  Anti-Aging
                </Link>
              </div>
            </div>

            {/* Guides Dropdown */}
            <div className={`pg-nav__dropdown${guidesOpen ? " open" : ""}`} onMouseLeave={() => setGuidesOpen(false)}>
              <button
                className="pg-nav__dropdown-trigger"
                onClick={() => setGuidesOpen(!guidesOpen)}
                aria-haspopup="true"
                aria-expanded={guidesOpen}
                data-testid="nav-guides-trigger"
              >
                Guides
                <ChevronDown size={14} aria-hidden="true" />
              </button>
              <div className="pg-nav__dropdown-menu" role="menu">
                <Link
                  href="/guides/beginners"
                  className={`pg-nav__dropdown-item${isActive("/guides/beginners") ? " pg-nav__link--active" : ""}`}
                  role="menuitem"
                  data-testid="nav-guide-beginners"
                >
                  Beginner's Guide
                </Link>
                <Link
                  href="/guides/reconstitution"
                  className={`pg-nav__dropdown-item${isActive("/guides/reconstitution") ? " pg-nav__link--active" : ""}`}
                  role="menuitem"
                  data-testid="nav-guide-reconstitution"
                >
                  Reconstitution Guide
                </Link>
              </div>
            </div>

            <Link
              href="/calculator"
              className={`pg-nav__link${isActive("/calculator") ? " pg-nav__link--active" : ""}`}
              data-testid="nav-calculator"
            >
              Calculator
            </Link>
          </nav>

          {/* Controls */}
          <div style={{ display: "flex", alignItems: "center", gap: "var(--pg-space-2)" }}>
            <button
              className="pg-theme-toggle"
              onClick={() => setDark(!dark)}
              aria-label={dark ? "Switch to light mode" : "Switch to dark mode"}
              data-testid="button-public-theme-toggle"
            >
              {dark ? <Sun size={20} aria-hidden="true" /> : <Moon size={20} aria-hidden="true" />}
            </button>
            <button
              className="pg-mobile-toggle"
              onClick={() => setMobileOpen(!mobileOpen)}
              aria-label={mobileOpen ? "Close navigation menu" : "Open navigation menu"}
              aria-expanded={mobileOpen}
              aria-controls="main-nav"
              data-testid="button-mobile-menu"
            >
              {mobileOpen ? <X size={24} aria-hidden="true" /> : <Menu size={24} aria-hidden="true" />}
            </button>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main>
        {children}
      </main>

      {/* Footer */}
      <footer className="pg-footer" aria-label="Site footer">
        <div className="pg-container">
          <div className="pg-footer__grid">
            {/* Brand column */}
            <div className="pg-footer__brand">
              <Link href="/" className="pg-header__logo" style={{ fontSize: "var(--pg-text-base)", marginBottom: "var(--pg-space-3)", display: "inline-flex" }} aria-label="PeptideGuide">
                <PeptideLogo size={28} />
                PeptideGuide
              </Link>
              <p>
                An independent educational resource covering peptide dosage protocols, reconstitution procedures, and research summaries. No clinic affiliations. No sponsorships.
              </p>
            </div>

            {/* Protocols column */}
            <div>
              <div className="pg-footer__col-title">Protocols</div>
              <ul className="pg-footer__links">
                <li><Link href="/protocols">All Protocols</Link></li>
                <li><Link href="/protocols">Single Peptides</Link></li>
                <li><Link href="/protocols">Blends</Link></li>
                <li><Link href="/protocols">Stacks</Link></li>
              </ul>
            </div>

            {/* Learn column */}
            <div>
              <div className="pg-footer__col-title">Learn</div>
              <ul className="pg-footer__links">
                <li><Link href="/guides/beginners">Beginner's Guide</Link></li>
                <li><Link href="/guides/reconstitution">Reconstitution</Link></li>
                <li><Link href="/calculator">Calculator</Link></li>
              </ul>
            </div>

            {/* Tools column */}
            <div>
              <div className="pg-footer__col-title">Admin</div>
              <ul className="pg-footer__links">
                <li><Link href="/admin" data-testid="footer-link-admin">Admin Panel</Link></li>
              </ul>
            </div>
          </div>

          {/* Bottom bar */}
          <div className="pg-footer__bottom">
            <span>&copy; {new Date().getFullYear()} PeptideGuide. All rights reserved.</span>
            <span>For research and educational purposes only. This site does not provide medical advice.</span>
          </div>
        </div>
      </footer>
    </div>
  );
}
