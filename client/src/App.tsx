import { useState, useEffect } from "react";
import { Switch, Route, Router, Link, useLocation } from "wouter";
import { useHashLocation } from "wouter/use-hash-location";
import { queryClient, setClerkTokenGetter } from "./lib/queryClient";
import { QueryClientProvider } from "@tanstack/react-query";
import { Toaster } from "@/components/ui/toaster";
import { TooltipProvider } from "@/components/ui/tooltip";
import {
  ClerkProvider,
  SignedIn,
  SignedOut,
  SignIn,
  UserButton,
  useAuth,
} from "@clerk/clerk-react";
import NotFound from "@/pages/not-found";
import Dashboard from "@/pages/dashboard";
import Products from "@/pages/products";
import ProductForm from "@/pages/product-form";
import {
  LayoutDashboard,
  Package,
  Plus,
  Sun,
  Moon,
  Menu,
  X,
} from "lucide-react";

// Public pages
import HomePage from "@/pages/public/home";
import ProtocolsPage from "@/pages/public/protocols";
import ProtocolDetailPage from "@/pages/public/protocol-detail";
import CalculatorPage from "@/pages/public/calculator";
import GuideBeginnersPage from "@/pages/public/guide-beginners";
import GuideReconstitutionPage from "@/pages/public/guide-reconstitution";

const CLERK_PUBLISHABLE_KEY = import.meta.env.VITE_CLERK_PUBLISHABLE_KEY || "pk_test_a25vd2luZy1tb3NxdWl0by05OS5jbGVyay5hY2NvdW50cy5kZXYk";

function ThemeToggle() {
  const [dark, setDark] = useState(
    () => window.matchMedia("(prefers-color-scheme: dark)").matches
  );

  useEffect(() => {
    document.documentElement.classList.toggle("dark", dark);
  }, [dark]);

  return (
    <button
      onClick={() => setDark(!dark)}
      className="p-2 rounded-md hover:bg-muted transition-colors"
      data-testid="button-theme-toggle"
      aria-label="Toggle theme"
    >
      {dark ? <Sun className="h-4 w-4" /> : <Moon className="h-4 w-4" />}
    </button>
  );
}

function Sidebar({ open, onClose }: { open: boolean; onClose: () => void }) {
  const [location] = useLocation();

  const links = [
    { href: "/admin", label: "Dashboard", icon: LayoutDashboard },
    { href: "/admin/products", label: "Products", icon: Package },
    { href: "/admin/products/new", label: "Add Product", icon: Plus },
  ];

  return (
    <>
      {/* Mobile overlay */}
      {open && (
        <div
          className="fixed inset-0 bg-black/30 z-40 lg:hidden"
          onClick={onClose}
        />
      )}

      <aside
        className={`fixed top-0 left-0 z-50 h-full w-60 bg-sidebar border-r border-sidebar-border flex flex-col transition-transform duration-200 lg:translate-x-0 ${
          open ? "translate-x-0" : "-translate-x-full"
        }`}
      >
        {/* Logo */}
        <div className="flex items-center justify-between h-14 px-4 border-b border-sidebar-border shrink-0">
          <Link href="/admin" className="flex items-center gap-2" data-testid="link-logo">
            <svg
              width="24"
              height="24"
              viewBox="0 0 24 24"
              fill="none"
              stroke="currentColor"
              strokeWidth="2"
              strokeLinecap="round"
              strokeLinejoin="round"
              aria-label="PeptideGuide Admin"
            >
              <circle cx="12" cy="12" r="3" />
              <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83" />
            </svg>
            <span className="font-semibold text-sm">PeptideGuide</span>
          </Link>
          <button
            onClick={onClose}
            className="lg:hidden p-1 rounded hover:bg-muted"
            data-testid="button-close-sidebar"
          >
            <X className="h-4 w-4" />
          </button>
        </div>

        {/* Navigation */}
        <nav className="flex-1 px-3 py-4 space-y-1 overflow-y-auto">
          {links.map((link) => {
            const isActive =
              link.href === "/admin"
                ? location === "/admin"
                : location.startsWith(link.href);
            return (
              <Link
                key={link.href}
                href={link.href}
                onClick={onClose}
                data-testid={`nav-${link.label.toLowerCase().replace(/ /g, "-")}`}
              >
                <div
                  className={`flex items-center gap-2.5 px-3 py-2 rounded-md text-sm transition-colors ${
                    isActive
                      ? "bg-sidebar-accent text-sidebar-accent-foreground font-medium"
                      : "text-sidebar-foreground/70 hover:bg-sidebar-accent/50 hover:text-sidebar-foreground"
                  }`}
                >
                  <link.icon className="h-4 w-4 shrink-0" />
                  {link.label}
                </div>
              </Link>
            );
          })}
        </nav>

        {/* Footer with user button */}
        <div className="p-3 border-t border-sidebar-border">
          <div className="flex items-center justify-between px-3 py-1">
            <UserButton
              afterSignOutUrl="#/"
              appearance={{
                elements: {
                  avatarBox: "h-7 w-7",
                },
              }}
            />
            <ThemeToggle />
          </div>
          <div className="px-3 pt-2">
            <Link
              href="/"
              className="text-xs text-sidebar-foreground/50 hover:text-sidebar-foreground transition-colors"
              data-testid="link-public-site"
            >
              ← Back to public site
            </Link>
          </div>
        </div>
      </aside>
    </>
  );
}

