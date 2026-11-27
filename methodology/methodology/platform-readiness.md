# Track B: Platform Readiness

**Question:** What is the site built on, and can agents reach and parse it reliably?

Most of this track is collected by a script (`website-audit/tools/platform_probe.py`), so it is repeatable and costs no model calls. Checks a script can't settle are marked *manual*.

## CMS profile (recorded, not scored)

| ID | Tier | Item | Source | What to record |
|---|---|---|---|---|
| PR1 | + | Is there a CMS, and which one? | [Roadmap] | Product and version if exposed, confidence (High/Medium/Low/Unknown), and the signals observed. |
| PR2 | + | CMS coverage | [Proposed] | How many of the sites and subdomains used in the Track A reference answers run on the main CMS? List the others, including departmental sites. |

The roadmap calls a CMS a foundation that every government needs. The audit records it rather than scoring it, so that it can **test** that claim: do sites on a modern CMS actually do better in Track A?

**Signals to check:** generator meta tags, response headers and cookies, asset and admin paths, HTML and template fingerprints, vendor footer credits. Products to expect include Drupal, WordPress, Sitecore, Adobe Experience Manager, CivicPlus, Granicus/govAccess and Revize.

**Limits:** Record "not detected", never "no CMS". A headless or heavily customized site can hide its platform. Require at least two independent signals for High confidence.

## Readiness checks (scored)

| ID | Tier | Check | Source | What to check |
|---|---|---|---|---|
| PR3 | + | Agent reachability | [Roadmap] | What do `robots.txt` and its AI-crawler rules say? Do sampled pages respond normally to a declared automated client, or are they blocked? Record the status code for both a declared research client and a browser-like client. Also count refusals agents actually met: `tools/access_report.py` collects every host that refused a trial agent or a reference builder (`results/access/`). |
| PR4 | + | Rendering | [Roadmap] | Is the main content in the initial HTML, or does it only appear after JavaScript runs? |
| PR7 | + | Lifecycle signals | [Roadmap] | What the site visibly exposes: last-modified or last-reviewed dates, `Last-Modified` headers, sitemap `lastmod`, an archive. External evidence only; it does not prove governance. Whether stale content reaches answers is CA6. |
| PR8 | + | Machine-readable structure | [Proposed] | Is there a current sitemap? Is there structured data, such as schema.org `GovernmentService` or `FAQPage`? |
| PR9 | + | Accessibility | [Roadmap] | Automated accessibility check (axe or equivalent) on the reference source pages: count of serious and critical violations. The roadmap expects the platform, not each author, to enforce accessibility. *Manual or separate tool in the pilot.* |
| PR6 | ++ | Search | [Roadmap] | Is there site search? Is it **AI (semantic) search, keyword search, or a chatbot**? The roadmap separates these: residents need ranked, current results, not a chat window. Test with resident wording that differs from official terms, such as "barber shop" for small-business licensing. Can a program call the search by URL? |
| PR5 | ++ | Markdown available | [Roadmap] | Can a page be retrieved as Markdown: by a `.md` URL, a `?_format=markdown` parameter, or `Accept: text/markdown`? Record the HTML and Markdown token counts for the same page. |
| PR10 | +++ | Markdown discoverable | [Roadmap] | Does the site **tell** agents the Markdown exists: a `<link rel="alternate" type="text/markdown">` tag, a `Link` header, or content negotiation? If it negotiates, does it send `Vary: Accept`? Without `Vary`, caches can serve Markdown to browsers. |

## Recorded without scoring

| Item | Tier | Why |
|---|---|---|
| `llms.txt` present | +++ | The roadmap notes that major AI tools rarely read these files. They cost little but are not a priority, so presence earns no credit. Record the file and its contents to track adoption. |
| MCP server or agent skill offered | +++ | Record if a jurisdiction publishes one. Note whether it **reads the official source when called** (consistent with the roadmap) or **serves its own copy of site content** (the roadmap's "don't": two sources of truth that drift apart). |
| AI chatbot on the site | — | Record it, and whether it is offered in place of site search. |
