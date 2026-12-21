# LeadLatch

Public prototype for a simple lead-intake workflow aimed at home-service businesses.

## Status
This is a static frontend demo. It does not transmit or store submitted information, run an AI model, send texts, book appointments, or take payments. Do not use it to collect real customer personal information until a secure backend, privacy notice, retention policy, and business authorization are in place.

## Preview
Open `index.html` locally, or publish using GitHub Pages.

## Enable GitHub Pages
1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **Deploy from a branch**.
3. Select branch `main` and folder `/(root)`, then save.
4. Wait for the Pages deployment to finish. The URL should be `https://keirnanlamp.github.io/leadlatch/`.

## Before marketing
- Replace `REPLACE_WITH_BUSINESS_EMAIL` in `index.html` with a business contact email you control.
- Add a privacy policy and real lead-delivery backend before collecting actual customer data.
- Make all prices and features match what is genuinely available.
- Obtain customer permission for any email, SMS, or automated follow-up.

## Commercial model
A possible introductory pilot price is shown for discussion only. No customers, payments, or revenue are represented as secured. Revenue depends on customer acquisition, reliable delivery, and support.

## LeadLatch contact form
The public homepage includes a business inquiry form connected to Web3Forms. The access key is intentionally embedded in the browser-side form; Web3Forms documents this key as safe for client-side use. The form sends business name, contact name, email, optional website, business type, and inquiry message to the configured inbox. A consent checkbox is required.

The code has been committed, but a real email delivery has not yet been tested. Submit one clearly labeled test inquiry from the published site and confirm that the notification reaches the destination inbox. Check Spam/Junk if it does not appear. Do not use this contact form as a customer-client production service until a separate client-specific configuration and privacy review are completed.
