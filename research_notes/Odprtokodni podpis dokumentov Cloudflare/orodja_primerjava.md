# Open-source / self-hostable DocuSign alternatives (state as of late 2026)

Note: GitHub API and releases pages were not reachable (403 / empty pages), so exact "last release" dates for DocuSeal, OpenSign and LibreSign were NOT verified. Star counts come from repo page snapshots (snapshot date unknown, likely 2026).

## Which tools are actively maintained and production-ready?

### Takeaway
Documenso and DocuSeal are both clearly active (frequent 2026 releases, 16k and 19k stars) and are the production-ready candidates. OpenSign (7.4k stars) is smaller and I could not confirm release cadence. LibreSign is only relevant if you already run Nextcloud.

### Cited Findings
- Documenso: AGPL-3.0, 16.1k stars; stack TypeScript, React Router v7, Hono, Prisma, PostgreSQL, tRPC, Tailwind/shadcn — [GitHub](https://github.com/documenso/documenso)
- Documenso changelog: v2.21.1 on 22 Oct 2026, v2.21.0 on 19 Oct 2026, v2.20.0 on 8 Oct 2026 (recipient groups in signing order), v2.19.0 on 29 Sep 2026 — roughly weekly/biweekly releases — [search summary of documenso.com/changelog](https://documenso.com/changelog)
- DocuSeal: 19.3k stars, 2.0k forks; Ruby on Rails, Hotwire/Turbo, Vue, Tailwind — [GitHub](https://github.com/docusealco/docuseal)
- DocuSeal changelog top entry is 3.1.0 (document editor in template builder, security hardening; date not shown); earlier 2.4.3 added CLI and MCP server support; 2.3.x ran container as non-root — [DocuSeal changelog](https://www.docuseal.com/changelog)
- OpenSign: AGPL-3, 7.4k stars, 881 forks, 3,119 commits on `staging`; topics JavaScript, ReactJS, Node.js, MongoDB — [GitHub](https://github.com/OpenSignLabs/OpenSign)
- LibreSign: AGPL-3.0, only 849 stars; runs as a Nextcloud app (requires a compatible Nextcloud) — [GitHub](https://github.com/LibreSign/libresign)
- Documenso offers mobile/hosted cloud plus self-host; one-click deploys on Railway, Render, Koyeb, Elestio, Kubernetes — [GitHub](https://github.com/documenso/documenso)
- DocuSeal deploy: single `docker run` (port 3000), Docker Compose with Caddy auto-SSL, one-click Heroku/Railway/DigitalOcean/Render — [GitHub](https://github.com/docusealco/docuseal)
- OpenSign deploy: docker-compose + Caddyfile via install script, DigitalOcean one-click — [GitHub](https://github.com/OpenSignLabs/OpenSign)

### Inferences
- Maintenance burden is lowest with DocuSeal (single container + SQLite default) and moderate with Documenso (Postgres + .p12 cert). OpenSign needs a persistent MongoDB (heaviest of the three).
- Given ~100 envelopes/year, the cheapest "no maintenance" option may be the vendors' hosted plans rather than self-hosting (pricing below), though that is outside the open-source question.

### Gaps
- Exact last-release dates for DocuSeal 3.1.0, OpenSign, LibreSign not verified (GitHub releases not reachable).
- Other notable tools (e.g. Docuseal forks, Signaturely-like) not researched; no source reviewed.

## Infrastructure requirements (DB, storage, SMTP, Redis, hardware)

### Takeaway
Documenso: PostgreSQL 14+ and SMTP and a .p12 certificate are mandatory; S3 and Redis optional. DocuSeal: works with SQLite out of the box, optional Postgres/MySQL and S3/GCS/Azure. OpenSign: MongoDB required.

### Cited Findings
- Documenso requires PostgreSQL 14+ (MySQL/SQLite unsupported), SMTP (or resend/mailchannels), a .p12 signing certificate (without it signing fails), reverse proxy for TLS — [Documenso requirements](https://docs.documenso.com/docs/self-hosting/getting-started/requirements)
- Documenso hardware: minimum 1 CPU, 1 GB RAM, 10 GB; recommended 2+ cores, 2+ GB RAM, 20+ GB — [same](https://docs.documenso.com/docs/self-hosting/getting-started/requirements)
- Documenso stores documents in PostgreSQL by default; S3-compatible storage recommended for significant volume; Redis not required (Postgres job queue default; Redis 6.2+ only for BullMQ) — [same](https://docs.documenso.com/docs/self-hosting/getting-started/requirements)
- DocuSeal: default SQLite in container volume; optional PostgreSQL or MySQL via DATABASE_URL; file storage local disk, AWS S3, GCS or Azure; SMTP for notifications — [GitHub](https://github.com/docusealco/docuseal)
- OpenSign: MongoDB; the default bundled instance is not persistent and is wiped on restart, so you must supply your own persistent MongoDB URL — [GitHub](https://github.com/OpenSignLabs/OpenSign)
- LibreSign needs a Nextcloud installation — [GitHub](https://github.com/LibreSign/libresign)

### Inferences
- A single small VPS (2 vCPU / 2 GB) suffices for any of them at 100 envelopes/year. Cloudflare-hosted serverless is not a natural fit (all are long-running server apps with DB).

### Gaps
- Official hardware figures for DocuSeal and OpenSign not found.

## Features

### Takeaway
All three main tools cover templates, multiple signers, audit trail, API. Key paid-gated features differ: DocuSeal gates embedding, SSO, reminders, bulk send etc. behind Pro; OpenSign and Documenso gate some embedding/platform features too.

### Cited Findings
- DocuSeal: WYSIWYG PDF field builder (12 field types), multiple signers, automatic PDF eSignature and verification, API and webhooks, SMTP, mobile apps; Pro (paid) features: white-labeling, user roles, reminders, SMS verification, conditional fields, bulk send, SSO/SAML, embeddable signing/builder — [GitHub](https://github.com/docusealco/docuseal)
- OpenSign: hand-drawn/uploaded/typed signatures, multi-signer incl. sequential signing, email OTP for guests, expiry, rejection with reason, reusable templates and bulk send, audit trails and completion certificates, API keys, Zapier — [GitHub](https://github.com/OpenSignLabs/OpenSign)
- Documenso: recipient groups in signing order (v2.20.0), embedded signing (see pricing) — [changelog](https://documenso.com/changelog)
- LibreSign: signing order, roles, internal+external signers, reminders, traceable record, validation, API — [GitHub](https://github.com/LibreSign/libresign)
- Pricing read 2026-08-22: DocuSeal API/embedding needs Pro at $20/user/month + $0.20 per document signed in production (cloud); Documenso Individual $25/mo includes API, Teams $40/mo (5 users) embedded signing, Platform $250/mo unlimited API/white-label — [Verdocs comparison (competitor, treat with caution)](https://verdocs.com/blog/docuseal-vs-documenso)

### Gaps
- Whether self-hosted Documenso gates API/webhooks/embedding behind the paid plan vs. open core was not verified; Documenso's enterprise-edition folder terms not checked.
- Documenso audit-log / certificate of completion details not found on the pages fetched.

## License implications (internal use + calling API from own app)

### Takeaway
All are AGPL-3.0. Unmodified internal self-hosting is fine; calling the REST API from a separate own app is generally not a derivative work, but modifying the code or embedding it into proprietary software triggers AGPL source-sharing duties (or a commercial license). DocuSeal adds an attribution term.

### Cited Findings
- DocuSeal is AGPL-3.0 with Section 7(b) additional terms: must retain original DocuSeal attribution in interactive UIs; no other restrictions in that file — [LICENSE_ADDITIONAL_TERMS summary](https://raw.githubusercontent.com/docusealco/docuseal/master/LICENSE_ADDITIONAL_TERMS), [GitHub](https://github.com/docusealco/docuseal)
- Secondary sources: unmodified commercial self-hosting is permitted; modification/forking/linking into proprietary apps requires AGPL compliance or a commercial license from DocuSeal LLC — [search summary](https://www.docuseal.com/on-premises), [WZ-IT](https://wz-it.com/en/blog/documenso-vs-docuseal-comparison/)
- Both DocuSeal and Documenso sell commercial licenses; AGPL s.13 extends source obligation to users interacting over a network; whether API calls alone trigger it depends on whether the integration forms a combined/derivative work — [Verdocs](https://verdocs.com/blog/docuseal-vs-documenso) (competitor with an interest; not legal advice)
- OpenSign: AGPL-3 — [GitHub](https://github.com/OpenSignLabs/OpenSign); LibreSign AGPL-3.0 — [GitHub](https://github.com/LibreSign/libresign)

### Inferences
- Using the API over HTTP from your own separate application, with unmodified upstream, is the low-risk pattern; AGPL obligations arise only if you modify the signing software and offer it to network users. Have counsel confirm if embedding signing UI in a product offered to third parties.

### Gaps
- No authoritative legal opinion found; DocuSeal/Documenso commercial license terms and prices not found. OpenSign's possible extra license terms were not verified.

## eIDAS level and legal validity caveats (EU/Slovenia)

### Takeaway
Out of the box these tools give a simple electronic signature (SES) plus an audit trail and a cryptographic PDF seal, which suffices for your stated need. Self-signed certificates give integrity but not identity trust; AES/QES requires a trust service provider (Documenso documents a CSC integration).

### Cited Findings
- Documenso: self-signed X.509 certificate is "free and suitable for most use cases"; PDF readers warn the issuer is untrusted but any modification still invalidates the signature; CA-issued certificates are an alternative — [Documenso signing certificates](https://docs.documenso.com/docs/concepts/signing-certificates)
- Documenso CSC transport enables AES and QES under eIDAS; CSC mode is instance-wide, one provider per install — [Documenso CSC docs](https://docs.documenso.com/docs/self-hosting/configuration/signing-certificate/csc-qes) (via search summary; full steps not read)
- DocuSeal: described by a German guide as SES under eIDAS; qualified level needs a trust service provider which neither tool replaces — [WZ-IT](https://wz-it.com/en/blog/documenso-vs-docuseal-comparison/), [korben.info](https://korben.info/en/docuseal-sign-documents-own-server.html) (third-party, not vendor claims)
- A DEV Community article claims self-signed PKCS#12 meets eIDAS; this conflicts with QES requirements and should not be relied on — [DEV](https://dev.to/selfhostingsh/documenso-vs-docuseal-29jm)
- OpenSign: email OTP for guest signers and completion certificates (identity assurance still SES-level) — [GitHub](https://github.com/OpenSignLabs/OpenSign)
- LibreSign page does not state signature levels — [GitHub](https://github.com/LibreSign/libresign)

### Inferences
- Under eIDAS Art. 25 a simple signature cannot be denied legal effect solely for being electronic; evidential weight depends on the audit trail (IP, timestamps, email verification). This is my background knowledge, not from fetched sources, so verify against Slovenian ZEPEP / counsel. Contracts requiring written form with qualified signature or notarization (e.g. certain real-estate or corporate acts) are not covered by SES.
- Recommended: use a CA-issued or at least consistent certificate, keep audit trail PDFs and logs backed up, and email OTP for higher evidential value.

### Gaps
- No source on Slovenian-specific rules (ZEPEP) or Slovenian courts' treatment retrieved.
- Vendors' own official eIDAS-level statements for DocuSeal and OpenSign not found.
