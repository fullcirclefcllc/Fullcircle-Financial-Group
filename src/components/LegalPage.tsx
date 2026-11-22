import Link from "next/link";
import { Icon } from "@/components/brand";

export function LegalPage({ title, updated, children }: { title: string; updated: string; children: React.ReactNode }) {
  return (
    <main className="app-shell flex flex-col gap-4 bg-cream px-5 pb-12 pt-12 text-navy">
      <Link href="/" className="flex min-h-11 items-center gap-1 self-start text-sm text-muted hover:text-navy">
        <Icon.Back size={18} /> Back
      </Link>
      <h1 className="font-display text-[34px] font-semibold leading-tight">{title}</h1>
      <p className="text-xs text-muted">Last updated {updated}</p>
      <div className="flex flex-col gap-3 text-[15px] leading-relaxed [&_h2]:mt-3 [&_h2]:font-semibold [&_ul]:list-disc [&_ul]:pl-5">
        {children}
      </div>
    </main>
  );
}
