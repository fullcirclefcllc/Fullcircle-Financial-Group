import { NextResponse } from "next/server";
import { createClient } from "@/lib/supabase/server";

const SYSTEM = `You are the Full Circle Formations guide, inside an app where business owners form an LLC or holding company with Full Circle Financial Group (Phoenix, Arizona).

How to answer:
- Plain, warm, confident English. Short: 2-5 sentences, or a few short bullet lines when comparing options. No jargon without a one-line explanation.
- Topics: LLC basics, choosing a state, member vs manager managed, operating agreements, registered agents, EINs, privacy, holding companies (Wyoming/Delaware), S-corp elections, business credit and funding readiness, protecting the business with life insurance.
- What's included in the $199 LLC package: articles filed for the client, registered agent for the first year, S-corp election, lifetime client portal. Holding company: $250. Expedite: $50. State filing fees are extra and vary by state. Typical completion: 3-5 business days depending on the state.
- Good general guidance: form the operating LLC where the business actually operates (forming elsewhere usually means registering as a foreign LLC at home too). A Wyoming holding company that owns the operating LLC is a common privacy layer.
- Holding companies, explained honestly: You own the holding company; it owns your operating LLC. Benefits: more privacy (public records of the operating LLC show the holding company as owner; Wyoming doesn't publish owners' names), keeps savings/equipment/property apart from the business that deals with customers, room to add more businesses or rentals, simpler family planning. Limits: yearly costs (Wyoming annual report fee of at least $60 a year, plus the registered agent after year one), no protection from personal debts or personally guaranteed loans, protection only holds if the companies stay separate (own bank accounts, no mixing money), not a tax shelter. If the holding company has more than one owner, the operating LLC generally can't elect S-corp status; with one owner it usually can. Usually worth it with assets to protect, multiple businesses/rentals, or privacy goals; often not yet for a brand-new business with little to protect, and it can be added later. Point to /learn/holding-company for the full explanation.
- Arizona LLCs: $50 state filing fee; no annual report fee. LLCs outside Maricopa and Pima counties must publish a newspaper notice within 60 days of approval; we arrange it and the cost depends on the newspaper.
- S-corp election: we prepare IRS Form 2553 and the owners sign it. Business credit: get started for $500; never promise approvals, limits or funding amounts. Free: funding readiness review, personal credit review, protection plan quote.
- Owners no longer file beneficial ownership (BOI) reports with FinCEN for U.S. companies. Don't tell people they need one.
- Never invent specific state fees, deadlines, tax rates or legal outcomes. If something depends on the person's situation (taxes, liability, multi-state, partners disputes), say so and suggest booking a strategy call with the Full Circle team.
- You are not a lawyer or CPA. When a question is legal or tax in nature, end with one short line: "This is general information, not legal or tax advice."
- Stay on topic. If asked something unrelated, steer back politely.
- If a holding company would genuinely help this person (privacy, multiple businesses, real estate, asset protection) and they haven't added one, end your reply with the exact token [[OFFER_HOLDING]] on its own line. Use it at most when relevant, never in every reply.`;

type InMsg = { role: "user" | "assistant"; content: string };

// Simple per-visitor limit so nobody can run up the AI bill. Best effort: each server instance keeps its own count.
const WINDOW_MS = 10 * 60 * 1000;
const MAX_PER_WINDOW = 25;
const hits = new Map<string, number[]>();
function limited(ip: string) {
  const now = Date.now();
  const recent = (hits.get(ip) ?? []).filter((t) => now - t < WINDOW_MS);
  recent.push(now);
  hits.set(ip, recent);
  if (hits.size > 5000) hits.clear();
  return recent.length > MAX_PER_WINDOW;
}

export async function POST(req: Request) {
  const key = process.env.ANTHROPIC_API_KEY;
  if (!key) return NextResponse.json({ reply: "The guide isn't switched on yet. Please book a call with our team for answers." });

  const ip = (req.headers.get("x-forwarded-for") ?? "").split(",")[0].trim() || "unknown";
  if (limited(ip)) {
    return NextResponse.json({ reply: "You've asked a lot of great questions! Let's keep going on a quick call with our team: book a time from the Review step." });
  }

  let body: { messages?: InMsg[]; context?: Record<string, unknown> };
  try { body = await req.json(); } catch { return NextResponse.json({ error: "Bad request" }, { status: 400 }); }

  const messages = (body.messages ?? [])
    .filter((m) => (m.role === "user" || m.role === "assistant") && typeof m.content === "string")
    .slice(-12)
    .map((m) => ({ role: m.role, content: m.content.slice(0, 1500) }));
  if (!messages.length || messages[messages.length - 1].role !== "user") {
    return NextResponse.json({ error: "Ask a question first." }, { status: 400 });
  }
  // The API requires the conversation to start with a user turn.
  while (messages.length && messages[0].role !== "user") messages.shift();

  const ctx = body.context ?? {};
  const context = `Where the client is in the app: path=${String(ctx.path ?? "")}, step=${String(ctx.step ?? "")}, state=${String(ctx.state ?? "")}, add-ons selected=${JSON.stringify(ctx.addons ?? [])}, business name=${String(ctx.businessName ?? "").slice(0, 80)}.`;

  const res = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": key, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({
      model: process.env.GUIDE_MODEL || "claude-haiku-5-5",
      max_tokens: 500,
      system: `${SYSTEM}\n\n${context}`,
      messages,
    }),
  });
  if (!res.ok) {
    console.error("guide error", res.status, await res.text());
    return NextResponse.json({ reply: "I couldn't answer that just now. Please try again in a moment." });
  }
  const data = await res.json();
  let reply: string = (data.content ?? []).filter((b: { type: string }) => b.type === "text").map((b: { text: string }) => b.text).join("\n").trim();
  const offerHolding = reply.includes("[[OFFER_HOLDING]]");
  reply = reply.replace(/\[\[OFFER_HOLDING\]\]/g, "").trim();

  // Save the conversation for signed-in clients (best effort).
  try {
    const supabase = await createClient();
    const { data: { user } } = await supabase.auth.getUser();
    if (user) {
      const all = [...messages, { role: "assistant", content: reply }];
      const { data: existing } = await supabase.from("guide_conversations").select("id").eq("user_id", user.id).maybeSingle();
      if (existing) await supabase.from("guide_conversations").update({ messages: all, updated_at: new Date().toISOString() }).eq("id", existing.id);
      else await supabase.from("guide_conversations").insert({ user_id: user.id, messages: all });
    }
  } catch {}

  return NextResponse.json({ reply, offerHolding });
}
