import { useEffect } from "react";
import { useQuery, useMutation } from "@tanstack/react-query";
import { useLocation, useParams } from "wouter";
import { useForm } from "react-hook-form";
import { zodResolver } from "@hookform/resolvers/zod";
import { z } from "zod";
import { queryClient, apiRequest } from "@/lib/queryClient";
import { useToast } from "@/hooks/use-toast";
import { Button } from "@/components/ui/button";
import { Input } from "@/components/ui/input";
import { Textarea } from "@/components/ui/textarea";
import {
  Form,
  FormControl,
  FormField,
  FormItem,
  FormLabel,
  FormMessage,
  FormDescription,
} from "@/components/ui/form";
import {
  Select,
  SelectContent,
  SelectItem,
  SelectTrigger,
  SelectValue,
} from "@/components/ui/select";
import { ArrowLeft, Loader2, Save } from "lucide-react";
import type { Product } from "@shared/schema";

const formSchema = z.object({
  name: z.string().min(1, "Name is required"),
  slug: z.string().min(1, "Slug is required").regex(/^[a-z0-9-]+$/, "Slug must be lowercase letters, numbers, and hyphens"),
  category: z.string().min(1, "Category is required"),
  dosage: z.string().min(1, "Dosage is required"),
  price: z.string().optional(),
  status: z.string().default("active"),
  description: z.string().optional(),
  mechanism: z.string().optional(),
  benefits: z.string().optional(),
  sideEffects: z.string().optional(),
  dosingProtocol: z.string().optional(),
  reconstitution: z.string().optional(),
  storage: z.string().optional(),
  injectionTechnique: z.string().optional(),
  lifestyleFactors: z.string().optional(),
  references: z.string().optional(),
  imageUrl: z.string().optional(),
});

type FormValues = z.infer<typeof formSchema>;

const CATEGORIES = [
  "Weight Loss",
  "Growth Hormone",
  "Recovery & Healing",
  "Anti-Aging",
  "Cognitive",
  "Immune Support",
  "Sexual Health",
  "Skin & Hair",
  "Muscle Growth",
  "Sleep",
  "Energy & Metabolism",
  "Inflammation",
  "General Wellness",
  "Other",
];

function slugify(text: string): string {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/(^-|-$)/g, "");
}

