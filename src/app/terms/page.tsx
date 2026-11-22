import { LegalPage } from "@/components/LegalPage";

export const metadata = { title: "Terms of Service — Full Circle Formations" };

// DRAFT: have your attorney review and adjust before launch (see README > Go-live decisions).
export default function Terms() {
  return (
    <LegalPage title="Terms of Service" updated="November 2026">
      <p>
        These terms cover your use of Full Circle Formations, a service of Full Circle Financial Group (&quot;we&quot;, &quot;us&quot;), based in
        Phoenix, Arizona. By placing an order you agree to them.
      </p>
      <h2>What we do</h2>
      <p>
        We prepare and file business formation documents based on the information you give us, act as or arrange your registered
        (statutory) agent for the period included in your package, prepare IRS forms such as the S-corp election for your signature,
        and provide the other services you choose. We are a filing and business services company. We are not a law firm or an
        accounting firm, and nothing in this app, including the AI guide, is legal, tax or financial advice.
      </p>
      <h2>Your responsibilities</h2>
      <ul>
        <li>Give us accurate, complete information and review your order before paying.</li>
        <li>Sign the documents that require your signature, such as IRS Form 2553, on time.</li>
        <li>Keep your company in good standing after formation, including annual reports and renewals not covered by your package.</li>
      </ul>
      <h2>Authorization</h2>
      <p>You authorize us to file documents with state agencies and the IRS on your behalf as needed to complete your order.</p>
      <h2>Fees and refunds</h2>
      <ul>
        <li>Prices are shown before you pay. State filing fees and newspaper publication costs are set by others and passed through.</li>
        <li>You can cancel for a full refund of our service fee before we submit your filing. Once a filing is submitted, state fees can&apos;t be refunded.</li>
        <li>Business credit services start when you enroll. Results depend on your business and on lenders and bureaus, so we don&apos;t guarantee approvals, credit limits or funding amounts.</li>
      </ul>
      <h2>Timing</h2>
      <p>Typical completion is 3–5 business days depending on the state, but state processing times are outside our control.</p>
      <h2>Limits on our responsibility</h2>
      <p>
        Our total responsibility for any claim related to an order is limited to the amount you paid us for that order. We aren&apos;t
        responsible for delays or rejections caused by state agencies or by information you provided.
      </p>
      <h2>Contact</h2>
      <p>Full Circle Financial Group · Breyon@fullcircle-credit.com · 602-545-0826</p>
    </LegalPage>
  );
}
