# A Roadmap for Agentic Interfaces in Government

## This is the first in a series of three publications on the investments that cities, states, provinces, territories and national governments should make to improve access to government information in the age of AI. The same investments improve the experience of people who use government websites directly.

Written by Santiago Garcés Escobar

Co-Founder of the AI Lab for Cities at Harvard University

With feedback from Fernando Fernandez-Monge from the Bloomberg-Harvard City Leadership Initiative, and Beth Noveck, Director of the Burnes Center for Social Change at Northeastern University

## The Problem

More people are using AI to access information about government services. However, many cities and regional governments manage their websites in ways that make this information less reliable. In an initial assessment of government websites (Appendix A), we found that 37 of 39 governments block AI tools on at least one of their official websites, and that about 1 in 5 of the steps residents need sits on a page that refuses AI tools. This forces AI tools to rely on third parties to provide information about government services. We also found that usually a complete answer to a resident’s question was spread across multiple separate websites in a typical government, because some departments and agencies maintain their own websites. On average US cities maintain over 8 sites. As a result of these technological and governance gaps, **both people and the AI tools they use struggle to find complete and accurate information about the services they need.** Many of the improvements that make government websites useful to AI tools will also improve the experience of people using government websites. **In the age of AI, content is context**. The technical barriers to delivering useful access to government services are lower than ever. Cities and other jurisdictions should invest in these improvements and use political transitions to put in place the organizational and technical foundations for more reliable and useful access to government services.

## How to Use This

If you are a Mayor or Governor (or were recently elected), Part 1 of this report will help you understand what you can do to enable more accurate and useful access to government information. You can pass the recommendations to your transition team or technical staff, and you will understand which recommendations and investments drive improvements.

If you are on a technical team, Part 2 and Appendix A are for you. You can use this framework to find areas for improvement and the investments that will most improve the experience of your constituents and ease the work of content management in your government. You can use the evaluation methodology in Appendix A to assess how well your content systems support accurate and useful access for AI tools.

Some terms in this report may be new to you. The Summary ends with a glossary for all readers, and Part 2 opens with a glossary of technical terms.

## Summary

Residents already use AI tools such as chat assistants, AI search and agents that browse websites and fill in forms to find and act on government information. These tools can already read both official and unofficial content on the web, with no change on the government’s part. When that content is scattered, outdated or hard to parse, AI tools give residents unreliable answers. Fixing these problems can reduce constituent frustration and errors in filings.

This series sets out a roadmap across three kinds of digital interfaces, ordered by how soon residents’ AI tools are likely to depend on them:

**Content:** websites, documents, FAQs and regulations

**Data portals:** open data catalogs and APIs

**Transactional systems:** permitting, licensing and benefits enrollment

This first paper covers content. Data portals and transactional systems will follow in the next two papers.

Each recommendation carries a maturity level:

**+ Foundation.** Needed by every government, with or without AI.

**++ Accelerate.** Builds on the foundation and puts AI to work.

**+++ Frontier.** Emerging practices to track and pilot. Evidence is still limited.

**Glossary for all readers**

For Mayors, Governors, transition teams and anyone new to these terms. Technical terms are defined at the start of Part 2.

| **Term** | **Definition** |
|----|----|
| **Residents** | The people and businesses government serves. |
| **AI tool** | Any AI system a resident uses to find or act on information, including chat assistants and AI search. |
| **AI agent** | An AI tool that takes actions on a person’s behalf, such as navigating a website or completing a form. |
| **Chatbot** | An AI tool that answers questions in a conversation, in its own words. |
| **AI search** | Search that finds what a person means even when they use different words from the page. It returns a ranked list of pages. |
| **Content** | The web pages, documents, FAQs and regulations a government publishes for residents. |
| **Content management system (CMS)** | Software that manages published web content through drafting, review, publication, versioning, archiving, translation and metadata. A CMS is different from a document or records management system, such as SharePoint or Laserfiche, which manages files like PDFs, scanned images. |
| **Content policy** | The rules that set who owns each page, how often it is reviewed, when it is archived, and the plain-language, accessibility and translation standards it must meet. |
| **Digital services team** | A team that sets a resident-centered web strategy, researches what residents need and coordinates content across departments. |
| **Content strategist** | A member of a digital services team who organizes content around the tasks residents are trying to complete. |
| **Life experience** | A goal that spans several departments, such as opening a restaurant, moving or having a baby. |
| **Crawler** | An automated program that indexes or copies web content. |
| **Blocking AI tools** | When a website turns an AI tool away, for example with an error page or a CAPTCHA, so the tool cannot read the page. |
| **Open web and official sites only** | The two ways the audit asked each question: with the AI tool free to search and read any site, or limited to official government sites. |

