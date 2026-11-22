import "server-only";

/**
 * Sends an email through Resend (resend.com) when RESEND_API_KEY is set; otherwise does nothing.
 * Never throws: a failed email must not break an order or a payment.
 */
export async function sendEmail(to: string | undefined | null, subject: string, text: string) {
  const key = process.env.RESEND_API_KEY;
  const from = process.env.NOTIFY_FROM; // e.g. "Full Circle Formations <orders@fullcircle-credit.com>"
  if (!key || !from || !to) return;
  try {
    const res = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${key}`, "Content-Type": "application/json" },
      body: JSON.stringify({ from, to: [to], subject, text }),
    });
    if (!res.ok) console.error("email failed", res.status, await res.text());
  } catch (e) {
    console.error("email failed", e);
  }
}

const site = () => process.env.NEXT_PUBLIC_SITE_URL || "";

export async function notifyNewOrder(o: {
  id: string; business: string; client: string; email?: string | null; phone: string; status: string; totalCents: number; services: string[];
}) {
  const total = `$${(o.totalCents / 100).toFixed(2)}`;
  await sendEmail(
    process.env.ADMIN_EMAIL,
    `${o.status === "paid" ? "Paid order" : o.status === "requested" ? "New request" : "New order"}: ${o.business}`,
    [
      `Client: ${o.client}`, `Email: ${o.email ?? "—"}`, `Phone: ${o.phone}`, `Business: ${o.business}`,
      `Services: ${o.services.join(", ") || "Formation only"}`, `Status: ${o.status}`, `Total: ${total}`,
      "", `Open it: ${site()}/admin/orders/${o.id}`,
    ].join("\n")
  );
}

export async function notifyClient(to: string | null | undefined, name: string, kind: "paid" | "requested") {
  const first = name.split(" ")[0] || "there";
  const body =
    kind === "paid"
      ? `Hi ${first},\n\nThank you. Your payment went through and we're getting started. You can follow every step in your portal: ${site()}/portal\n\nQuestions? Just reply to this email.\n\nFull Circle Formations`
      : `Hi ${first},\n\nWe got your request. A Full Circle specialist will reach out to schedule. You can see your request in your portal: ${site()}/portal\n\nFull Circle Formations`;
  await sendEmail(to, kind === "paid" ? "We're getting started on your order" : "We got your request", body);
}
