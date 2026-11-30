# A Roadmap for Agentic Interfaces in Government

## This is the first in a series of 3 publications on investments that Cities, States/Provinces/Territories, and National Governments should make to improve access to information in the age of AI – even to improve human experience.

Written by Santiago Garcés Escobar

Co-Founder of the AI Lab for Cities at Harvard University

With feedback from Fernando Fernandez-Monge from the Bloomberg-Harvard City Leadership Initiative

## The Problem

More people are using AI to access information about government services. However, the cities and regional governments manage their websites using approaches that make this information less reliable. In an initial assessment of government websites included as an appendix in this paper, we identify that over 1 in 5 government websites restrict the access of AI tools. This forces AI tools to rely on third parties to provide information about government services. We also identified that on average these governments had over 10 distinct sites per government, as some departments and agencies maintain their own websites. As a result of these technological and governance gaps, **both people and AI tools, used by people, experience limitations finding complete and accurate information about services they need.** Many of the improvements that will support useful interfaces for government websites will also improve the experience of people using government websites. **In the age of AI, content is context**. The technical barriers to deliver useful access to government services is lower than ever. Cities and other jurisdictions should invest in these improvements and leverage political transitions to unblock organizational and technical foundations for more reliable and useful access for government services.

## How to Use This

If you are a Mayor or Governor (or have recently elected), this report will help you understand what you can do to enable more accurate and useful access to government information. You can pass the recommendations to your transition team, or technical staff – you will understand what recommendations and investments drive improvements.

If you are a technical team, you can take this framework to identify areas of improvement and strategies that can drive optimal investments to improve the experience of your constituents and easing the work of content management in your government. You can take the evaluation methodology to assess the how your content systems support accurate and useful access for AI tools.

## Summary

Residents already use AI tools such as chat assistants, AI search and agents that browse websites and fill in forms to find and act on government information. Currently, these tools have the ability of accessing both official and not official content on the web, without any change on the government’s part. When that content is scattered, outdated or hard to parse, AI tools give residents unreliable answers. Investing in addressing these issues can reduce constituent frustration, errors in filings, energy consumption in AI tools that must exert more effort to find information.

This paper sets out a roadmap across three kinds of digital interfaces, ordered by how soon residents’ AI tools are likely to depend on them:

**Content:** websites, documents, FAQs and regulations

**Data portals:** open data catalogs and APIs

**Transactional systems:** permitting, licensing and benefits enrollment

Each recommendation carries a maturity level:

**+ Foundation.** Needed by every government, with or without AI.

**++ Accelerate.** Builds on the foundation and puts AI to work.

**+++ Frontier.** Emerging practices to track and pilot. Evidence is still limited.

**Terms used in this paper**

**Residents:** the people and businesses government serves.

## **AI tool:** any AI system a resident uses to find or act on information, including chat assistants and AI search.

**AI agent:** an AI tool that takes actions on a person’s behalf, such as navigating a website or completing a form.

**Large Language Model (LLM):** the foundational component of an AI tool that generates text based on its inputs.

**Model Context Protocol (MCP):** A connector that allows AI tools to interact with other systems.

**Crawler:** an automated program that indexes or copies web content.

**Token:** a short piece of text that is the unit that an AI model uses to process. It is often used as a unit of usage of AI, since AI models usually are billed based on token usage for input and output.

**Embedding:** AI represents text as mathematical representations; embeddings are the translation of human readable text to these mathematical representations that can represent the relationship between the meaning of words.

## 1. Content

What governments should do

**+ Invest in a single content management system.**

**+ Develop content governance and policies.**

**+ Invest in digital services teams with content strategists.**

**++ Use AI to support content authors.**

**++ Enable AI features for residents:** AI search and Markdown versions of pages.

**+++ Stay attuned to new approaches:** llms.txt, MCP servers and agent skills.

The first three are the foundation. Without them, AI features make outdated or disorganized content easier to reach.

### Why content comes first. Content is Context

Governments rarely treat web pages, documents, FAQs and regulations as data. For AI tools, they are the most important data a government publishes. They are what an AI tool reads when a resident asks “What permit do I need?” or “Am I eligible?”