## Part 1. For Mayors and Governors

Part 1 covers the decisions that need a Mayor’s or Governor’s backing. Part 2 covers the work of the technical teams who carry them out.

What Mayors and Governors should do

**+ Invest in a single content management system.**

**+ Identify and empower leaders who will develop content governance and policies.**

**+ Invest in digital services teams with content strategists.**

**Don’t block AI tools from government websites entirely.**

These are the foundation for everything in Part 2. Without them, AI features make outdated or disorganized content easier to reach.

### Content is context: why content comes first

Governments rarely treat web pages, documents, FAQs and regulations as data. For AI tools, they are the most important data a government publishes. They are what an AI tool reads when a resident asks “What permit do I need?” or “Am I eligible?”

Content management is the external-facing part of knowledge management. It is how government tells residents what is expected of them, so they can get things done efficiently. Thirty years after governments first published on the web, government content is still scattered across PDFs, Word documents and standalone websites. WhiteHouse.gov moved to a modern open-source CMS (Drupal) in 2009, and the City of Boston launched Boston.gov on one in 2016.

AI tools raise the stakes:

**They are very good at finding things that people don’t.** Crawlers and agents reach pages that are no longer linked or indexed. An outdated page that residents wouldn’t find can still be a source for an AI tool.

**How governments manage their websites.**

Websites have usually been owned jointly by IT (technology) and Communications (strategy), with Communications usually reporting to the Mayor or chief executive. More recently, digital services teams set a resident-centered web strategy and own key pages such as the home page. However, most content is developed and maintained by a broad set of content owners distributed across all departments and agencies. These subject matter experts are busy, and managing the primary source of information for the public is usually one of many duties. When a government has a consolidated CMS, articles that are set to be published are reviewed by a member of the digital services team. When there are multiple content systems, communications teams in each department or agency apply their own editorial process. *Content strategy teams need better tools to see what information exists and where; content authors need better tools to reduce the time and friction to maintain accurate and consistent constituent-focused content.*

### 

### + Foundation 1: Invest in a single content management system

A web content management system (CMS) manages the lifecycle of published content: drafting, review, publication, versioning, archiving, translation and metadata (the descriptive information that helps people and search engines find content).

*A CMS manages public web content. It is different from a document or records management system (such as SharePoint or Laserfiche), which manages internal files.*

A CMS lets many content authors publish at scale while keeping content consistent, governed and compliant. It provides:

**Lifecycle management:** content is scheduled, updated and retired on purpose.

**Governance:** ownership, roles and review workflows are built into the platform.

**Consistency:** residents find the same structure and language across departments.

**Lower compliance cost:** accessibility and records requirements are enforced by the platform rather than page by page.

**Better search:** structured content and metadata improve retrieval for people, search engines and AI tools.

Most governments now have a content management system. A CMS *enables* the management of content, and some CMS built for government let governments reuse templates and structures that work in other jurisdictions. But a CMS by itself often does not deliver major improvements.

Most cities and states have multiple content management systems. This redundancy makes content management less effective. In our preliminary audit, cities and states with information scattered across multiple websites gave less accurate and complete information to constituents using AI tools.

Every other recommendation in this report depends on consolidating content in a single CMS.

### + Foundation 2: Develop content governance and policies

A CMS makes rules possible, but only policies make them happen. In Boston, the improvement from AI search (Accelerate 5, in Part 2) prompted the City’s first content management policy. The policy included an archival schedule that automatically retires time-bound content such as events and news. The CMS is what made rules like these enforceable. Taking outdated content off the website and out of the search index means residents, and the AI tools they use, retrieve current and accurate information.

At a minimum, a content policy should set:

an owner for every page

a review cycle

an archival schedule by content type

plain-language and accessibility standards

translation standards

### + Foundation 3: Invest in digital services teams with content strategists

