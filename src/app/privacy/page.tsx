import { LegalPage } from "@/components/LegalPage";

export const metadata = { title: "Privacy Policy — Full Circle Formations" };

// DRAFT: have your attorney review and adjust before launch (see README > Go-live decisions).
export default function Privacy() {
  return (
    <LegalPage title="Privacy Policy" updated="November 2026">
      <h2>What we collect</h2>
      <ul>
        <li>Your name, email and phone number.</li>
        <li>Your business details: name, purpose, state, owners and their ownership shares.</li>
        <li>Questions you ask the AI guide, so we can keep your conversation and improve our answers.</li>
        <li>Payment confirmations from Stripe. We never see or store your full card number.</li>
      </ul>
      <h2>How we use it</h2>
      <p>
        To file your documents, provide the services you ordered, contact you about your order and the services you requested, and
        keep our records. We don&apos;t sell your information.
      </p>
      <h2>Who we share it with</h2>
      <p>
        State agencies and the IRS (to file for you), our registered agent partners, our payment processor (Stripe), our hosting and
        database providers, and the AI provider that powers the guide. Information filed with a state may become public record as
        that state&apos;s law requires.
      </p>
      <h2>Your choices</h2>
      <p>You can ask us to correct or delete your information, unless we must keep it for legal or tax reasons.</p>
      <h2>Contact</h2>
      <p>Full Circle Financial Group · Breyon@fullcircle-credit.com · 602-545-0826</p>
    </LegalPage>
  );
}