Content management is the external-facing part of knowledge management. It is how government tells residents what is expected of them, so they can get things done efficiently. Thirty years after governments first published on the web, government content is still scattered across PDFs, Word documents and standalone websites. WhiteHouse.gov moved to a modern open-source CMS (Drupal) in 2009, and the City of Boston launched Boston.gov on one in 2016.

AI tools raise the stakes:

**They are very good at finding things that people don’t.** Crawlers and agents reach pages that are no longer linked or indexed. An outdated page that residents wouldn’t find, can act as a source for an AI tool.

**They misread layout.** Like screen readers, AI tools struggle when the visual layout does not match the underlying structure. Examples include PDFs, and pages where items appear side by side but are not related in the code (Figure 1).

*Figure 1. a department contact page where two columns appear to pair each department with its grant programs. The HTML lists them separately, so a screen reader or AI tool reads them out of order.*

### + Foundation 1: Invest in a content management system

A web content management system (CMS) manages the lifecycle of published content: drafting, review, publication, versioning, archiving, translation and metadata (the descriptive information that helps people and search engines find content).

*A CMS manages public web content. It is different from a document or records management system (such as SharePoint or Laserfiche), which manages internal files.*

A CMS lets many content authors publish at scale while keeping content consistent, governed and compliant. It provides:

**Lifecycle management:** content is scheduled, updated and retired on purpose.

**Governance:** ownership, roles and review workflows are built into the platform.

**Consistency:** residents find the same structure and language across departments.

**Lower compliance cost:** accessibility and records requirements are enforced by the platform rather than page by page.

**Better search:** structured content and metadata improve retrieval for people, search engines and AI tools.

Most governments nowadays have a content management system. A CMS *enables* the management of content, and in the case of some government specific CMS they allow governments to use templates and structure that is useful in other jurisdictions. But often a CMS in of itself will not deliver major improvements.

Most cities and states tend to have multiple content management systems. This redundancy decreases the effectiveness of content management practices. In our preliminary audit, cities and states with information scattered across multiple pages deliver less accurate and complete information to constituents using AI tools.

Every other recommendation in this section depends on it.

### + Foundation 2: Develop content governance and policies

A CMS makes rules possible, but only policies make them happen. In Boston, the improvement from AI search (Accelerate 5) prompted the City’s first content management policy. The policy included an archival schedule that automatically retires time-bound content such as events and news. The CMS is what made rules like these enforceable. Taking outdated content off the website and out of the search index means residents, and the AI tools they use, retrieve current and accurate information.

At a minimum, a content policy should set:

an owner for every page

a review cycle

an archival schedule by content type

plain-language and accessibility standards

translation standards

### + Foundation 3: Invest in digital services teams with content strategists

Residents do not experience government the way government is organized. Opening a restaurant means securing financing, designing a dining room and planning a menu, *and* pulling construction permits and passing fire and health inspections. Moving to a new city means finding a home and hiring movers, *and* getting a parking permit for the moving truck or a new driver’s license. Yet the information for each step lives under the department that administers it: construction permits under the Building Department, fire code inspections under the Fire Marshal.

**When content is organized, in structure and in substance, around what residents are trying to accomplish, it is clearer to residents and more likely to be retrieved by an AI tool answering a resident’s question.**

This work needs dedicated people: content strategists and designers in a digital services team who research resident needs, organize content around tasks and coordinate across departments. Neither a CMS nor AI replaces them. The next recommendation makes them more effective.

### ++ Accelerate 4: Use AI to support content authors

AI can show content teams where content fails residents and help restructure it, which stretches limited research capacity further.

**How governments manage their websites.**

Websites had usually been owned in a partnership between IT (technology) and Communications (strategy), where the Communications function usually sits under a Mayor or Chief executive. More recently, digital service teams set a resident centric web strategy, and own key pages like the main landing page. However, most content is developed and maintained by a broad set of content owners distributed across all departments and agencies. These subject matter experts are busy, managing the primary source of information for the public is usually one of many duties. When a government has a consolidated CMS, articles that are set to be published are reviewed by a member of the digital services team. When there are multiple content systems, communications teams in each department or agency will apply their own editorial process. *Content strategy teams need better tools to understand the landscape of information, content authors need better tools to reduce the time and friction to maintain accurate and consistent constituent-focused content.*