Residents do not experience government the way government is organized. Opening a restaurant means securing financing, designing a dining room and planning a menu, *and* pulling construction permits and passing fire and health inspections. Moving to a new city means finding a home and hiring movers and getting a parking permit for the moving truck or a new driver’s license. Yet the information for each step lives under the department that administers it: construction permits under the Building Department, fire code inspections under the Fire Marshal.

**When content is organized, in structure and in substance, around what residents are trying to accomplish, it is clearer to residents and more likely to be retrieved by an AI tool answering a resident’s question.**

This work needs dedicated people: content strategists and designers in a digital services team who research resident needs, organize content around tasks and coordinate across departments. Neither a CMS nor AI replaces them. Accelerate 4, in Part 2, shows how AI can make them more effective.

### Don’t block AI tools from government websites entirely

Protecting public infrastructure from abusive traffic, including denial-of-service attacks, is important. But blocking AI tools completely, including headless browsers, means the public misses an opportunity to find reliable information that matters to them. In our audit, 37 of 39 governments blocked AI tools on at least one official website. Ask your technical team to configure layered protection with web application firewalls (WAFs) and bot detection tools. These can block malicious bots that harm the performance of the site while letting through AI agents that support legitimate use.

### What the audit found

We asked AI tools the questions residents ask, on the websites of 39 governments in four countries, and graded every answer against a complete answer. Appendix A has the full results and method. Six results matter most for leaders.

- **AI tools give residents less than half of what they need.** On average, an answer covered 42% of the steps in a complete official answer, and only 23% of answers were fully correct.

- **Nearly every government blocks AI tools somewhere.** 37 of 39 governments had at least one official website that refused an AI tool.

- **Blocking does not stop residents from asking.** On the open web, AI tools found blocked information on other pages instead, and 48% of open-web answers cited at least one unofficial source.

- **Answers fail when residents’ needs cross departments.** Life experiences, such as opening a restaurant, scored about 12 points lower than single-service questions.

- **Governments that keep answers on fewer websites answer better on their own.** In the 7 governments whose own sites answered best, a complete answer relied on a median of 7 websites, against 12 for the rest.

- **Outdated and conflicting official content is common.** The answer keys found outdated official content in 58% of the question topics checked, and conflicting official pages in 57%.

### Wrong information residents hear from AI

Residents already ask AI tools how to get help from their government. When an answer is wrong, the resident acts on it: they apply for a program that has ended, think they qualify when they don't, or file an application that gets rejected. Wrong answers were not common (3% of answers), but they are more prevalent in areas that have the biggest impact to residents: qualifications for programs, costs and fees, and recently updated rules.

**How common this is:** in our audit, 47 of 1,404 answers (3.3%) contained a wrong claim that would mislead a resident. On the open web, 48% of answers cited unofficial sources and 10% cited an outdated official page. With official sites only, outdated pages fell to 3%.

