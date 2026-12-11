# Cloud vs self-hosting pricing and API of open-source e-signature tools (Documenso, DocuSeal, OpenSign) vs DocuSign — state Dec 2026

Note: all prices fetched Dec 2026 from vendor pages; most are shown in USD ("$", currency not named). No EUR prices found. Slovenian VAT (22%) not included anywhere unless noted.

## 1. Which cloud plan is needed for API access and ~100 envelopes/year, and yearly cost?

### Takeaway
Cheapest cloud option with a production API is OpenSign Professional (~$120/yr on annual billing, credits cap uncertain), then DocuSeal Pro (~$220/yr incl. 100 API docs), then Documenso Individual ($300/yr). Documenso Free includes API but caps at 5 docs/month (max 60/yr), so it cannot cover 100/yr unless usage is evenly spread over 20+ months.

### Cited Findings
- Documenso: Free $0, 5 documents/month, up to 10 recipients/doc; Individual $25/mo or $300/yr, unlimited docs, "personal use" API; Teams $40/mo or $480/yr (5 users, extra $8/user/mo, automation API, embedded signing); Platform $250/mo or $3,000/yr (unlimited API, white-label embedded signing); Enterprise custom — [Documenso pricing](https://documenso.com/pricing)
- Documenso Free has API access under the same five-document limit (per OpenSign's competitor comparison, so partisan source) — [OpenSign vs Documenso](https://www.opensignlabs.com/opensign-vs-documenso)
- Documenso plan resource limits: Free 5 docs/month, 10 total recipients, 3 direct templates; paid/self-hosted/enterprise unlimited — [Documenso rate limits](https://docs.documenso.com/developers/public-api/rate-limits)
- DocuSeal cloud: Basic $0 (10 signature-request emails/month, NO API, webhooks, embedding); Pro $20/user/month or $200/user/year (unlimited emails, webhooks, reminders, teams, SSO) — [DocuSeal pricing](https://www.docuseal.com/pricing)
- DocuSeal API/embedding: production $0.20 per signed document, needs at least one Pro seat; sandbox free and unlimited; a submission with multiple files/signers = 1 document; same fee on cloud and on-prem — [DocuSeal pricing](https://www.docuseal.com/pricing)
- DocuSeal on-prem: Open Source free (own SMTP, webhooks, self-signed cert; no embedding); on-prem Pro $240/user/yr; paid eSignature API on-prem also $0.20/completion — [DocuSeal pricing](https://www.docuseal.com/pricing)
- DocuSeal Pro add-ons: EU Qualified Signature $2–$4 each, ID verification $2, KBA $2/attempt — [DocuSeal pricing](https://www.docuseal.com/pricing)
- OpenSign: Free (unlimited e-signatures, sandbox API tokens only); Professional $9.99/mo on yearly view with 240 premium credits/yr; Teams $19.99/user/mo yearly view, 500 credits/yr; live API tokens and live webhooks require Professional or Teams; one document up to 10 signers — [OpenSign vs Documenso](https://www.opensignlabs.com/opensign-vs-documenso)
- OpenSign third-party sources conflict: $9.99 (annual) vs $29.99 (likely monthly) and 240 credits/yr vs 100 API signatures; no official pricing page text retrievable — [Verdocs](https://verdocs.com/blog/opensign-pricing), [SpotSaaS](https://www.spotsaas.com/product/opensign/pricing)

### Inferences
- Yearly cost for ~100 envelopes with production API: DocuSeal Pro annual = $200 + 100×$0.20 = ~$220 (monthly billing: $240 + $20 = $260). Documenso Individual = $300 (API described as "personal use"; Teams $480 if automation/embedding needed). OpenSign Professional ≈ $120 (annual billing) — if credits = 240/yr covers 100 sends. Free tiers insufficient: Documenso 60/yr cap; DocuSeal Basic no API; OpenSign Free sandbox only.
- Documenso Individual's "personal use" API wording may or may not suit a business integration; Teams ($480) is the unambiguous business tier. Verify with vendor.

### Gaps
- Official OpenSign pricing page content could not be retrieved (page is JS/redirect); credit consumption per API call and per-signer unverified.
- Whether Documenso Individual API is allowed for business/production automation not confirmed.
- No EUR prices; DocuSeal EU cloud (docuseal.eu) pricing page not retrieved (assume same as global — unverified).

## 2. Comparison with self-hosting (VPS + SMTP + backup + time) and DocuSign

### Takeaway
Self-hosting infrastructure is cheap (~€66/yr VPS excl. VAT) but needs maintenance time, a signing certificate, and SMTP; DocuSign Starter API plan is $600/yr (40 envelopes/mo), i.e. 2.7–5x the cloud open-source options. For 100 envelopes/yr, cloud open-source at $120–300 likely beats self-hosting once your time is valued.

### Cited Findings
- Hetzner Cloud: cheapest shared-resource plan from €5.49/month excl. VAT (page also lists €5.99 cost-optimized, "currently not available" on one listing); locations Falkenstein, Nuremberg, Helsinki (EU) plus Singapore, USA; backup add-on price not shown on page — [Hetzner Cloud](https://www.hetzner.com/cloud/)
- Documenso self-host requires PostgreSQL 14+, email, reverse proxy with TLS, a .p12 certificate; optional S3 storage; Community Edition AGPL-3.0, Enterprise commercial licence — [OpenSign vs Documenso](https://www.opensignlabs.com/opensign-vs-documenso)
- OpenSign self-host: Docker + MongoDB, email, local/S3 storage, PFX/P12 cert; sample self-signed cert not trusted by Adobe Acrobat; MongoDB auth off by default — [OpenSign vs Documenso](https://www.opensignlabs.com/opensign-vs-documenso). A third-party says API use on self-hosted OpenSign still requires a paid plan (unverified) — [Verdocs](https://verdocs.com/blog/opensign-pricing)
- DocuSeal Open Source self-host: free, unlimited, own SMTP, webhooks included, self-signed cert, no embedding/SMS/bulk/SSO; support via GitHub — [DocuSeal pricing](https://www.docuseal.com/pricing)
- DocuSign Developer (API) plans, annual billed upfront: Starter $600/yr ($50/mo), 40 envelopes/month, SDKs/OAuth/usage center; Intermediate $3,600/yr, 100 env/month; Advanced $5,760/yr, 100 env/month (PowerForms, Bulk Send); Enhanced custom, 5-user min; embedded signing not in Starter/Intermediate per comparison table; currency "$" unnamed — [DocuSign developer plans](https://ecom.docusign.com/plans/developer)
- Third-party: embedded signing needs Enhanced plan (custom) — [WebSearch summary of signeasy etc.](https://signeasy.com/blog/business/docusign-api-pricing)

### Inferences
- Self-host yearly: VPS ~€66 + SMTP (free tiers of transactional providers typically suffice for 100 envelopes; not verified) + backup (Hetzner backups typically ~20% of server price — not verified here) ≈ €80–100/yr excl. VAT, plus maintenance assumption (e.g. 2–4 h/yr updates, plus incident risk; at €50/h = €100–200/yr). Total roughly equal to or above cloud OpenSign/DocuSeal, so self-hosting pays off mainly for data control, not cost, at this volume.
- DocuSign's user's current plan (standard eSignature, 100 envelopes/yr) price was not retrieved; DocuSign API Starter at $600/yr is the comparable API plan (user's volume 100/yr is far below its 480/yr allowance).

### Gaps
- DocuSign standard (non-developer) plan prices (Personal/Standard/Business Pro) in EUR for Slovenia: pricing page returned 404; not verified.
- Hetzner backup price, SMTP provider prices not retrieved.
- Maintenance time estimates are assumptions, not sourced.

## 3. EU data location and GDPR DPA of cloud versions

### Takeaway
Documenso Cloud (EU data centres, DPA on request) and DocuSeal's separate docuseal.eu (Ireland, DPA e-signable) have explicit EU statements; OpenSign cloud has no verifiable EU/DPA information.

### Cited Findings
- Documenso Cloud: "Application data is stored in data centres within the European Union"; backups in geographically separate EU locations; DPA available on request via support@documenso.com; sub-processor list not published on page — [Documenso GDPR docs](https://docs.documenso.com/docs/compliance/gdpr)
- DocuSeal: servers in Ireland for EU users; docuseal.eu data "stored and processed within the EU"; DPA signable electronically at console.docuseal.eu/dpa; sub-processors include AWS (US, IE), Stripe, HubSpot, Rollbar, Google (US), Twilio (US, IE), eID Easy (EE) — [DocuSeal GDPR](https://www.docuseal.com/privacy/gdpr)
- DocuSeal API base URLs: global api.docuseal.com, EU api.docuseal.eu — [DocuSeal API](https://www.docuseal.com/docs/api)
- OpenSign: pricing/comparison page contains no EU residency or DPA info — [OpenSign vs Documenso](https://www.opensignlabs.com/opensign-vs-documenso)

### Inferences
- DocuSeal EU still uses US sub-processors for email/CRM/error logs (possible transfer-impact point). Documenso sub-processors undisclosed publicly.
- A third page on mintlify.com claims Documenso EU hosting too but origin unverified (not relied on).

### Gaps
- OpenSign EU hosting/DPA: not found (check privacy policy/T&C, ask vendor).
- Documenso docs contain an apparently contradictory line (search summary) that no DPA is required; unresolved.

## 4. API capabilities and stability

### Takeaway
DocuSeal has the most straightforward template-submission API with documented SDKs and EU endpoint; Documenso has a comprehensive v2 envelope API with SDKs and documented rate limits but is mid-migration from v1 documents/templates; OpenSign API docs could not be verified.

### Cited Findings
- Documenso: base https://app.documenso.com/api/v2 (self-host uses own URL); API key in Authorization header; groups: documents, recipients, fields, templates, envelopes; "documents and templates are being deprecated and replaced by envelopes"; guides may lag behind OpenAPI reference — [Documenso API](https://docs.documenso.com/developers/public-api)
- Documenso rate limit: 1,000 req/min per IP across v1, v2, v2-beta; 429 with Retry-After and X-RateLimit-* headers; admins can set per-org quotas — [Documenso rate limits](https://docs.documenso.com/developers/public-api/rate-limits)
- Documenso webhooks: HTTP POST, document events (created, sent, opened, signed, completed, rejected, cancelled), recipient events, template events; v2 webhooks follow signed Standard Webhooks spec — [Documenso webhooks](https://docs.documenso.com/developers/webhooks)
- Documenso SDKs: official TypeScript (@documenso/sdk-typescript), Python (Speakeasy-generated), Go (marked beta); v2 API reportedly exited beta with Documenso 2.0 (search summary); embedded editor V2 included with Enterprise — [GitHub TS SDK](https://github.com/documenso/sdk-typescript), [PyPI](https://pypi.org/project/documenso_sdk/)
- DocuSeal API: auth header X-Auth-Token; POST /submissions (from template), also /submissions/pdf, /docx, /html; GET /submissions/{id}; GET /submissions/{id}/documents (final signed PDFs once complete); webhooks form.viewed/started/completed/declined, submission.created/completed/expired/archived; SDKs JS/TS, Python, Ruby, PHP, Java, C#, Go; CLI, Postman/OpenAPI, MCP server; no rate limits documented — [DocuSeal API](https://www.docuseal.com/docs/api)
- OpenSign: sandbox tokens on all plans; live tokens + webhooks need paid plan — [OpenSign vs Documenso](https://www.opensignlabs.com/opensign-vs-documenso)

### Inferences
- Documenso's ongoing v1->v2/envelope migration implies breaking-change risk for integrations; DocuSeal API seems simpler and stable for create-from-template -> webhook -> download flow. Embedded signing: DocuSeal (paid $0.20/doc), Documenso Teams/Platform.

### Gaps
- OpenSign API endpoints, base URL, auth, rate limits, SDKs: docs.opensignlabs.com pages returned 404; unverified.
- Documenso exact create-from-template/send/download endpoint paths and DocuSeal webhook signing/retry details not retrieved.
- DocuSeal rate limits not documented on fetched page.