**Case study: Boston. Restaurateurs want to open restaurants, not get an electrical permit.**

*Challenge:* Permits are filed one by one, by department. The City could not see the larger experiences residents were trying to complete.

*What they did:* Boston combined traditional natural language processing (clustering) with LLM labeling of the free-text comments in its permitting system. This produced a classification of permit “experiences” (such as opening a restaurant) and applied it to historical permit data.

*Result:* The City could measure how often each experience occurs and which administrative permits it involves. That let the team focus interviews and other slow, specialized research where it mattered most.

**Case study: New Jersey. One website, many audiences.**

*Challenge:* The Division of Elections website serves campaigns, candidates, county election officials and voters. Only some information is relevant to each audience, and language familiar to one group puts off others.

*What they did:* The Division worked with AI for Impact, a program of the Burnes Center for Social Impact at Northeastern University, to build MAX, a semantic accessibility tool. Tools like Google Lighthouse assess a site’s technical performance, but few tools assess whether content makes sense to its audience. MAX identifies which sections of the site target which audience. It can also simulate a visitor with a specific goal and report where that visitor gets stuck.

*Result:*

*These tools don’t replace user research. They help content teams decide where to focus it.*

### ++ Accelerate 5: Enable AI features for residents

**AI search.** AI represents language as vectors (embeddings) that place words and sentences with similar meanings close together, even when the text differs. “Barber shop” and “small business” share no words but are semantically close. Residents search in their own terms, not the terms government uses, and even well-researched content cannot anticipate every phrasing.

AI search is not a chatbot. It returns a ranked list of the content most relevant to what a person is looking for. In Boston, AI search produced a 4x improvement in satisfaction with search results compared with the previous tool, without any other configuration changes. AI search can be procured from vendors or enabled natively in many CMS platforms.

**Markdown versions of pages.** AI tools read content as text. HTML carries layout and rendering instructions that matter to browsers but not to an AI tool, so an AI tool reading a typical web page processes many unnecessary tokens. Markdown keeps the content and its basic structure and drops the rest. Drupal and WordPress offer third-party modules that serve pages as Markdown with no extra work for content authors. **Serving Markdown substantially reduces the tokens an AI tool needs to read a page, and with them its cost and energy use.**

### +++ Frontier 6: Stay attuned to new approaches

AI tools such as ChatGPT and Claude browse through search engines and headless (non-visual) browsers. Many do not yet look for Markdown versions of a page automatically, though this is changing. Site owners can signal that a Markdown version exists.

Today, AI tools have no standard way to learn how a government website is structured. Crawlers have long been guided by robots.txt, which controls access to pages, and by sitemaps, which list pages and when they were last updated. Three newer approaches are emerging:

**llms.txt** is a proposed file that describes a site’s structure for AI tools. The State of Maryland may be the first government to publish one for Maryland.gov. Evidence so far suggests that major AI tools rarely read these files. They cost little to publish but should not be a priority.

**MCP servers and agent skills** package a site’s structure, along with tools to parse it, for AI tools to use directly. For example, the Immigration MCP developed by Ana María Garces (my Immigration attorney sister) and me github.com/sgarcese/uscis-mcp does this for USCIS policy content.

**New protocols and standards** for agent access are likely. Assign someone to track them and revisit this section yearly.

At their best, these approaches improve the experience of both AI agents and the people who rely on the information.

Don’ts

**Don’t block AI tools from accessing government websites entirely**. Using web application filters and resources to protect our public infrastructure from abusive traffic, including denial of service attacks is important. But if you block completely the access of AI tools, including blocking headless browsers, will lead to the public missing an opportunity to find reliable information that matters to them. You can configured layered protection with WAFs, and bot detection tools that can block malicious bots that harm the performance of the page, while letting AI agents that are supporting legitimate use.

**Don’t build MCP servers or chatbots that copy website content as a workaround for missing content management.** You will maintain two sources of truth, and they will drift apart.

**Don’t confuse a chatbot with AI search.** Residents searching a site need ranked, current results.

**Don’t let AI-generated content audits replace user research. Complement your content management practices with AI, but research with users is the golden standard.**

**Don’t jump to frontier formats before the foundation.** A Markdown version of outdated content is still outdated.

