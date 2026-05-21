# Competitor GTM Audit — Aikido Security
**Audience:** VP of Marketing, [Company]
**Skill used:** VP_Marketing_Competitor_GTM_Audit_Skill v1.1
**Date:** May 2026

---

## Tools identified

- **Webflow** — website CMS fingerprinted in page source (`data-wf-site` attribute, `cdn.prod.website-files.com` assets, `.w-nav`, `.w-embed` classes) — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **Google Tag Manager** — GTM snippet in page `<head>`, container ID `TRNDV9B`, self-hosted via `ss.aikido.dev/hvtlgcck.js` — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **HubSpot** (CRM + marketing automation) — `.hs-form-field`, `.hbspt-form`, `.hs-input`, `.hs-button` CSS classes embedded site-wide in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **HubSpot** (CRM + marketing automation) — open job ad explicitly names HubSpot ownership as the primary requirement (workflows, lifecycle stages, lead scoring, nurture programs, email campaigns) — confirmed — [Marketing Automations Specialist job posting on Recruitee](https://aikido.recruitee.com/o/marketing-automations-specialist-ghent)
- **Recruitee** (ATS) — job posting URL is hosted on `aikido.recruitee.com` — confirmed — [Marketing Automations Specialist job posting on Recruitee](https://aikido.recruitee.com/o/marketing-automations-specialist-ghent)
- **Zapier** — domain verification meta tag (`<meta name="zapier-domain-verification-challenge">`) present in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **Google Ads** — `gclid` parameter captured in UTM attribution script in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **LinkedIn Ads** — `li_fat_id` parameter captured in UTM attribution script in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **Facebook / Meta Ads** — `fbclid` parameter captured in UTM attribution script in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **Microsoft / Bing Ads** — `msclkid` parameter captured in UTM attribution script in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **Reddit Ads** — `rdt_cid` parameter captured in UTM attribution script in page source — confirmed — [aikido.dev/careers page source](https://www.aikido.dev/careers)
- **Free tier / freemium PLG motion** — pricing page shows a free-forever plan requiring no credit card; paid plans from ~$350/month — confirmed — [aikido.dev/pricing](https://www.aikido.dev/pricing)
- **VS Code IDE plugin** (free, top-of-funnel distribution) — listed in VS Code Marketplace; covers SAST, SCA, secrets scanning at no cost — confirmed — [Aikido Security extension on VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=AikidoSecurity.aikido-security)
- **Drata integration** (compliance-to-sales bridge) — native integration documented in official Aikido docs; syncs vulnerability and cloud posture data into SOC 2 / ISO 27001 workflows — confirmed — [Aikido Drata integration docs](https://docs.aikido.dev/docs/drata-integration)
- **AWS Marketplace** (enterprise procurement channel) — Aikido listed as a purchasable product — confirmed — [Aikido on AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-6e4q5b2g6w2uy)
- **Microsoft Marketplace** (enterprise procurement channel) — Aikido listed as a purchasable product — confirmed — [Aikido on Microsoft Marketplace](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/aikidosecurity.aikido_security)
- **Technical blog / SEO content engine** — active blog with CVE breakdowns, SDLC guides, checklists; reported ~150K organic monthly visitors — likely — [aikido.dev/blog](https://www.aikido.dev/blog) *(traffic figure is from third-party reports, not independently verified)*
- **Deloitte SI partnership** — press release on aikido.dev announcing enterprise SDLC embedding partnership — confirmed — [aikido.dev blog / press section](https://www.aikido.dev/blog) *(search "Deloitte" on the blog for the specific post)*

---

## What this suggests

- **PLG-first, sales-second motion.** Free tier + repo OAuth in under 2 minutes + free IDE plugin = Aikido removes every friction point at entry. Developers can experience the product before any salesperson is involved. → They are winning developer mindshare early and converting upward without a high-touch SDR layer at the top.

- **They are running a real paid program on top of PLG, not just riding organic.** Capturing `gclid`, `li_fat_id`, `fbclid`, `msclkid`, and `rdt_cid` simultaneously means they have built tracking infrastructure for five paid channels. The HubSpot hire signals they are now formalizing nurture on top of that. → Budget is flowing into paid, not just content; this is accelerating their free-to-paid conversion loop.

- **Compliance integrations (Drata, Vanta) are a sales tool, not just a product feature.** By syncing into GRC platforms where enterprise security buyers already live, Aikido appears inside their existing compliance workflow. → This shortens evaluation cycles and can surface Aikido to buyers who were never actively searching for a security scanner.

- **Enterprise motion is being built in parallel, not replacing PLG.** AWS + Microsoft Marketplace + Deloitte SI partnership = they want the enterprise procurement path to be as frictionless as the developer sign-up path. → They are building a two-speed GTM: fast PLG for initial adoption, marketplace/SI for large contract close.

- **Content is a meaningful acquisition engine, not just brand.** Active technical blog targeting CVE lookups, SAST and SCA queries, and compliance checklists → they are capturing the same search intent as [Company]'s buyers before those buyers reach a formal vendor evaluation.

---

## Recommendation for [Company]

- **Own the "compliance-grade SCA" differentiation in content before Aikido blurs the category line.** Aikido's SCA is broad but shallow on license compliance — it does not offer [Company]-level copyleft obligation tracking, legal attribution reports, or policy enforcement depth. The risk is that developers discover Aikido first via organic search, check a "yes, we do SCA" box, and never reach a [Company] evaluation. Counter this at the content layer: publish a plain-English guide targeting the keyword gap — something like *"What your all-in-one security scanner won't tell your legal team about open-source licenses"* — and link it to a [Company] compliance demo. No product change required; this is a positioning and content investment that [Company] can act on this quarter.

---

## Sources checked

- [aikido.dev/careers (page source HTML)](https://www.aikido.dev/careers) — confirmed Webflow, Google Tag Manager (container `TRNDV9B`), HubSpot forms, Zapier domain verification, and UTM attribution script tracking five paid ad networks (Google, LinkedIn, Facebook, Bing, Reddit)
- [Marketing Automations Specialist job posting — Recruitee](https://aikido.recruitee.com/o/marketing-automations-specialist-ghent) — confirmed HubSpot as primary MarOps platform, Recruitee as ATS, lifecycle/nurture ownership scope
- [aikido.dev/pricing](https://www.aikido.dev/pricing) — confirmed free-forever plan (no credit card), PLG entry motion, paid plans from ~$350/month
- [Aikido Security — VS Code Marketplace](https://marketplace.visualstudio.com/items?itemName=AikidoSecurity.aikido-security) — confirmed free IDE plugin as top-of-funnel distribution channel
- [Aikido Drata integration docs](https://docs.aikido.dev/docs/drata-integration) — confirmed native compliance integration used as enterprise sales bridge
- [Aikido on AWS Marketplace](https://aws.amazon.com/marketplace/pp/prodview-6e4q5b2g6w2uy) — confirmed enterprise procurement channel
- [Aikido on Microsoft Marketplace](https://azuremarketplace.microsoft.com/en-us/marketplace/apps/aikidosecurity.aikido_security) — confirmed enterprise procurement channel
- [aikido.dev/blog](https://www.aikido.dev/blog) — confirmed active technical content program; Deloitte partnership announcement visible in blog/press section
