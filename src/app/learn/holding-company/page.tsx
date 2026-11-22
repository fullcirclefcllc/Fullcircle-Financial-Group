import Link from "next/link";
import { Icon } from "@/components/brand";
import { HoldingEducation } from "@/components/HoldingEducation";
import { money } from "@/lib/formation";
import { createClient } from "@/lib/supabase/server";

export const dynamic = "force-dynamic";
export const metadata = { title: "Why a holding company? — Full Circle Formations" };

export default async function LearnHolding() {
  let holding: number | null = 25000;
  let renewal: number | null = null;
  try {
    const supabase = await createClient();
    const { data } = await supabase.from("addon_prices").select("key, price_cents").in("key", ["holding_package", "ra_renewal"]);
    const m = new Map((data ?? []).map((r) => [r.key, r.price_cents as number | null]));
    holding = m.get("holding_package") ?? 25000;
    renewal = m.get("ra_renewal") ?? null;
  } catch {}

  return (
    <main className="app-shell flex flex-col gap-5 bg-navy px-5 pb-10 pt-12 text-cream">
      <Link href="/" className="flex min-h-11 items-center gap-1 self-start text-sm text-mist hover:text-cream">
        <Icon.Back size={18} /> Back
      </Link>
      <div>
        <div className="font-brand text-[13px] tracking-[0.14em] text-gold">LEARN</div>
        <h1 className="mt-1 font-display text-[34px] font-semibold leading-tight">Why a holding company?</h1>
        <p className="mt-2 text-[15px] leading-relaxed text-mist">
          What it is, how it protects you, and when it isn&apos;t worth it yet. Two minutes to read.
        </p>
      </div>
      <HoldingEducation holdingPrice={money(holding)} renewal={renewal == null ? null : money(renewal)} open tone="dark" />
      <div className="flex flex-col gap-3">
        <Link href="/start/holding" className="btn-gold w-full">Form a holding company · {money(holding)}</Link>
        <Link href="/start/new_llc" className="btn-navy w-full border border-navy-line">Start an LLC, add it later</Link>
      </div>
    </main>
  );
}