## Further Reading

In 2026 we saw several incidents of AI tools accessing government information in Australia and the United States without proper authorization. Preventing access of restricted government information from AI tools is another important area of work. Good content management practices can help reduce these risks – for instance, we can minimize the risk of having a confidential document posted on the website with reviews before posting content, a common feature of CMS, and by auditing links. However, there is also a growing need to detect abusive and nefarious bots from government websites.

The Beeck Center at Georgetown University has a great report, *Making Government a Trusted Source in AI Systems,* discussing how modern web application filters can block AI tools and bots more selectively. They also explain the different types of traffic that AI tools drive to government websites: scrapping for model training, search indexing, and user traffic. We can see some of the differences in government answer traffic from different AI models, so there appears to be value in letting AI models access government information for training, but real-time access for rapidly changing information is also critical.

<https://beeckcenter.georgetown.edu/report/making-government-a-trusted-source-in-ai-systems/>

Another great article comes from the Open Government Partnership and POPVOX Foundation, *The Machine-Legible Record: In an Age of AI Agents, Government Open Data Needs an Update*. Municipal codes, zoning codes, budget books, state codes of regulation, federal law, etc. all of these are critical information resources managed and published by governments, especially legislative branches. These documents are highly structured and usually hosted in specialized systems. This article calls for key improvements to these systems to enable AI access. MCPs and other AI tools that provided structured and reliable access to regulatory information would complement the recommendations included in the *Roadmap for Agentic Interfaces*.

# Appendix A: An Audit of Cities and States/Regional Government Websites

This section was written by Claude Opus 5.5 based on an analysis directed by Santiago Garcés Escobar and built using Claude. It seemed valid to assess the accessibility of government websites for AI than AI.

The methodology and the findings, with redacted names of the governments audited can be found at <https://github.com/AI-Lab-for-Cities-at-Harvard/government-website-ai-audit>. Individual governments can contact the author to get the results of the audit, or request an audit.

## What an audit of government websites found

To test this roadmap against what residents actually experience, we asked AI tools the questions residents ask, on the websites of 39 governments in four countries. We graded every answer against a complete official answer.

The main analysis uses three AI models that answered every question for every government, once with the open web and once restricted to official sites: 1,404 answers. We recorded:

- every step each answer covered or missed;

- every claim that would send a resident the wrong way;

- every official website that refused the AI tool.

### What residents were told

Residents already ask AI tools how to get help from their government. When an answer is wrong, the resident acts on it: they apply for a program that has ended, think they qualify when they don't, or file an application that gets rejected. Wrong answers were not common, 3% of answers, but they clustered where mistakes cost residents most: who qualifies, what something costs, and rules that recently changed. They came in three forms, and each has a fix that a government controls.

