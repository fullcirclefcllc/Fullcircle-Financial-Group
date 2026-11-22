-- Full Circle Formations — go-live details
-- Run this once in Supabase (SQL Editor > New query > paste > Run), after 0002_growth_offers.sql.

-- Arizona newspaper publication (required outside Maricopa and Pima counties) and the
-- client's agreement to the Terms of Service.
alter table public.orders add column if not exists county text;
alter table public.orders add column if not exists terms_accepted_at timestamptz;

-- Prices shown in the holding company education and at checkout.
-- az_publication: quoted until you set a price (newspaper costs vary by county).
-- ra_renewal: what the registered agent costs per year after the first, free year. Not sold as an add-on (inactive),
--             only shown so clients know their ongoing costs. Set it in Admin > Prices.
insert into public.addon_prices (key, label, description, price_cents, kind, sort, grp, active) values
  ('az_publication', 'Arizona newspaper publication', 'Required for Arizona LLCs outside Maricopa and Pima counties, within 60 days of approval.', null, 'addon', 90, 'launch', false),
  ('ra_renewal', 'Registered agent renewal (per year, after year one)', 'Shown to clients as an ongoing cost. Not sold at checkout.', null, 'addon', 95, 'launch', false)
on conflict (key) do nothing;
