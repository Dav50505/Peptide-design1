import { useQuery } from "@tanstack/react-query";
import { Link } from "wouter";
import { Package, Activity, FileText, Layers } from "lucide-react";
import { staticProducts, getStaticStats } from "@/data/static-products";

export default function Dashboard() {
  const { data: apiStats, isLoading: statsLoading } = useQuery<{
    total: number;
    active: number;
    draft: number;
    categories: number;
  }>({ queryKey: ["/api/stats"], retry: false });

  const { data: apiProducts, isLoading: productsLoading } = useQuery<any[]>({
    queryKey: ["/api/products"],
    retry: false,
  });

  // Fall back to static data when backend is unavailable
  const fallback = getStaticStats();
  const stats = apiStats || { total: fallback.totalProducts, active: fallback.totalProducts, draft: 0, categories: Object.keys(fallback.categories).length };
  const products = apiProducts && apiProducts.length > 0 ? apiProducts : staticProducts;
  const recentProducts = products?.slice(0, 8) ?? [];

  return (
    <div className="space-y-8">
      <div>
        <h1 className="text-xl font-semibold tracking-tight" data-testid="text-page-title">
          Dashboard
        </h1>
        <p className="text-sm text-muted-foreground mt-1">
          Overview of your peptide product catalog.
        </p>
      </div>

      {/* Stats cards */}
      <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
        {[
          {
            label: "Total Products",
            value: stats?.total ?? 0,
            icon: Package,
            loading: statsLoading,
          },
          {
            label: "Active",
            value: stats?.active ?? 0,
            icon: Activity,
            loading: statsLoading,
          },
          {
            label: "Draft",
            value: stats?.draft ?? 0,
            icon: FileText,
            loading: statsLoading,
          },
          {
            label: "Categories",
            value: stats?.categories ?? 0,
            icon: Layers,
            loading: statsLoading,
          },
        ].map((stat) => (
          <div
            key={stat.label}
            className="rounded-lg border bg-card p-5"
            data-testid={`card-stat-${stat.label.toLowerCase().replace(/ /g, "-")}`}
          >
            <div className="flex items-center justify-between">
              <span className="text-sm text-muted-foreground">{stat.label}</span>
              <stat.icon className="h-4 w-4 text-muted-foreground" />
            </div>
            <div className="mt-2">
              {stat.loading ? (
                <div className="h-8 w-16 rounded bg-muted animate-pulse" />
              ) : (
                <span className="text-2xl font-semibold">{stat.value}</span>
              )}
            </div>
          </div>
        ))}
      </div>

      {/* Recent products */}
      <div>
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-sm font-medium text-muted-foreground uppercase tracking-wider">
            Recent Products
          </h2>
          <Link
            href="/products"
            className="text-sm text-muted-foreground hover:text-foreground transition-colors"
            data-testid="link-view-all"
          >
            View all →
          </Link>
        </div>
        {productsLoading ? (
          <div className="space-y-2">
            {[...Array(4)].map((_, i) => (
              <div key={i} className="h-14 rounded-lg bg-muted animate-pulse" />
            ))}
          </div>
        ) : recentProducts.length === 0 ? (
          <div className="rounded-lg border bg-card p-8 text-center">
            <Package className="h-8 w-8 mx-auto text-muted-foreground mb-2" />
            <p className="text-sm text-muted-foreground">No products yet.</p>
            <Link
              href="/products/new"
              className="text-sm font-medium mt-2 inline-block hover:underline"
              data-testid="link-add-first-product"
            >
              Add your first product →
            </Link>
          </div>
        ) : (
          <div className="rounded-lg border bg-card overflow-hidden">
            <table className="w-full text-sm">
              <thead>
                <tr className="border-b bg-muted/40">
                  <th className="text-left py-2.5 px-4 font-medium text-muted-foreground">
                    Name
                  </th>
                  <th className="text-left py-2.5 px-4 font-medium text-muted-foreground hidden sm:table-cell">
                    Category
                  </th>
                  <th className="text-left py-2.5 px-4 font-medium text-muted-foreground hidden md:table-cell">
                    Dosage
                  </th>
                  <th className="text-left py-2.5 px-4 font-medium text-muted-foreground">
                    Status
                  </th>
                </tr>
              </thead>
              <tbody>
                {recentProducts.map((product: any) => (
                  <tr
                    key={product.id}
                    className="border-b last:border-0 hover:bg-muted/30 transition-colors"
                  >
                    <td className="py-2.5 px-4">
                      <Link
                        href={`/products/${product.id}`}
                        className="font-medium hover:underline"
                        data-testid={`link-product-${product.id}`}
                      >
                        {product.name}
                      </Link>
                    </td>
                    <td className="py-2.5 px-4 text-muted-foreground hidden sm:table-cell">
                      {product.category}
                    </td>
                    <td className="py-2.5 px-4 text-muted-foreground hidden md:table-cell">
                      {product.dosage}
                    </td>
                    <td className="py-2.5 px-4">
                      <span
                        className={`inline-flex items-center rounded-full px-2 py-0.5 text-xs font-medium ${
                          product.status === "active"
                            ? "bg-emerald-50 text-emerald-700 dark:bg-emerald-900/30 dark:text-emerald-400"
                            : "bg-amber-50 text-amber-700 dark:bg-amber-900/30 dark:text-amber-400"
                        }`}
                        data-testid={`status-product-${product.id}`}
                      >
                        {product.status}
                      </span>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        )}
      </div>
    </div>
  );
}
