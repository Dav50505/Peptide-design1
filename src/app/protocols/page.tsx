import { Suspense } from "react";
import ProtocolsPageContent from "./page-content";

export default function ProtocolsPage() {
  return (
    <Suspense fallback={<div>Loading protocols...</div>}>
      <ProtocolsPageContent />
    </Suspense>
  );
}