function AuthTokenProvider({ children }: { children: React.ReactNode }) {
  const { getToken } = useAuth();

  useEffect(() => {
    setClerkTokenGetter(getToken);
  }, [getToken]);

  return <>{children}</>;
}

function AdminLayout() {
  const [sidebarOpen, setSidebarOpen] = useState(false);

  return (
    <div className="min-h-screen bg-background">
      <Sidebar open={sidebarOpen} onClose={() => setSidebarOpen(false)} />

      {/* Main content */}
      <div className="lg:pl-60">
        {/* Top bar (mobile) */}
        <header className="sticky top-0 z-30 flex items-center h-14 px-4 border-b bg-background/95 backdrop-blur lg:hidden">
          <button
            onClick={() => setSidebarOpen(true)}
            className="p-2 -ml-2 rounded-md hover:bg-muted"
            data-testid="button-open-sidebar"
          >
            <Menu className="h-5 w-5" />
          </button>
          <span className="ml-3 font-semibold text-sm">PeptideGuide Admin</span>
        </header>

        <main className="p-6 lg:p-8 max-w-6xl">
          <Switch>
            {/* Primary admin routes */}
            <Route path="/admin" component={Dashboard} />
            <Route path="/admin/products/new" component={ProductForm} />
            <Route path="/admin/products/:id" component={ProductForm} />
            <Route path="/admin/products" component={Products} />
            {/* Alias routes so internal links (/products, /products/new, etc.) from admin page components also work */}
            <Route path="/products/new" component={ProductForm} />
            <Route path="/products/:id" component={ProductForm} />
            <Route path="/products" component={Products} />
            <Route component={NotFound} />
          </Switch>
        </main>
      </div>
    </div>
  );
}

function AdminSignInPage() {
  return (
    <div className="min-h-screen bg-background flex items-center justify-center">
      <div className="text-center">
        <div className="flex items-center justify-center gap-2 mb-8">
          <svg
            width="32"
            height="32"
            viewBox="0 0 24 24"
            fill="none"
            stroke="currentColor"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
            className="text-foreground"
          >
            <circle cx="12" cy="12" r="3" />
            <path d="M12 2v4M12 18v4M4.93 4.93l2.83 2.83M16.24 16.24l2.83 2.83M2 12h4M18 12h4M4.93 19.07l2.83-2.83M16.24 7.76l2.83-2.83" />
          </svg>
          <h1 className="text-xl font-semibold text-foreground">PeptideGuide Admin</h1>
        </div>
        <SignIn
          routing="hash"
          appearance={{
            elements: {
              rootBox: "mx-auto",
              card: "shadow-md",
            },
          }}
        />
      </div>
    </div>
  );
}

// Admin section — requires auth, uses Switch inside
function AdminSection() {
  return (
    <SignedIn>
      <AuthTokenProvider>
        <AdminLayout />
      </AuthTokenProvider>
    </SignedIn>
  );
}

function AdminSignInSection() {
  return (
    <SignedOut>
      <AdminSignInPage />
    </SignedOut>
  );
}

// Admin route wrapper — shows sign-in or admin layout
function AdminRoute() {
  return (
    <>
      <AdminSection />
      <AdminSignInSection />
    </>
  );
}

function AppRoutes() {
  return (
    <Switch>
      {/* Public routes */}
      <Route path="/" component={HomePage} />
      <Route path="/protocols" component={ProtocolsPage} />
      <Route path="/protocols/:slug" component={ProtocolDetailPage} />
      <Route path="/calculator" component={CalculatorPage} />
      <Route path="/guides/beginners" component={GuideBeginnersPage} />
      <Route path="/guides/reconstitution" component={GuideReconstitutionPage} />

      {/* Admin routes — handled by AdminRoute which manages auth */}
      {/* Primary admin paths */}
      <Route path="/admin" component={AdminRoute} />
      <Route path="/admin/:rest*" component={AdminRoute} />
      {/* Alias admin paths used by existing admin page internal links */}
      <Route path="/products" component={AdminRoute} />
      <Route path="/products/:rest*" component={AdminRoute} />

      {/* 404 */}
      <Route component={NotFound} />
    </Switch>
  );
}

function App() {
  return (
    <ClerkProvider publishableKey={CLERK_PUBLISHABLE_KEY}>
      <QueryClientProvider client={queryClient}>
        <TooltipProvider>
          <Toaster />
          <Router hook={useHashLocation}>
            <AppRoutes />
          </Router>
        </TooltipProvider>
      </QueryClientProvider>
    </ClerkProvider>
  );
}

export default App;