<table>
<colgroup>
<col style="width: 100%" />
</colgroup>
<tbody>
<tr>
<td><p><strong>1. Other websites filled the gap, and got it wrong</strong></p>
<ul>
<li><p><strong>The wrong city's rules.</strong> A resident asked how to rent out their home short-term in a US city. The AI tool found the rules of a different city with the same name in another state, and listed a yearly cap on nights, a compliance certificate and a 5% tax, none of which apply where the resident lives. The actual city posted its own rules spread across four websites.</p></li>
<li><p><strong>A program that no longer exists.</strong> An uninsured resident of a US state asked where to get care. In two answers the AI tool recommended the state's discount program for low-income patients, which was repealed in July 2025. The state's own page says the program has ended, but clinic and non-profit pages still describe the program, and the AI tool used them to generate its answer.</p></li>
<li><p><strong>A requirement a court struck down.</strong> Owners in three Spanish cities were told they need a national registration number to advertise a short-term rental. The Supreme Court annulled that requirement in May and June 2026. The answers relied on a rental-software blog, a property portal and a law-firm note.</p></li>
</ul>
<p><strong>How often:</strong> 48% of open-web answers cited at least one unofficial source.</p>
<p><strong>Why it matters:</strong> when the official answer is hard to find, AI tools use whatever they can find instead. To minimize the chance that AI uses outdated information from a third-party, have an official page that states the current rule in a single place that is accessible to AI.</p></td>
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
<li><p><strong>A renewal that doesn't exist.</strong> A US city's page says the commercial activity license needed to open a restaurant never needs renewing. A restaurant-software blog said it must be renewed every year, and the AI tool told the resident so.</p></li>
</ul>
<p><strong>How often:</strong> 3.3% of answers contained a wrong claim, and about half of those were about who qualifies or what something costs.</p>
<p><strong>Why it matters:</strong> AI tools do not always prefer the official source, and residents cannot tell which source is right. Official pages are more likely to be used by AI to answer a question when they explicitly state a rule completely.</p></td>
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
<li><p><strong>An old form still online.</strong> A 2022 block-party application still on a US city's website asks for 10 neighbors' signatures. The current form requires signatures from more than half of the affected households and written notice 15 days ahead. An application following the old form would be incomplete.</p></li>
<li><p><strong>An old PDF with old hours.</strong> A US city's old sanitation guidelines say to put trash out between 7 and 10 PM the night before collection. The current page says between 5 and 7 PM.</p></li>
</ul>
<p><strong>How often:</strong> the answer keys found outdated official content in 58% of the 243 question topics checked and conflicting official pages in 57%. 10% of open-web answers cited an outdated official page; with official sites only, 3% did.</p>
<p><strong>Why it matters:</strong> limiting AI tools to official sites does not protect residents when the official site contradicts itself. AI tools read every page, including old pages and PDFs that people no longer reach from the menu. Archival schedules and named page owners (Foundation 2) fix this.</p></td>
</tr>
</tbody>
</table>

## Part 2. For technical teams

Part 2 is for the digital services, IT, communications and content teams who carry out the Part 1 decisions. These recommendations build on the foundations in Part 1. Without them, AI features make outdated or disorganized content easier to reach.

What technical teams should do

**++ Use AI to support content authors.**

**++ Enable AI features for residents:** AI search and Markdown versions of pages.

**+++ Stay attuned to new approaches:** llms.txt, MCP servers and agent skills.

**Glossary for technical teams**

| **Term** | **Definition** |
|----|----|
| **Large Language Model (LLM)** | The foundational component of an AI tool that generates text based on its inputs. |
| **Token** | A short piece of text and the unit an AI model processes. AI models are usually billed by the number of input and output tokens, so tokens are also a common measure of AI usage. |
| **Embedding** | The translation of human-readable text into a mathematical representation (a vector) that captures the relationships between the meanings of words. |
| **HTML** | The code a web page is written in. It carries both the content and instructions for how a browser should display it. |
| **Markdown** | A plain-text format that keeps headings, lists and links and drops the layout code in HTML. |
| **Headless browser** | A web browser run by a program, with no screen. AI tools use them to read and act on pages. |
| **Model Context Protocol (MCP)** | An open standard that lets AI tools connect to and interact with other systems. |
| **MCP server** | A service that uses MCP to give AI tools structured access to a specific system or body of content. |
| **Agent skill** | A packaged set of instructions, sometimes with tools, that an AI agent loads to do a specific task. |
| **robots.txt** | A file at the root of a website that tells crawlers which pages they may access. |
| **Sitemap** | A file that lists a site’s pages and when each was last updated. |
| **llms.txt** | A proposed file that describes a site’s structure for AI tools. |
| **Web application firewall (WAF)** | A filter in front of a website that inspects incoming traffic and blocks abusive requests. |
| **Bot detection and CAPTCHA** | Tools that try to tell people from automated programs. A CAPTCHA is a challenge, such as picking images, that a visitor must solve to continue. |
| **“403 Forbidden”** | The response a web server sends when it refuses a request. |
| **Natural language processing (NLP) and clustering** | Techniques for analyzing text. Clustering groups similar texts together, such as permit comments that describe the same experience. |
| **Open-weight model** | An AI model whose parameters are published, so anyone can run it on their own computers. |
| **Answer key** | In the audit, the complete official answer to a question, built from official sources before any AI tool answered. |
| **Critical step** | A step that would send a resident the wrong way if it were missing or wrong, such as a required permit. |
| **Tool call** | One action an AI tool takes while answering, such as running a search or opening a page. |
| **Kappa** | A measure of agreement between two graders that discounts agreement expected by chance. Values of 0.8 and above are usually read as strong agreement. |
| **Rank correlation** | A measure, from −1 to 1, of how closely two rankings move together. A value near −1 means one goes up as the other goes down. |
| **Purposive sample** | A sample chosen to cover different kinds of governments, rather than drawn at random. |
| **Search engine optimization (SEO)** | Writing and structuring pages so that search engines rank them for the questions people ask. |
| **Fetch tool** | The tool an AI agent uses to open a web page. In the audit, it returned a model-written summary of the page rather than the page itself. |