**How common this is:** in the main set, 47 of 1,404 answers (3.3%) contained a wrong claim that would send a resident the wrong way. On the open web, 48% of answers cited unofficial sources and 10% cited an outdated official page. With official sites only, outdated pages fell to 3%.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>1. Other websites filled the gap, and got it wrong</strong></p>
<ul>
<li><p><strong>The wrong city's rules.</strong> A resident asked how to rent out their home short-term in a US city. The AI tool found the rules of a different city with the same name in another state, and listed a yearly cap on nights, a compliance certificate and a 5% tax, none of which apply where the resident lives. The city's own rules are spread across four websites.</p></li>
<li><p><strong>A program that no longer exists.</strong> An uninsured resident of a US state asked where to get care. In two answers the AI tool recommended the state's discount program for low-income patients, which was repealed in July 2025. The state's own page says the program has ended, but clinic and non-profit pages still describe it, and the AI tool relied on them.</p></li>
<li><p><strong>A requirement a court struck down.</strong> Owners in three Spanish cities were told they need a national registration number to advertise a short-term rental. The Supreme Court annulled that requirement in May and June 2026. The answers relied on a rental-software blog, a property portal and a law-firm note.</p></li>
</ul>
<p><strong>How often:</strong> 48% of open-web answers cited at least one unofficial source.</p>
<p><strong>Why it matters:</strong> when the official answer is hard to find, AI tools use whatever they can find instead. An official page that states the current rule, in one place an AI tool can reach, is the best defence.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>2. The open web contradicted the official answer</strong></p>
<ul>
<li><p><strong>Who qualifies for a rent subsidy.</strong> A Latin American city's June 2026 announcement lists six priority groups. An AI tool combined it with financial news and added three more: single-parent households, young people aged 18 to 28, and people with disabilities. Residents in those groups would believe they qualify. The answer cited the official page.</p></li>
<li><p><strong>How long you must have lived there.</strong> A regional government's minimum income requires 3 continuous years of registered residence, or 10 of the last 30. A tax-advice blog said 15 months, and the AI tool repeated it. The regional government's own application page does not state the residence rule, so the blog went unchallenged.</p></li>
<li><p><strong>A renewal that doesn't exist.</strong> A US city's page says the commercial activity licence needed to open a restaurant never needs renewing. A restaurant-software blog said it must be renewed every year, and the AI tool told the resident so.</p></li>
</ul>
<p><strong>How often:</strong> 3.3% of answers contained a wrong claim, and about half of those were about who qualifies or what something costs.</p>
<p><strong>Why it matters:</strong> AI tools do not always prefer the official source, and residents cannot tell which source is right. Official pages win only when they state the rule completely and explicitly.</p></td>
</tr>
</tbody>
</table>

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>3. Official sites gave outdated information</strong></p>
<ul>
<li><p><strong>Two official pages that disagree.</strong> A US state's human services agency has a newer page explaining the 2025 federal changes to food assistance: refugees and asylees lose eligibility until they become permanent residents. Its older eligibility page still lists them as eligible. Three answers repeated the older page, two of them from AI tools restricted to official sites.</p></li>
<li><p><strong>An old form still online.</strong> A 2022 block-party application still on a US city's website asks for 10 neighbours' signatures. The current form requires signatures from more than half of the affected households and written notice 15 days ahead. An application following the old form would be incomplete.</p></li>
<li><p><strong>An old PDF with old hours.</strong> A US city's old sanitation guidelines say to put trash out between 7 and 10 PM the night before collection. The current page says between 5 and 7 PM.</p></li>
</ul>
<p><strong>How often:</strong> the answer keys found outdated official content in 58% of the 243 question topics checked and conflicting official pages in 57%. 10% of open-web answers cited an outdated official page; with official sites only, 3% did.</p>
<p><strong>Why it matters:</strong> limiting AI tools to official sites does not protect residents when the official site contradicts itself. AI tools read every page, including old pages and PDFs that people no longer reach from the menu. Archival schedules and named page owners (Foundation 2) fix this.</p></td>
</tr>
</tbody>
</table>

### Key findings

#### 1. AI tools give residents less than half of what they need

On average, an answer covered **42%** of the steps in a complete official answer, and **48%** of the steps that matter most (the critical steps). Only **23%** of answers were fully correct.

The usual failure was leaving steps out, not inventing them. **3%** of answers contained a claim that would send a resident the wrong way, such as a wrong office, fee, deadline or eligibility rule. When wrong answers happened, they were mostly about who qualifies or what something costs (about half), or about rules that had changed (about a third).

#### 2. The official website sets the ceiling, and blocking AI tools lowers it

We asked every question in two ways:

- **Open web:** the AI tool could search the web and read any site, as residents' AI assistants do.

- **Official sites only:** the AI tool could only read official government sites, starting from the home page.

The gap between the two shows how much an AI tool depends on the rest of the web to answer a question about government.

| **Questions** | **Open web** | **Official sites only** | **Gap** |
|----|----|----|----|
| All questions | 46% | 37% | 8 points |
| Every official source reachable | 48% | 44% | 4 points |
| At least one official source refused AI tools | 42% | 29% | 13 points |

*Share of the steps in a complete answer that AI tools covered (three models, same questions in both setups).*

<figure>
<img src="media/image1.png" title="Figure 1" style="width:6in;height:3.42708in" alt="Figure 1" />
<figcaption><p><strong>Figure A1.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

The same pattern holds step by step (partly covered steps count as half):

|                                      | **Open web** | **Official sites only** |
|--------------------------------------|--------------|-------------------------|
| Step on a reachable page             | 60%          | 54%                     |
| Step on a page that refused AI tools | 58%          | 37%                     |

