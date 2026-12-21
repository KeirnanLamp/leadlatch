# LeadLatch

LeadLatch is an early-stage lead-intake product for home-service businesses. The current offer is a customized, mobile-friendly quote-request page that collects structured job details and routes inquiries to the business's own inbox.

## Current product status

- The homepage contains a business inquiry form connected to LeadLatch's Web3Forms inbox.
- The interactive service demos are local-only previews. They do not send or save test entries.
- The reusable client form template is `client-intake-template.html`. It is intentionally inactive until the client configures their own Web3Forms key.
- This is not an AI receptionist, CRM, appointment scheduler, SMS service, or automated follow-up product.
- No customers, payments, or revenue are represented as secured.

## Public website

https://keirnanlamp.github.io/leadlatch/

## Industry-specific demos

- [Landscaping quote intake](examples/landscaping-quote-demo.html)
- [Painting and pressure-washing quote intake](examples/painting-pressure-washing-demo.html)

Both demos are clearly identified as concepts, collect no real customer information, and submit nothing.

## Prospect discovery

A GitHub Actions workflow runs weekly on Monday at 13:17 UTC and can also be triggered by changes to the discovery script/workflow. It queries OpenStreetMap's public Overpass API for mapped home-service businesses within 30 km of Athens, Georgia, and updates `prospects/osm_candidates.json`.

- The first successful run found 32 raw candidates.
- Candidates are discovery leads only. OSM coverage may be incomplete or outdated; every business must be verified against its official website, service area, and contact preferences before outreach.
- The script does not scrape business websites, infer email addresses, or send messages.
- OpenStreetMap data is available under ODbL; attribution is required: https://www.openstreetmap.org/copyright

## Business inquiry form

The homepage contact form sends business inquiries to the configured LeadLatch Web3Forms inbox. The client-side access key is intentionally used in the browser form. The integration is present in source, but an end-to-end email delivery test has not yet been confirmed.

## Customer form template

`client-intake-template.html` is a reusable quote-intake template for a paying business. Before using it:
1. The business must create its own Web3Forms account and access key.
2. Configure its inbox, services, and questions.
3. Add a client-specific privacy notice and retention approach.
4. Test delivery to the business inbox.
5. Do not reuse the LeadLatch website contact key for a client.

## Deployment

The static site is published with GitHub Pages from branch `main`, folder `/(root)`.

## Commercial model being validated

Proposed pilot pricing is $99 one-time for setup, with an optional $19/month maintenance arrangement only where the scope is agreed. Prices are hypotheses, not a proven market price. Do not promise lead volume, sales lift, AI functionality, or appointment automation.

## Outreach rules

- No bulk blasts, misleading claims, fake reviews, invented contact details, or unsolicited form submissions.
- Verify each recipient and honor any no-solicitation request or opt-out.
- Before sending commercial email, configure truthful sender information, a valid physical postal address, and an easy opt-out. CAN-SPAM applies to B2B commercial email as well as bulk messages: https://www.ftc.gov/business-guidance/resources/can-spam-act-compliance-guide-business
- The prospecting playbook is in `sales/PROSPECTING-PLAYBOOK.md`.