### How AI tools read government websites

AI tools rarely read a government page the way a person does. The Claude tools in our audit work in two steps. A search tool returns a list of links and a model-written summary of the results. A fetch tool opens a page, converts it to text and passed it to a second, smaller model, which send back a short summary (a median of about 830 characters). The main AI tool answered the resident from those summaries and never saw the full page. GPT-6 Luna run its searches on OpenAI’s servers, so its logs show which pages it looked at but not what it read.

This makes search results decisive. What ranks for a resident’s question is what the AI tool summarizes, and often the AI tool goes no further. In more than half of the open-web answers that cited an unofficial source, the AI tool never opened an unofficial page; the unofficial content arrived through search results. Official pages that state the current rule completely, under titles and descriptions written in residents’ words, are more likely to rank above blogs and third-party guides. A rule stated in one place also gives the summarizing model less to get wrong. Search engine optimization built on accurate and complete content helps residents find the official page, and it steers AI tools toward the official source instead of the open web.

PDFs and other documents are harder still. In the audit, Claude tools tried to open 114 PDFs and could not read any of them. The fetch tool could not render 78 PDFs that appeared as compressed binary, and the rest were refused, missing, redirected or failed. On official sites alone, AI tools covered 30% of the steps whose official source was a PDF, against 58% of steps on HTML pages. On the open web the gap narrowed to 52% against 61%, because other websites restated what the PDFs said, with the risks described in Part 1. Fetch tools also stopped at redirects to another domain. Several city documents had moved to a separate file-hosting address, and in 6 of 7 cases the AI tool did not request the new address.

For technical teams, this means:

- Publish requirements, fees, deadlines and eligibility rules as HTML pages. Keep the PDF as the form to download, not the only place the rule is written.

- Where a PDF has to stay, link to it from an HTML page that summarizes what it says. Text-based, tagged PDFs help screen readers, but the fetch tool in our audit could not read most PDFs at all.

- Give pages titles and descriptions that name the service the way residents ask for it.

- Keep document addresses stable. When files move, redirect within the same domain where you can.

These results describe the AI tools used in the audit in November 2026. Other AI tools handle PDFs differently, and all of them change often, so test your own pages with the tools your residents use.

### ++ Accelerate 4: Use AI to support content authors

AI can show content teams where content fails residents and help restructure it, which stretches limited research capacity further.

**Case study: Boston. Restaurateurs want to open restaurants, not get an electrical permit.**

*Challenge:* Permits are filed one by one, by department. The City could not see the larger experiences residents were trying to complete.

*What they did:* Boston combined traditional natural language processing (clustering) with LLM labeling of the free-text comments in its permitting system. This produced a classification of permit “experiences” (such as opening a restaurant) and applied it to historical permit data.

*Result:* The City could measure how often 260 experiences occur and which administrative permits that are typically needed to complete these experiences. This approach enables the team focus interviews and other slow, specialized research where it mattered most.

**Case study: New Jersey. One website, many audiences.**

*Challenge:* The Division of Elections website serves campaigns, candidates, county election officials and voters. Only some information is relevant to each audience, and language familiar to one group puts off others.

*What they did:* The Division worked with AI for Impact, a program of the Burnes Center for Social Impact at Northeastern University, to build MAX, a semantic accessibility tool. Tools like Google Lighthouse assess a site’s technical performance, but few tools assess whether content makes sense to its audience. MAX identifies which sections of the site target which audience. It can also simulate a visitor with a specific goal and report where that visitor gets stuck.

*Result:* The Division of Elections was able to determine what elements of their website were relevant to specific audiences, what deadlines were relevant for campaigns or candidates versus voters.

*These tools don’t replace user research. They help content teams decide where to focus it.*

### ++ Accelerate 5: Enable AI features for residents

