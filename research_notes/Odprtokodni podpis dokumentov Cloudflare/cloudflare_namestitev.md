# Open-source e-signature apps (Documenso, DocuSeal, OpenSign) on Cloudflare, as of Dec 2026

## Can any of these run fully serverless on Cloudflare Workers/Pages? What is the closest working setup?

### Takeaway
I found no evidence that Documenso, DocuSeal or OpenSign officially support Workers/Pages, and none of their READMEs mention Cloudflare. Their stacks (Rails + SQLite/Postgres, Node 24 + Prisma + Postgres, Parse Server + MongoDB) point to Docker as the supported path. The closest Cloudflare-native option is Cloudflare Containers (GA since April 2026), but its disk is ephemeral, so it needs an external DB and S3 storage.

### Cited Findings
- Documenso stack: TypeScript, React Router v7, Hono server, Prisma ORM, tRPC; PDF libraries @libpdf/core, pdf.js, @cantoo/pdf-lib; AGPL-3.0; requires Node.js v24+ and PostgreSQL. Supported hosting: Docker, Docker Compose, Railway, Kubernetes, manual; one-click on Railway, Render, Koyeb, Elestio. No mention of Cloudflare or serverless. — [Documenso GitHub](https://github.com/documenso/documenso)
- Documenso self-hosting needs PostgreSQL, S3-compatible file storage, SMTP, and a signing certificate you generate yourself (the app starts without it, but signing fails). Built-in outbound-request SSRF checks are "best-effort" and fail open, so you secure the network yourself. — [Documenso self-hosting docs](https://docs.documenso.com/docs/self-hosting)
- DocuSeal stack: Ruby on Rails (Hotwire, Vue, Tailwind); AGPL-3.0 with additional terms; Docker/Compose or one-click Heroku, Railway, DigitalOcean, Render. SQLite by default, PostgreSQL or MySQL via `DATABASE_URL`. Storage on local disk, AWS S3, GCS or Azure. SMTP for email; API and webhooks. Docker Compose uses Caddy for automatic SSL. No Cloudflare mention. — [DocuSeal GitHub](https://github.com/docusealco/docuseal)
- DocuSeal has an official guide for Google Cloud Run (image docker.io/docuseal/docuseal:latest), a Koyeb guide using Neon Postgres plus Backblaze B2 for documents, and Vultr/Northflank/Railway guides. I found no Cloudflare-specific official guide. — [DocuSeal on Cloud Run](https://www.docuseal.com/docs/deploying-docuseal-on-google-cloud-run); [Koyeb tutorial](https://www.koyeb.com/tutorials/how-to-set-up-docuseal-on-koyeb-to-sign-and-manage-digital-documents); [Vultr guide](https://docs.vultr.com/how-to-deploy-docuseal-open-source-document-signing-platform.md)
- OpenSign: React web app + Node.js API on Parse Server + MongoDB; AGPL-3.0; typical Docker Compose has server, client, MongoDB and Caddy; MongoDB needs at least about 500 MB RAM; listed minimum 1 vCPU / 2 GB RAM (4 GB recommended). Signing links are built from the request host, so UI and API must answer on the same domain. These details come from third-party self-hosting listings, not OpenSign's own docs. — [selfhosting.sh OpenSign](https://selfhosting.sh/apps/opensign/); [Railway OpenSign template](https://railway.com/deploy/opensign-1)
- Workers limits: CPU time per request 10 ms (Free) or up to 5 min, default 30 s (Paid); 128 MB memory per isolate; 64 MiB uncompressed Worker size. — [Workers limits](https://developers.cloudflare.com/workers/platform/limits/)
- Next.js on Workers is possible through the OpenNext adapter (a different Next.js app's guide describes it; R2 only for ISR cache). — [next-ai-draw-io Cloudflare deploy doc](https://raw.githubusercontent.com/DayuanJiang/next-ai-draw-io/main/docs/en/cloudflare-deploy.md)
- Cloudflare Containers: GA announced 13 April 2026 on Workers Paid; Active-CPU pricing; Docker Hub image support; higher concurrency limits. — [Containers GA changelog](https://developers.cloudflare.com/changelog/post/2026-04-13-containers-sandbox-ga/)
- Container disk is ephemeral by default: a stopped instance restarts with a fresh disk from the image. Cold start often 1-3 s. Snapshots exist only with the `durable_object` scheduling policy; R2 can be mounted via FUSE (no SSD-like performance). After a stop, the next start may land in a different location. Placement is not user-controlled by region. — [Containers architecture](https://developers.cloudflare.com/containers/platform-details/architecture/)
- Containers pricing: Workers Paid ($5/mo) includes 25 GiB-h memory, 375 vCPU-min, 200 GB-h disk; overage $0.0000025/GiB-s memory, $0.000020/vCPU-s, $0.00000007/GB-s disk. Instance types: lite (1/16 vCPU, 256 MiB), basic (1/4 vCPU, 1 GiB, 4 GB disk), standard-1 (1/2 vCPU, 4 GiB), standard-2 (1 vCPU, 6 GiB), up to standard-4 (4 vCPU, 12 GiB). Egress NA/EU $0.025/GB with 1 TB included. Each container has its own Durable Object billed separately. — [Containers pricing](https://developers.cloudflare.com/containers/pricing/)
- Hyperdrive works with any Postgres/MySQL including Neon and Supabase, on Free and Paid plans. — [Hyperdrive docs](https://developers.cloudflare.com/hyperdrive/)
- Searches for community guides or templates for Documenso/DocuSeal/OpenSign on Cloudflare Workers/Containers returned nothing relevant. The Documenso issue tracker snapshot (about 2024) showed no Cloudflare issue. — [Documenso issues](https://www.github.com/documenso/documenso/issues)

### Inferences
- Rails (DocuSeal) cannot run on Workers' JS/Wasm isolates (my inference; I found no source saying Ruby is supported). Documenso and OpenSign depend on Prisma, heavy PDF processing and a long-running Node server, which would collide with the 128 MB memory and isolate model. Treat fully serverless on Workers as not feasible or unsupported for all three.
- Cloudflare Containers could technically run the official Docker images, but no source confirms anyone has done it. Because the disk is ephemeral and the 1-3 s cold start affects signing links, it fits poorly for a stateful signing app unless DB (Neon/Supabase) and storage (R2 via S3 API) are fully external. It adds cost and complexity for about 100 envelopes a year.
- Closest working setup: run the official Docker image (Documenso or DocuSeal) on a small VPS, front it with Cloudflare (DNS, WAF, Tunnel), store files in R2 and use Neon/managed Postgres.
- Documenso's S3 storage and Postgres are the cleanest match for R2 + Neon/Supabase. DocuSeal can use S3 as well. OpenSign requires MongoDB (e.g. Atlas), which is not a Cloudflare service.

### Gaps
- No primary source confirming whether Documenso, DocuSeal or OpenSign work on Cloudflare Containers or Workers; I did not test it and found no community report.
- Did not verify OpenSign's own docs (only third-party summaries) or R2 compatibility for each app's S3 adapter (R2 is S3-compatible, but no source tested it with these apps).
- Containers limits page (max instances, regions) was not retrieved.
- Documenso public API page (fetch returned 404) and DocuSeal self-hosting docs page (404) were not read; API availability on self-hosted installs is unconfirmed here. DocuSeal's README confirms API and webhooks exist, while some features (HTML template API, embedding) are Pro-only.

## Cheapest zero-maintenance architecture and rough monthly cost

### Takeaway
The practical low-maintenance option is one small EU VPS running Docker (Documenso or DocuSeal) behind Cloudflare Tunnel, with R2 (EU jurisdiction) for files, a managed Postgres, and an SMTP/email provider. Roughly EUR 5-10/month all-in is plausible, mostly the VPS; Cloudflare-side items are about $0. "Zero maintenance" is not literally achievable, since OS and Docker updates remain.

### Cited Findings
- Hetzner shared Cloud servers: sources disagree and are secondary. Reported figures range from about EUR 3.79 (older CX22) to about EUR 4.35-4.55; another source reports 2026 price hikes (latest 15 June 2026; a CX23 that launched at EUR 2.99 now EUR 5.49) and some plans unavailable; prices exclude VAT; IPv4 adds about EUR 0.50/month. — [Better Stack Hetzner review](https://betterstack.com/community/guides/web-servers/hetzner-cloud-review/); [Bitdoze](https://www.bitdoze.com/hetzner-cloud-cost-optimized-plans/); [Vincent Schmalbach](https://www.vincentschmalbach.com/hetzner-cheap-cloud-unavailable-price-increases/)
- R2 Standard: $0.015/GB-month rising to $0.0185 (new subscriptions from 1 Jan 2027; existing keep $0.015 until 15 Mar 2027); free tier 10 GB-month, 1M Class A, 10M Class B ops; egress free for all classes. — [R2 pricing](https://developers.cloudflare.com/r2/pricing/)
- Neon Free plan: $0, permanent, 1 GB storage per project, 100 CU-hours/month, scales to zero after 5 minutes, 6-hour history window (so weak as a backup); paid Launch $0.106/CU-hour, $0.35/GB-month storage. — [Neon pricing](https://neon.com/pricing)
- Workers Paid: $5/month, 10M requests and 30M CPU-ms included. — [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/)
- Cloudflare Zero Trust Free: up to 50 users, no time limit, includes Access, Gateway, WARP; 24-hour log retention, community support only; payment details required at signup; paid is $7/user/month (sources disagree on whether the first 50 seats stay free on pay-as-you-go). — [Zerometric 2026 analysis](https://zerometric.net/research/cloudflare-zero-trust-free-plan-limits-2026/); [search summary of pricing sources](https://leanopstech.com/blog/cloudflare-zero-trust-pricing/)
- Tunnel pattern: run cloudflared as a container with a tunnel token, do not publish the app's port on the host, map a public hostname to e.g. `http://docuseal:3000`, set app public URL variables to the HTTPS domain; optionally put Nginx between tunnel and app. Cloudflare Access can be added as a self-hosted application. — [Dashy Cloudflare tunnel docs](https://dashy.to/docs/authentication/cloudflare-tunnel); [n8n community thread](https://community.n8n.io/t/securely-self-hosting-n8n-with-docker-cloudflare-tunnel-the-arguably-less-painful-way/93801?tl=en)
- Cloudflare Containers cost for an always-on small instance: pricing is per-second on provisioned memory/disk plus active CPU, with Workers Paid at $5/month base (see pricing numbers above). — [Containers pricing](https://developers.cloudflare.com/containers/pricing/)

### Inferences
- Rough monthly budget (my estimate, not sourced as a total): VPS about EUR 4.5-7 incl. IPv4 (before VAT) + R2 about $0 (100 envelopes/year is far below 10 GB) + Cloudflare DNS/Tunnel/Access/WAF/Turnstile $0 + Neon free $0 (or local Postgres in Docker, $0) + email $0-1 = about EUR 5-8/month. Excluding VAT.
- Cloudflare Containers alternative: Workers Paid $5/month minimum plus container usage. A basic instance (1 GiB, 4 GB disk) active only during use would likely stay in or near the included allowances, so about $5-6/month, but with the ephemeral disk and cold-start trade-offs. This is my calculation from the quoted rates, not verified.
- Cheapest in sysadmin effort: use the hosted vendor (not self-hosting) if "no sysadmin" is paramount; this was outside my sources and is unresearched here.

### Gaps
- Current official Hetzner price list not retrieved; figures are from secondary sources that disagree. The user should check the console.
- Cloudflare Tunnel's own pricing page was not retrieved; "free" is reported by third-party guides only.
- No source for a full end-to-end cost example on Cloudflare for these apps.
- Neon EU region availability not confirmed from the page fetched.

## Protecting the admin UI while keeping signing links public; WAF and Turnstile

### Takeaway
Cloudflare Access supports Allow, Bypass and Service Auth policies, so a path-scoped design (Access on admin/login paths, Bypass on public signing and API paths) is feasible, but the exact path layout per app must be tested. Signing links must remain publicly reachable or recipients cannot sign.

### Cited Findings
- Access policy actions: Allow, Bypass (disables Access enforcement, requests not logged, cannot use identity rules such as email), Service Auth (service tokens/mTLS). Bypass and Service Auth are evaluated first, then Block/Allow. The docs give an example of an application scoped to a path (`test.example.com/admin/...`) with a Bypass policy for a public endpoint. — [Access policies](https://developers.cloudflare.com/cloudflare-one/policies/access/)
- OpenSign builds emailed signing links from the request host, so API and UI must answer on the same domain. — [selfhosting.sh OpenSign](https://selfhosting.sh/apps/opensign/)
- Documenso warns you must secure your own network because built-in SSRF checks fail open. — [Documenso self-hosting docs](https://docs.documenso.com/docs/self-hosting)

### Inferences
- Because the user will call the tool's API from their own app, the API path needs either Access Service Auth (service token headers) or Bypass plus the app's own API-token auth. Service tokens would add header handling on the caller side. I have not verified each app's exact URL paths for public signing (e.g. `/sign/...` in Documenso, `/s/...` in DocuSeal) or for the API; these must be checked before writing Access rules.
- Simpler alternative: leave the whole app public (Documenso/DocuSeal have their own logins) and add WAF rate limiting/Turnstile, or restrict the admin only via Access on the login/dashboard path.

### Gaps
- Did not find primary docs on WAF free-plan rules or Turnstile integration, and no confirmation that Turnstile is supported by any of the three apps.
- No source on the exact public path lists for signing links and API in each app.

## Email (Cloudflare Email Service vs SMTP providers), DNS, deliverability

### Takeaway
Cloudflare Email Sending is in public beta (since 16 April 2026), usable from Workers or REST and an SMTP endpoint, with automatic SPF/DKIM/DMARC setup. Because Documenso and DocuSeal send via SMTP and it is beta, a mature SMTP provider is the safer choice. I could not verify prices of Resend/Brevo/SES/Mailgun.

### Cited Findings
- Email Sending public beta announced 16 April 2026: Workers binding `env.EMAIL.send()`, REST API, attachments, custom headers; authenticated SMTP beta at smtp.mx.cloudflare.net port 465; requires Workers Paid for arbitrary recipients. — [Changelog](https://developers.cloudflare.com/changelog/post/2026-04-16-email-sending-public-beta/); [Email Service changelog](https://developers.cloudflare.com/changelog/product/email-service/)
- Pricing: Workers Paid includes 3,000 outbound emails/month, then $0.35 per 1,000; sends to verified destination addresses are free on every plan; Free plan can only send to verified addresses. — [Email Service pricing](https://developers.cloudflare.com/email-service/platform/pricing/)
- Adding a domain configures SPF, DKIM and DMARC records automatically (per Cloudflare's blog). — [Cloudflare blog](https://blog.cloudflare.com/email-for-agents)
- Email Routing (inbound) is free and has existed for years. — [Cloudflare blog](https://blog.cloudflare.com/email-for-agents)
- DocuSeal and Documenso send email via SMTP. — [DocuSeal GitHub](https://github.com/docusealco/docuseal); [Documenso docs](https://docs.documenso.com/docs/self-hosting)
- A third-party source notes Cloudflare's SMTP endpoint was reported in beta; the blog post itself does not mention SMTP while the changelog does (small inconsistency between the two Cloudflare pages).

### Inferences
- At 100 envelopes/year (a few hundred emails), any provider's free tier covers it; Cloudflare's 3,000/month inclusion also covers it if Workers Paid ($5) is already needed. Otherwise a free SMTP tier (Resend, Brevo, SES) would be $0.
- For GDPR, choose an EU-region sender (e.g. SES eu-central-1, Brevo, Mailgun EU) and sign a DPA; I did not research these.
- Set SPF, DKIM, DMARC for the sending domain; use a subdomain for transactional mail. Cloudflare DNS can host the records (DNS-only, not proxied, for mail hosts).

### Gaps
- No pricing or EU-residency data retrieved for Resend, Brevo, SES, Mailgun.
- Cloudflare Email Service sending limits/rate caps and whether SMTP is still beta by Dec 2026 not verified.

## Data residency, GDPR, backups, other pitfalls

### Takeaway
R2 supports an EU jurisdiction (immutable per bucket), which helps GDPR for stored PDFs. The VPS and DB location, and Cloudflare's proxying of traffic, are separate considerations. Backups need a deliberate plan.

### Cited Findings
- EU jurisdiction R2 buckets: create via dashboard (Specify jurisdiction, EU), `wrangler r2 bucket create <name> --jurisdiction eu`; S3 endpoint is `https://<ACCOUNT_ID>.eu.r2.cloudflarestorage.com` (cannot access resources outside that jurisdiction); jurisdiction cannot be changed after creation; Logpush does not work with jurisdiction-restricted buckets. — [R2 data location](https://developers.cloudflare.com/r2/reference/data-location/)
- Container placement is not region-selectable in the docs fetched; Durable Object jurisdiction affects placement (separate Placement page, not read). — [Containers architecture](https://developers.cloudflare.com/containers/platform-details/architecture/)
- Neon free plan has a 6-hour history window and 1 manual snapshot per project; paid plans bill $0.35/GB-month storage. — [Neon pricing](https://neon.com/pricing)
- Documenso requires you to generate your own signing certificate; without it signing fails. — [Documenso docs](https://docs.documenso.com/docs/self-hosting)
- Container disk is ephemeral; on Cloudflare Containers any SQLite/local files are lost on sleep. — [Containers architecture](https://developers.cloudflare.com/containers/platform-details/architecture/)

### Inferences
- Choose a Hetzner EU location (Germany/Finland) and an EU Postgres (Neon Frankfurt if available, or Postgres in Docker on the VPS) to keep data in the EU; both unverified in my sources.
- Backups: nightly `pg_dump` to the EU R2 bucket (or a second bucket) plus Hetzner snapshots; R2 objects themselves should have versioning/second copy considered. Keep a backup of the signing certificate and env secrets, since losing the certificate breaks verification continuity (my inference).
- Pitfall: Cloudflare proxy upload limits (request body size on Free plan is documented elsewhere at 100 MB; not verified here) are not a concern for typical PDFs.
- Pitfall: with the Tunnel pattern, the public URL env variable (NEXT_PUBLIC_WEBAPP_URL for Documenso etc.) must equal the HTTPS public domain or emailed links break (OpenSign explicit; others by analogy, unverified).
- AGPL-3.0 applies to all three; calling via API from the user's own app is generally fine, but modifications exposed over a network must be published. DocuSeal adds extra terms. A legal check was not performed.
- eIDAS: advanced/qualified signature levels are outside what I researched; no source confirms these apps meet SES/AES/QES requirements in Slovenia.

### Gaps
- No verification of Cloudflare's EU-only data processing options (Data Localization Suite) or whether Tunnel/proxy traffic transits non-EU PoPs; not researched.
- No sources on DPAs, Slovenian-specific legal validity, or Cloudflare Turnstile GDPR posture.
- No primary data on restore procedures for these apps.
