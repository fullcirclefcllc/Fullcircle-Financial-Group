// Explains what a holding company does, honestly — including when it isn't worth it.
// Used inside the formation flow (collapsed) and on /learn/holding-company (open).

type Props = {
  holdingPrice: string; // e.g. "$250"
  renewal: string | null; // registered agent per year after year one, e.g. "$125"; null = not set yet
  open?: boolean;
  tone?: "light" | "dark";
};

export function HoldingDiagram({ tone = "light" }: { tone?: "light" | "dark" }) {
  const box = tone === "dark" ? "border-navy-line bg-navy-light text-cream" : "border-cream-border bg-white text-navy";
  const sub = tone === "dark" ? "text-mist" : "text-muted";
  return (
    <figure className="flex flex-col items-center gap-1.5" aria-label="How a holding company is set up">
      <div className={`w-full rounded-xl border px-3 py-2.5 text-center ${box}`}>
        <div className="text-sm font-semibold">You</div>
        <div className={`text-xs ${sub}`}>Own the holding company</div>
      </div>
      <Arrow />
      <div className="w-full rounded-xl border-2 border-gold bg-navy px-3 py-2.5 text-center text-cream">
        <div className="text-sm font-semibold">Holding company <span className="text-gold">(Wyoming)</span></div>
        <div className="text-xs text-mist">Owns your business. Can hold savings, equipment or property</div>
      </div>
      <Arrow />
      <div className={`w-full rounded-xl border px-3 py-2.5 text-center ${box}`}>
        <div className="text-sm font-semibold">Your operating LLC <span className={sub}>(where you do business)</span></div>
        <div className={`text-xs ${sub}`}>Signs contracts, serves customers, takes on day-to-day risk</div>
      </div>
      <figcaption className="sr-only">You own the holding company, and the holding company owns your operating LLC.</figcaption>
    </figure>
  );
}

function Arrow() {
  return (
    <svg aria-hidden="true" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#C9A646" strokeWidth="2.5" strokeLinecap="round">
      <path d="M12 4v16M6 14l6 6 6-6" />
    </svg>
  );
}

export function HoldingEducation({ holdingPrice, renewal, open = false, tone = "light" }: Props) {
  const muted = tone === "dark" ? "text-mist" : "text-muted";
  const card = tone === "dark" ? "bg-navy-light text-cream" : "bg-white text-navy";
  return (
    <details open={open} className={`group rounded-2xl ${card}`}>
      <summary className="flex min-h-[48px] cursor-pointer list-none items-center justify-between gap-3 px-4 py-3 text-sm font-semibold [&::-webkit-details-marker]:hidden">
        Why a holding company? How it protects you
        <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" className="shrink-0 transition group-open:rotate-180"><path d="M6 9l6 6 6-6" /></svg>
      </summary>
      <div className="flex flex-col gap-4 px-4 pb-5 text-sm leading-relaxed">
        <p className={muted}>
          A holding company is a second company that owns your business. Instead of your name sitting on top of the
          company that deals with customers, the holding company does.
        </p>
        <HoldingDiagram tone={tone} />

        <div>
          <h3 className="mb-1.5 font-semibold">What it does for you</h3>
          <ul className="flex flex-col gap-2">
            <Point title="More privacy">Your operating company&apos;s public records list the holding company as the owner, not you. Wyoming doesn&apos;t publish owners&apos; names.</Point>
            <Point title="Keeps what you&apos;ve built separate">Savings, equipment or property can sit in the holding company, apart from the business that signs contracts and serves customers. If the operating business is sued, those assets are harder to reach.</Point>
            <Point title="Room to grow">Add a second business, a rental property or investments under the same holding company later.</Point>
            <Point title="Easier to plan for family">Ownership of everything sits in one place, which can make passing it on simpler. Talk to an estate planning attorney about your situation.</Point>
          </ul>
        </div>

        <div className={`rounded-xl border-l-4 border-gold px-3 py-2.5 ${tone === "dark" ? "bg-navy" : "bg-cream"}`}>
          <h3 className="mb-1.5 font-semibold">The honest side</h3>
          <ul className={`flex list-disc flex-col gap-1.5 pl-4 ${muted}`}>
            <li>
              It has yearly costs: Wyoming&apos;s annual report fee (at least $60 a year)
              {renewal ? `, plus ${renewal} a year for the registered agent after the first year` : ", plus the registered agent after the first year"}.
            </li>
            <li>It doesn&apos;t protect you from personal debts, loans you personally guarantee, or your own mistakes.</li>
            <li>The protection only holds if you keep the companies separate: separate bank accounts, contracts in the right company&apos;s name, no mixing money.</li>
            <li>If more than one person owns the holding company, your operating LLC generally can&apos;t elect S-corp status. With one owner, it usually can.</li>
            <li>It isn&apos;t a tax shelter. Profits still pass through to you, and you still register where you actually do business.</li>
          </ul>
        </div>

        <p>
          <strong>Usually worth it if</strong> you have savings or property to protect, plan to own more than one business or
          rental, or want your name off public records. <strong>Often not yet</strong> if you&apos;re just starting with little to protect.
          It&apos;s {holdingPrice} plus the state fee, and you can add it later.
        </p>
        <p className={`text-xs ${muted}`}>General information, not legal or tax advice. We&apos;ll confirm the right setup for you on your strategy call.</p>
      </div>
    </details>
  );
}

function Point({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <li className="flex gap-2">
      <svg aria-hidden="true" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#C9A646" strokeWidth="2.5" strokeLinecap="round" className="mt-0.5 shrink-0"><path d="M5 12.5l4.5 4.5L19 7" /></svg>
      <span><strong className="font-semibold">{title}.</strong> {children}</span>
    </li>
  );
}