**AI search.** AI represents language as vectors (embeddings) that place words and sentences with similar meanings close together, even when the text differs. “Barber shop” and “small business” share no words but are semantically close. Residents search in their own terms, not the terms government uses, and even well-researched content cannot anticipate every phrasing.

AI search is not a chatbot. It returns a ranked list of the content most relevant to what a person is looking for. In Boston, AI search produced a 4x improvement in satisfaction with search results compared with the previous tool, reported as positive feedback by users of the search function, without any other configuration changes. AI search can be procured from vendors or enabled natively in many CMS platforms.

**Markdown versions of pages.** AI tools read content as text. HTML carries layout and rendering instructions that matter to browsers but not to an AI tool, so an AI tool reading a typical web page processes many unnecessary tokens. Markdown keeps the content and its basic structure and drops the rest. Drupal and WordPress offer third-party modules that serve pages as Markdown with no extra work for content authors. One of the Drupal modules is Markdownify, enabling Markdown for pages without any further changes to the content. **Serving Markdown substantially reduces the tokens an AI tool needs to read a page, and with them its cost and energy use. Some comparisons available online cite 30% token consumption for Markdown compared to HTML.**

**AI tools can misread layout.** Like screen readers, AI tools struggle when the visual layout does not match the underlying structure. AI models have made incredible progress in this regard, and some models will use multimodal capabilities to process how a page is rendered beyond the code, generating an image that is then analyzed. However, these types of errors impacted the performance of prototypes developed in my previous work. Examples include PDFs and pages where items appear side by side but are not related in the code (Figure 1).

*Figure 1. A department contact page where two columns appear to pair each department with its grant programs. The HTML lists them separately, so a screen reader or AI tool reads them out of order.*

### 

### 

### +++ Frontier 6: Stay attuned to new approaches

AI tools such as ChatGPT and Claude browse through search engines and headless (non-visual) browsers. Many do not yet look for Markdown versions of a page automatically, though this is changing. Site owners can signal that a Markdown version exists.

Today, AI tools have no standard way to learn how a government website is structured. Crawlers have long been guided by robots.txt, which controls access to pages, and by sitemaps, which list pages and when they were last updated. Three newer approaches are emerging:

**llms.txt** is a proposed file that describes a site’s structure for AI tools. The State of Maryland may be the first government to publish one for Maryland.gov. Evidence so far suggests that major AI tools rarely read these files. They cost little to publish but should not be a priority.

**MCP servers and agent skills** package a site’s structure, along with tools to parse it, for AI tools to use directly. For example, the immigration MCP server that I built with my sister, the immigration attorney Ana María Garcés (github.com/sgarcese/uscis-mcp), does this for USCIS policy content.

**New protocols and standards** for agent access are likely. Assign someone to track them and revisit this section yearly.

At their best, these approaches improve the experience of both AI agents and the people who rely on the information.

Don’ts for technical teams

**Don’t build MCP servers or chatbots that copy website content as a workaround for missing content management.** You will maintain two sources of truth, and they will drift apart.

**Don’t confuse a chatbot with AI search.** Residents searching a site need ranked, current results.

**Don’t let AI-generated content audits replace user research.** Complement your content management practices with AI, but research with users is the gold standard.

**Don’t jump to frontier formats before the foundation.** A Markdown version of outdated content is still outdated.

## Further Reading

In 2026 we saw several incidents of AI tools accessing government information in Australia and the United States without proper authorization. Keeping AI tools away from restricted government information is another important area of work. Good content management practices reduce these risks. For instance, reviewing content before it is posted, a common CMS feature, and auditing links both lower the risk of a confidential document appearing on the website. There is also a growing need to detect abusive bots on government websites.

The Beeck Center at Georgetown University has a great report, *Making Government a Trusted Source in AI Systems,* discussing how modern web application filters can block AI tools and bots more selectively. They also explain the different types of traffic that AI tools drive to government websites: scraping for model training, search indexing, and user traffic. The report shows differences in the traffic that different AI models send to government websites. There appears to be value in letting AI models access government information for training, but real-time access to rapidly changing information is also critical.

<https://beeckcenter.georgetown.edu/report/making-government-a-trusted-source-in-ai-systems/>

