# LeadLatch client setup

This repository contains a reusable static quote-request form at `client-intake-template.html`.

## What the template does
- Collects a customer's name, email, optional phone, ZIP code, service type, and project notes.
- Requires an explicit checkbox for the business to contact the customer about that request.
- Sends the submission directly to the business's own Web3Forms endpoint.
- Does not send data anywhere until the business replaces the placeholder access key.
- Does not promise prices or appointments.

## Configure for a client
1. Ask the client to create their own Web3Forms account and form/access key at https://web3forms.com/.
2. The client should create the access key using the inbox that should receive quote requests.
3. Replace `REPLACE_WITH_BUSINESS_WEB3FORMS_ACCESS_KEY` in the hidden `access_key` field with the client's access key.
4. Update the service choices and copy on the form for that business.
5. Ask the client to set the shortest practical retention period in their Web3Forms dashboard (the provider documents a 7-day minimum option on its free plan) and review its privacy terms.
6. Test with a non-sensitive test submission and verify delivery to the client's inbox before publishing.
7. Install the form on the client's website or host it as a separate landing page.

## Important limitations
- The business must control its own Web3Forms account and destination inbox. Do not share one access key among unrelated businesses.
- The public access key is designed for client-side forms; it is not a password. Still, use spam protection and monitor submissions.
- The provider's free plan currently lists unlimited forms and up to 250 submissions/month. Verify the current recipient limits and feature availability before promising a particular setup to a client. Autoresponders and webhooks are paid-plan features.
- A static template is not a full CRM, appointment scheduler, AI receptionist, or guaranteed lead-generation service.
- Add a client-specific privacy notice and confirm that its handling of inquiry data complies with applicable rules before collecting real customer information.
