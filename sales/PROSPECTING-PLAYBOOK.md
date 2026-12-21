# LeadLatch sales and prospecting system

## Offer we're validating
LeadLatch is a tailored quote-intake page/widget for home-service businesses. It asks service-specific questions, collects contact and project details, and routes the inquiry to the business's own inbox. The current implementation is a static form template; it is not an AI receptionist, CRM, appointment scheduler, or automated follow-up platform.

## First offer to test
- One-time pilot setup: $99 for one tailored quote-intake page or embedded form.
- Optional maintenance: $19/month for minor edits and a periodic form-health check, only after the client understands the scope.
- No guaranteed lead volume, revenue lift, response-time improvement, or AI functionality claims.
- Each client controls its own Web3Forms account/access key and recipient inbox. Never reuse one client's key for another business.

## Who to qualify
Prioritize local service operators whose public web journey is currently:
1. phone/email-only for estimates; or
2. a generic contact form that does not identify service type or collect the information needed to quote.

Lower priority / skip:
- Businesses with quote forms already collecting service, property, contact, and project details.
- Businesses with a booking portal or field-service system already doing intake (for example, a Jobber or Housecall Pro client portal).
- Anyone who explicitly says "no solicitors" or asks not to be contacted.
- Businesses whose service area, identity, or public contact details cannot be verified.

## Prospect qualification
For each candidate, record:
- business name and service category;
- city/service area;
- official website and the exact estimate/contact path;
- the fields their existing form asks for;
- a specific improvement that is actually missing;
- published business contact channel;
- source URL and date checked;
- outreach status and any opt-out request.

Do not infer that a business has a problem just because it lacks a form. Describe observed public facts, not guessed missed revenue or response delays.

## Free discovery automation
`scripts/discover_prospects.py` runs weekly through GitHub Actions and queries OpenStreetMap's public Overpass API for mapped home-service businesses within 30 km of Athens, Georgia. It updates `prospects/osm_candidates.json`.

This is only a discovery feed: OpenStreetMap coverage is incomplete. Manually verify each candidate's website and solicitation preferences before outreach. OSM attribution and ODbL terms are included in the generated file.

## Outreach guardrails
- No bulk mail blasts, harvested personal addresses, deceptive claims, fake reviews, or automated submissions to third-party forms.
- Email marketing, including B2B prospecting, must comply with CAN-SPAM: accurate sender identity and subject, ad identification, a valid physical postal address, an easy opt-out, and prompt honoring of opt-outs. Do not send a campaign until the business sender identity and postal address are configured. Reference: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- Keep a suppression list and never contact an opt-out again.
- Do not contact any business that explicitly prohibits solicitation.

## What counts as traction
Track verified deliveries, positive replies, discovery calls, trials, paying customers, setup revenue, recurring revenue, refunds, and support time. Do not count scraped prospects or sent messages as revenue.