Another great article comes from the Open Government Partnership and POPVOX Foundation, *The Machine-Legible Record: In an Age of AI Agents, Government Open Data Needs an Update*. Municipal codes, zoning codes, budget books, state regulations and federal law are all critical information resources managed and published by governments, especially legislative branches. These documents are highly structured and usually hosted in specialized systems. This article calls for key improvements to these systems to enable AI access. MCP servers and other AI tools that provide structured and reliable access to regulatory information would complement the recommendations included in the *Roadmap for Agentic Interfaces*.

https://medium.com/ogp-horizons/the-machine-legible-record-in-an-age-of-ai-agents-government-open-data-needs-an-update-35459cec9169

# Appendix A: An Audit of City, State and Regional Government Websites

This section was written by Claude Opus 5.5 based on an analysis directed by Santiago Garcés Escobar and built using Claude Code. It seemed fitting to use AI to assess how accessible government websites are to AI.

The methodology and the findings, with the names of the audited governments redacted, are at <https://github.com/AI-Lab-for-Cities-at-Harvard/government-website-ai-audit>. Individual governments can contact the author to get their results or to request an audit.

## What an audit of government websites found

To test this roadmap against what residents actually experience, we asked AI tools the questions residents ask, on the websites of 39 governments in four countries. We graded every answer against a complete official answer.

The main analysis uses three AI models that answered every question for every government, once with the open web and once restricted to official sites: 1,404 answers. We recorded:

- every step each answer covered or missed;

- every claim that would send a resident the wrong way;

- every official website that refused the AI tool.

The examples of wrong answers that were here are now in Part 1, under “What residents were told.”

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
<img src="media/image16.png" title="Figure 1" alt="Figure 1" />
<figcaption><p><strong>Figure A1.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

The same pattern holds step by step (partly covered steps count as half):

|                                      | **Open web** | **Official sites only** |
|--------------------------------------|--------------|-------------------------|
| Step on a reachable page             | 60%          | 54%                     |
| Step on a page that refused AI tools | 58%          | 37%                     |

<figure>
<img src="media/image17.png" title="Figure 2" alt="Figure 2" />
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
<img src="media/image18.png" title="Figure 3" alt="Figure 3" />
<figcaption><p><strong>Figure A3.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

Of the 104 life experiences where we could check, fewer than half (**49**) had a page on the government's own site that walks residents through the whole journey.

#### 5. Governments that keep answers on fewer websites answer better on their own

Only **7 of 39** governments let AI tools cover more than half of a complete answer from official sites alone. Compared with the other 32:

- **Fewer websites:** a complete answer relied on a median of **7** separate websites, against **12**.

- **Less blocking:** a median of **3%** of steps sat behind a site that refused AI tools, against **9%**.

- **Main site:** 29% of their main sites ever refused an AI tool, against 59% of the rest.

- **CMS:** 71% run a CMS we could identify, against 94% of the rest, so having a CMS does not explain the gap.

Among cities, the more separate websites an answer was spread across, the less a city's own sites could answer. The rank correlation was **−0.84** for US cities and **−0.60** for cities elsewhere. For regional governments the pattern was weak (−0.30): their answers span many agencies by design.

<figure>
<img src="media/image19.png" title="Figure 4" alt="Figure 4" />
<figcaption><p><strong>Figure A4.</strong> Source: website audit, November 2026. Aggregate results; no government is identified.</p></figcaption>
</figure>

Consolidating content on fewer, well-run sites, organized around what residents are trying to do, is what separated the best results.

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
<img src="media/image20.png" title="Figure 5" alt="Figure 5" />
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
<img src="media/image21.png" title="Figure 6" alt="Figure 6" />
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
| **++ Accelerate 4:** AI to support content authors | **Not tested.** It happens inside government. |
| **++ Accelerate 5:** AI search and Markdown | **Not yet testable.** No site in the sample serves Markdown. The gap between open web and official sites only shows how much residents' AI tools rely on outside search engines today, and it varies by model from none to 20 points. |
| **+++ Frontier 6:** llms.txt, MCP and agent skills | **Consistent with "track, don't prioritize".** Only 2 of 39 sites published llms.txt. The foundation gaps above are much larger. |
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

**The teams behind the sites.** For each government we searched public sources (organization charts, budgets, job postings, official pages) for a digital services team, dedicated web content staff, a chief digital or data officer and a published web content policy. A second check opened every source and kept only what a page confirmed.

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