export default function ProductForm() {
  const params = useParams<{ id: string }>();
  const isEdit = params.id !== undefined && params.id !== "new";
  const [, navigate] = useLocation();
  const { toast } = useToast();

  const { data: product, isLoading } = useQuery<Product>({
    queryKey: ["/api/products", params.id],
    enabled: isEdit,
  });

  const form = useForm<FormValues>({
    resolver: zodResolver(formSchema),
    defaultValues: {
      name: "",
      slug: "",
      category: "",
      dosage: "",
      price: "",
      status: "active",
      description: "",
      mechanism: "",
      benefits: "",
      sideEffects: "",
      dosingProtocol: "",
      reconstitution: "",
      storage: "",
      injectionTechnique: "",
      lifestyleFactors: "",
      references: "",
      imageUrl: "",
    },
  });

  // Populate form when editing
  useEffect(() => {
    if (product) {
      form.reset({
        name: product.name ?? "",
        slug: product.slug ?? "",
        category: product.category ?? "",
        dosage: product.dosage ?? "",
        price: product.price ?? "",
        status: product.status ?? "active",
        description: product.description ?? "",
        mechanism: product.mechanism ?? "",
        benefits: product.benefits ?? "",
        sideEffects: product.sideEffects ?? "",
        dosingProtocol: product.dosingProtocol ?? "",
        reconstitution: product.reconstitution ?? "",
        storage: product.storage ?? "",
        injectionTechnique: product.injectionTechnique ?? "",
        lifestyleFactors: product.lifestyleFactors ?? "",
        references: product.references ?? "",
        imageUrl: product.imageUrl ?? "",
      });
    }
  }, [product, form]);

  // Auto-generate slug from name
  const watchName = form.watch("name");
  useEffect(() => {
    if (!isEdit && watchName) {
      const currentSlug = form.getValues("slug");
      const autoSlug = slugify(watchName);
      // Only auto-set if user hasn't manually edited the slug
      if (!currentSlug || currentSlug === slugify(form.getValues("name").slice(0, -1)) || currentSlug === slugify(watchName.slice(0, -1))) {
        form.setValue("slug", autoSlug);
      }
    }
  }, [watchName, isEdit, form]);

  const createMutation = useMutation({
    mutationFn: async (data: FormValues) => {
      const res = await apiRequest("POST", "/api/products", data);
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/products"] });
      queryClient.invalidateQueries({ queryKey: ["/api/stats"] });
      toast({ title: "Product created" });
      navigate("/products");
    },
    onError: (err: Error) => {
      toast({ title: "Failed to create product", description: err.message, variant: "destructive" });
    },
  });

  const updateMutation = useMutation({
    mutationFn: async (data: FormValues) => {
      const res = await apiRequest("PATCH", `/api/products/${params.id}`, data);
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ["/api/products"] });
      queryClient.invalidateQueries({ queryKey: ["/api/products", params.id] });
      queryClient.invalidateQueries({ queryKey: ["/api/stats"] });
      toast({ title: "Product updated" });
      navigate("/products");
    },
    onError: (err: Error) => {
      toast({ title: "Failed to update product", description: err.message, variant: "destructive" });
    },
  });

  const onSubmit = (data: FormValues) => {
    if (isEdit) {
      updateMutation.mutate(data);
    } else {
      createMutation.mutate(data);
    }
  };

  const isPending = createMutation.isPending || updateMutation.isPending;

  if (isEdit && isLoading) {
    return (
      <div className="flex items-center justify-center py-20">
        <Loader2 className="h-6 w-6 animate-spin text-muted-foreground" />
      </div>
    );
  }

  return (
    <div className="max-w-3xl space-y-6">
      <div className="flex items-center gap-3">
        <Button
          variant="ghost"
          size="sm"
          onClick={() => navigate("/products")}
          data-testid="button-back"
        >
          <ArrowLeft className="h-4 w-4 mr-1" />
          Back
        </Button>
        <div>
          <h1 className="text-xl font-semibold tracking-tight" data-testid="text-page-title">
            {isEdit ? "Edit Product" : "New Product"}
          </h1>
        </div>
      </div>

      <Form {...form}>
        <form onSubmit={form.handleSubmit(onSubmit)} className="space-y-8">
          {/* Basic Info */}
          <section className="rounded-lg border bg-card p-6 space-y-5">
            <h2 className="text-sm font-medium text-muted-foreground uppercase tracking-wider">
              Basic Information
            </h2>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <FormField
                control={form.control}
                name="name"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Product Name</FormLabel>
                    <FormControl>
                      <Input placeholder="e.g. BPC-157 5mg" {...field} data-testid="input-name" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />

              <FormField
                control={form.control}
                name="slug"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>URL Slug</FormLabel>
                    <FormControl>
                      <Input placeholder="e.g. bpc-157-5mg" {...field} data-testid="input-slug" />
                    </FormControl>
                    <FormDescription>Used in the URL path</FormDescription>
                    <FormMessage />
                  </FormItem>
                )}
              />
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-3 gap-4">
              <FormField
                control={form.control}
                name="category"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Category</FormLabel>
                    <Select onValueChange={field.onChange} value={field.value}>
                      <FormControl>
                        <SelectTrigger data-testid="select-category">
                          <SelectValue placeholder="Select category" />
                        </SelectTrigger>
                      </FormControl>
                      <SelectContent>
                        {CATEGORIES.map((cat) => (
                          <SelectItem key={cat} value={cat}>
                            {cat}
                          </SelectItem>
                        ))}
                      </SelectContent>
                    </Select>
                    <FormMessage />
                  </FormItem>
                )}
              />

              <FormField
                control={form.control}
                name="dosage"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Dosage</FormLabel>
                    <FormControl>
                      <Input placeholder="e.g. 5mg" {...field} data-testid="input-dosage" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />

              <FormField
                control={form.control}
                name="price"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Price</FormLabel>
                    <FormControl>
                      <Input placeholder="e.g. $49.99" {...field} data-testid="input-price" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />
            </div>

            <div className="grid grid-cols-1 sm:grid-cols-2 gap-4">
              <FormField
                control={form.control}
                name="status"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Status</FormLabel>
                    <Select onValueChange={field.onChange} value={field.value}>
                      <FormControl>
                        <SelectTrigger data-testid="select-status">
                          <SelectValue />
                        </SelectTrigger>
                      </FormControl>
                      <SelectContent>
                        <SelectItem value="active">Active</SelectItem>
                        <SelectItem value="draft">Draft</SelectItem>
                      </SelectContent>
                    </Select>
                    <FormMessage />
                  </FormItem>
                )}
              />

              <FormField
                control={form.control}
                name="imageUrl"
                render={({ field }) => (
                  <FormItem>
                    <FormLabel>Image URL</FormLabel>
                    <FormControl>
                      <Input placeholder="https://..." {...field} data-testid="input-image-url" />
                    </FormControl>
                    <FormMessage />
                  </FormItem>
                )}
              />
            </div>
          </section>

          {/* Description & Mechanism */}
          <section className="rounded-lg border bg-card p-6 space-y-5">
            <h2 className="text-sm font-medium text-muted-foreground uppercase tracking-wider">
              Description & Mechanism
            </h2>

            <FormField
              control={form.control}
              name="description"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Description</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="Brief product description..."
                      rows={4}
                      {...field}
                      data-testid="textarea-description"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="mechanism"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Mechanism of Action</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="How this peptide works..."
                      rows={4}
                      {...field}
                      data-testid="textarea-mechanism"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
          </section>

          {/* Protocol Details */}
          <section className="rounded-lg border bg-card p-6 space-y-5">
            <h2 className="text-sm font-medium text-muted-foreground uppercase tracking-wider">
              Protocol Details
            </h2>

            <FormField
              control={form.control}
              name="dosingProtocol"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Dosing Protocol</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="Dosing schedule, frequency, duration..."
                      rows={4}
                      {...field}
                      data-testid="textarea-dosing"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="reconstitution"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Reconstitution</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="How to reconstitute this peptide..."
                      rows={3}
                      {...field}
                      data-testid="textarea-reconstitution"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="storage"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Storage Instructions</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="Storage temperature, shelf life..."
                      rows={3}
                      {...field}
                      data-testid="textarea-storage"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="injectionTechnique"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Injection Technique</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="Injection sites, method, tips..."
                      rows={3}
                      {...field}
                      data-testid="textarea-injection"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />
          </section>

          {/* Benefits & Side Effects */}
          <section className="rounded-lg border bg-card p-6 space-y-5">
            <h2 className="text-sm font-medium text-muted-foreground uppercase tracking-wider">
              Benefits & Side Effects
            </h2>

            <FormField
              control={form.control}
              name="benefits"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Benefits</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="One benefit per line..."
                      rows={4}
                      {...field}
                      data-testid="textarea-benefits"
                    />
                  </FormControl>
                  <FormDescription>Enter one benefit per line</FormDescription>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="sideEffects"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Side Effects</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="One side effect per line..."
                      rows={4}
                      {...field}
                      data-testid="textarea-side-effects"
                    />
                  </FormControl>
                  <FormDescription>Enter one side effect per line</FormDescription>
                  <FormMessage />
                </FormItem>
              )}
            />
          </section>

          {/* Additional */}
          <section className="rounded-lg border bg-card p-6 space-y-5">
            <h2 className="text-sm font-medium text-muted-foreground uppercase tracking-wider">
              Additional Information
            </h2>

            <FormField
              control={form.control}
              name="lifestyleFactors"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>Lifestyle Factors</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="Diet, exercise, supplement recommendations..."
                      rows={3}
                      {...field}
                      data-testid="textarea-lifestyle"
                    />
                  </FormControl>
                  <FormMessage />
                </FormItem>
              )}
            />

            <FormField
              control={form.control}
              name="references"
              render={({ field }) => (
                <FormItem>
                  <FormLabel>References</FormLabel>
                  <FormControl>
                    <Textarea
                      placeholder="One reference URL or citation per line..."
                      rows={3}
                      {...field}
                      data-testid="textarea-references"
                    />
                  </FormControl>
                  <FormDescription>Enter one reference per line</FormDescription>
                  <FormMessage />
                </FormItem>
              )}
            />
          </section>

          {/* Submit */}
          <div className="flex items-center gap-3 pt-2">
            <Button type="submit" disabled={isPending} data-testid="button-submit">
              {isPending ? (
                <Loader2 className="h-4 w-4 mr-1.5 animate-spin" />
              ) : (
                <Save className="h-4 w-4 mr-1.5" />
              )}
              {isEdit ? "Save Changes" : "Create Product"}
            </Button>
            <Button
              type="button"
              variant="ghost"
              onClick={() => navigate("/products")}
              data-testid="button-cancel"
            >
              Cancel
            </Button>
          </div>
        </form>
      </Form>
    </div>
  );
}
