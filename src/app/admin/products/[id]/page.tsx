import ProductFormClient from "../product-form-client";
import { storage } from "@/lib/db/storage";
import { Button } from "@/components/ui/button";
import { ArrowLeft } from "lucide-react";
import Link from "next/link";

function ProductNotFound() {
  return (
    <div className="rounded-lg border bg-card p-6">
      <h2 className="text-lg font-semibold">Product not found</h2>
      <p className="mt-2 text-sm text-muted-foreground">
        The requested product could not be loaded from the live database.
      </p>
      <div className="mt-4">
        <Button variant="outline" asChild>
          <Link href="/admin/products">
            <ArrowLeft className="h-4 w-4 mr-2" />
            Back to products
          </Link>
        </Button>
      </div>
    </div>
  );
}

export default async function EditProductPage({
  params,
}: {
  params: Promise<{ id: string }>;
}) {
  const { id: idStr } = await params;
  const id = Number(idStr);

  if (!Number.isInteger(id)) {
    return <ProductNotFound />;
  }

  const product = await storage.getProduct(id);

  if (!product) {
    return <ProductNotFound />;
  }

  return <ProductFormClient initialProduct={product} />;
}