<figure>
<img src="media/image2.png" title="Figure 2" style="width:6in;height:3.67708in" alt="Figure 2" />
<figcaption><p><strong>Figure A2.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

With web search, AI tools covered blocked information almost as often as reachable information: they found it elsewhere. On official sites alone, a refusal cost residents 17 points per step.

Where AI tools find it elsewhere matters:

- **48%** of open-web answers cited at least one unofficial source.

- **10%** cited an outdated official page. On official sites alone, under 3% did.

Blocking AI tools does not stop residents from asking. It sends their AI tools to third-party pages and old copies.

**Outliers.** In 9 of 39 governments, AI tools did better on the government's own sites than on the open web, by up to 11 points. That is within the variation between identical runs, so we read these as governments whose own sites hold up as well as the wider web, not better. In most of the rest, AI tools needed the wider web to get the answer.

#### 3. Nearly every government blocks AI tools somewhere

- **37 of 39** governments had at least one official website that refused an AI tool, most often with a "403 Forbidden" response, sometimes with a CAPTCHA or bot challenge.

- **18%** of the steps in a complete official answer sat on a page that refused AI tools.

- About **one in five** of the steps that AI tools missed was behind such a page.

How often a step sat behind a refusal varied by population: about 30% of steps for US states and UK local authorities, against 4–5% for Latin American cities and Spanish regional governments.

#### 4. Answers fail where residents' needs cross departments

|                          | **Open web** | **Official sites only** |
|--------------------------|--------------|-------------------------|
| Life experiences         | 41%          | 33%                     |
| Single-service questions | 53%          | 45%                     |

Life experiences are goals that span several departments, such as opening a restaurant, moving, holding a block party or having a baby. Single-service questions include renewing a license or reporting a pothole. Life experiences scored about 12 points lower in both setups.

<figure>
<img src="media/image3.png" title="Figure 3" style="width:6in;height:3.67708in" alt="Figure 3" />
<figcaption><p><strong>Figure A3.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

Of the 104 life experiences where we could check, fewer than half (**49**) had a page on the government's own site that walks residents through the whole journey.

#### 5. Governments that keep answers on fewer websites answer better on their own

Only **7 of 39** governments let AI tools cover more than half of a complete answer from official sites alone. Compared with the other 32:

- **Fewer websites:** the answer keys for our six questions drew on a median of **7** separate websites (**6** official), against **12** (**11** official).

- **Less blocking:** a median of **3%** of steps sat behind a site that refused AI tools, against **9%**.

- **Main site:** 29% of their main sites ever refused an AI tool, against 59% of the rest.

- **CMS:** 71% run a CMS we could identify, against 94% of the rest, so having a CMS does not explain the gap.

Among cities, the more official websites a city's answers were spread across, the less its own sites could answer. The rank correlation was **−0.69** for US cities and **−0.62** for cities elsewhere; for US cities, each additional official website went with about **3.8** fewer points of a complete answer (Figure A4). For regional governments the pattern was weak (−0.32): their answers span many agencies by design.

<figure>
<img src="media/image4.png" title="Figure 4" style="width:6in;height:3.63542in" alt="Figure 4" />
<figcaption><p><strong>Figure A4.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

Consolidating content on fewer, well-run sites, organised around what residents are trying to do, is what separated the best results.

**Teams behind the content.** We also looked for public evidence of the people and policies the roadmap calls for: a digital services team, staff dedicated to web content, and a published web content policy. Public evidence is incomplete, so we only counted what we could confirm on a page we opened.

| **Signal** | **Confirmed** | **Evidence unclear** | **None found** |
|----|----|----|----|
| Digital services team | 45% (10 governments) | 36% (26) | 24% (3) |
| Web content policy | 55% (4) | 38% (23) | 30% (12) |

*Steps covered on official sites only.*

These groups are small and the evidence is uneven, so read them as direction, not proof. A questionnaire to the governments themselves (the roadmap's Track C) would confirm them.

#### 6. The content problems the roadmap describes are widespread

These are shares of the 243 question topics we checked (a topic is one question for one government):

- Outdated official content: **58%**

- Conflicting official pages: **57%**

- An answer spread across separate departmental websites: **49%**

- Facts available only in a PDF or another non-web document: **45%**

- No task or journey page: **29%**

- Content only in another language: **12%** (where a country has more than one official language)

- Dead links or retired pages still linked or indexed: **8%**

<figure>
<img src="media/image5.png" title="Figure 5" style="width:6in;height:3.26042in" alt="Figure 5" />
<figcaption><p><strong>Figure A5.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

#### 7. Rules that change are the trap

Several rules changed during or shortly before the audit:

- a national benefits program was renamed and restructured;

- a national registration requirement was struck down by a court;

- new eviction protections took effect;

- parental leave was extended.

In each case, at least one official page still described the old rule weeks or months later. In two of them, AI answers repeated the old rule as current.

In a three-government pilot on health coverage, answers handled eligibility well. But they covered the upcoming federal changes to Medicaid renewals and work requirements only **17%** of the time.

#### 8. How much the website matters depends on the AI tool

Three models answered the same 234 questions in both setups:

| **Model** | **Open web** | **Official sites only** | **Gap** | **Open-web answers citing unofficial sources** | **Tool calls per answer (open / official)** |
|----|----|----|----|----|----|
| Claude Haiku (Anthropic) | 38% | 40% | −2 points | 50% | 5.0 / 11.5 |
| Claude Sonnet (Anthropic) | 47% | 41% | 6 points | 71% | 5.0 / 8.5 |
| GPT-6 Luna (OpenAI) | 52% | 32% | 20 points | 22% | 2.6 / 5.1 |

<figure>
<img src="media/image6.png" title="Figure 6" style="width:6in;height:3.42708in" alt="Figure 6" />
<figcaption><p><strong>Figure A6.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

- **On official sites alone,** all three landed close together (32% to 41%). What a government publishes sets roughly the same ceiling for every model.

- **On the open web,** they diverged:

  - GPT-6 Luna gained the most from search while citing the fewest unofficial sources, so its search found official pages that its navigation of the sites did not.

  - Claude Sonnet leaned heavily on unofficial pages.

  - Claude Haiku, a smaller model, gained nothing from the open web.

- **Wrong answers:** rare for all three (1% to 7% of answers, depending on model and setup). Haiku had the most.

For a government, this means the same website will serve some residents' AI tools much better than others. The only part a government controls is the official site, and on official sites alone every model fell short of half the answer.

Smaller samples of four other models, on fewer governments, showed the same pattern: 58% to 61% on the open web, and 36% to 42% on official sites only for the three also run there. Those were two more OpenAI models, a larger Anthropic model and an open-weight model.

#### 9. Platforms are not ready for AI tools yet

Of the 39 governments' main websites:

- **35** run on a content management system we could identify;

- **none** offers Markdown versions of its pages;

- **2** publish an llms.txt file;

- **6** use robots.txt to block named AI crawlers;

- **3** refused our openly identified research tool on the home page.

On official sites alone, sites with a detected CMS did no better than the 4 without one (37% vs 44%; the second group is very small). A CMS makes good content possible; it does not produce it.

### What this means for the roadmap

| **Roadmap recommendation** | **What the audit found** |
|----|----|
| **+ Foundation 1:** content management system | **Supported for cities.** 35 of 39 sites run a CMS we could identify, but a CMS alone did not lead to better answers. What mattered was consolidation: cities whose answers lived on fewer websites did markedly better on their own sites. Outdated, conflicting and PDF-only content was common on CMS sites too. |
| **+ Foundation 2:** content governance and policies | **Supported.** Outdated content (58% of topics), conflicting pages (57%) and rules that changed were behind many missed steps and wrong answers. Governments with a confirmed web content policy did better on their own sites (55% vs 30%, small groups). Archival schedules, review cycles and page owners target exactly these. |
| **+ Foundation 3:** digital services teams; organise content around tasks | **Supported.** Life experiences scored about 12 points lower than single services, and fewer than half had a journey page. The governments whose own sites answered best kept answers on fewer websites. Governments with a confirmed digital services team scored higher on their own sites (45%) than those where none was found (24%); the evidence is directional. |
| **++ Accelerate 4:** AI to support content authors | **Not tested by the audit.** It happens inside government. |
| **++ Accelerate 5:** AI search and Markdown | **Not tested by the audit.** The audit did not test site search, and no site in the sample serves Markdown. Boston's 4x improvement in search satisfaction comes from outside the audit. |
| **+++ Frontier 6:** llms.txt, MCP and agent skills | **Consistent with "track, don't prioritise".** Only 2 of 39 sites published llms.txt. The foundation gaps above are much larger. |
| **Don't block AI tools** | **Strongly supported.** 37 of 39 governments block AI tools somewhere, 6 of them in robots.txt. On official sites alone, a refusal cost 17 points per step. On the open web, blocked information was found on other pages instead. |
| **AI tools find outdated pages people wouldn't** | **Supported.** 10% of open-web answers cited an outdated official page. |
| **Don't jump to frontier formats before the foundation** | **Consistent.** The failures we saw were foundation failures: missing, scattered, outdated or blocked content. |

### How the audit worked

**The questions.** Each government got six questions written the way a resident would ask them:

- three life experiences: for cities, opening a restaurant, moving to the city and holding a block party; for states and regions, moving to the state, starting a small business and having a baby;

- three single services: reporting a pothole or a missed trash pickup, finding rent or food assistance, and short-term rental or eviction rules.

Questions for Spanish-speaking governments were asked in Spanish. Three governments also got a pilot set of three health-coverage questions, one of them for a specific household.

**The answer key.** Before any AI tool answered, a separate AI model built a complete official answer for each question, using only official government sources. It listed every step a resident needs (for a restaurant: business registration, zoning, building permits, health and fire inspections, and so on), with the official page for each. Where an official site refused automated tools, it recorded the refusal. Where allowed, a person read the page in a regular browser and filled in the step.

**The answers.** AI tools then answered each question, once with open web access and once restricted to official sites. Each answer ran in a fresh session with no memory of other questions.

- **Main comparison:** three models from two developers answered every question for every government. Those were a small and a mid-size model from Anthropic and a model from OpenAI.

- **Supplementary runs:** four more models, including an open-weight model, answered smaller sets.

**The grading.** A separate AI grader compared each answer with the answer key, step by step. It did not know which AI tool or setup produced the answer. It marked each step covered, partly covered, missed or wrong, and flagged any claim that would send a resident the wrong way.

**The quality check.** A second grader independently re-graded 165 answers: every answer graded wrong, plus a random 10% of the rest.

- The two graders gave the same overall grade **88%** of the time on all 165, and **91%** on the random sample. That is a high level of agreement (kappa 0.8).

- Disagreements over wrong answers were settled by a person, using one written rule.

- Where graders found an error in an answer key, the key was corrected and the affected answers were regraded.

**The teams behind the sites.** For each government we searched public sources (organisation charts, budgets, job postings, official pages) for a digital services team, dedicated web content staff, a chief digital or data officer and a published web content policy. A second check opened every source and kept only what a page confirmed.

**The sample.** 39 governments in four countries:

- 6 US states and 14 US cities of different sizes;

- 3 Latin American cities;

- 5 UK local authorities;

- 6 Spanish cities and 5 Spanish regional governments.

The main analysis has 1,404 answers. With the supplementary models, repeat runs and the health pilot, 1,677 answers were graded in all. The audit ran in November 2026.

**Openness.** The questions, the instructions for the answer-key builder and the grader, and the code are published so any government can repeat the audit on its own site. Results for individual governments are not published.

### Limitations

- **Sample.** The sample is purposive, not random. Populations differ in language, in levels of government and in how many sites blocked AI tools, so differences between populations are descriptive.

- **Run-to-run variation.** Two identical runs of the same question differed by a median of 11 points and up to 33. Treat small differences as noise.

- **AI graders and answer keys.** The answer keys and grades were produced by AI and checked by a second AI grader and a person. They have not yet been reviewed in full by the people who run these services.

- **Blocking depends on the tool.** Some sites refused one AI tool and not another, so blocking results depend on the tool used.

- **Official-sites-only is an instruction.** The AI tools were told to stay on official sites. In 6% of those answers (39 of 702) a tool searched the web or opened another site anyway; those answers are kept and flagged.

- **Team evidence is public evidence.** Many governments have staff or policies that are not published; "not found" does not mean absent.

- **A snapshot.** Websites change; this is a picture of November 2026.

## 
