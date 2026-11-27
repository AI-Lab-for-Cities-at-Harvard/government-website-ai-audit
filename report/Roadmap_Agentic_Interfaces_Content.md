# A Roadmap for Agentic Interfaces in Government

## This is the first in a series of 3 publications on investments that Cities, States/Provinces/Territories, and National Governments should make to improve access to information in the age of AI – even to improve human experience.

Written by Santiago Garcés Escobar

Co-Founder of the AI Lab for Cities at Harvard University

With support from Fernando Fernandez-Monje, Harvard University

## Summary

Residents already use AI tools such as chat assistants, AI search and agents that browse websites and fill in forms to find and act on government information. These tools work with whatever governments publish today, without any change on the government’s part. When that content is scattered, outdated or hard to parse, AI tools give residents unreliable answers. Governments absorb the cost: confused residents, incorrect submissions, and automated traffic they did not plan for.

This paper sets out a roadmap across three kinds of digital interfaces, ordered by how soon residents’ AI tools are likely to depend on them:

**Content:** websites, documents, FAQs and regulations

1.  

**Data portals:** open data catalogs and APIs

2.  

**Transactional systems:** permitting, licensing and benefits enrollment

Each recommendation carries a maturity level:

**+ Foundation.** Needed by every government, with or without AI.

**++ Accelerate.** Builds on the foundation and puts AI to work.

**+++ Frontier.** Emerging practices to track and pilot. Evidence is still limited.

**Terms used in this paper**

**Residents:** the people and businesses government serves.

## 

## **AI tool:** any AI system a resident uses to find or act on information, including chat assistants and AI search.

**AI agent:** an AI tool that takes actions on a person’s behalf, such as navigating a website or completing a form.

**Crawler:** an automated program that indexes or copies web content.

## 1. Content

What governments should do

**+ Invest in a content management system.**

**+ Develop content governance and policies.**

- **+ Invest in digital services teams with content strategists.**

- **++ Use AI to support content authors.**

- **++ Enable AI features for residents:** AI search and Markdown versions of pages.

**+++ Stay attuned to new approaches:** llms.txt, MCP servers and agent skills.

The first three are the foundation. Without them, AI features make outdated or disorganized content easier to reach.

### Why content comes first

- Governments rarely treat web pages, documents, FAQs and regulations as data. For AI tools, they are the most important data a government publishes. They are what an AI tool reads when a resident asks “What permit do I need?” or “Am I eligible?”

Content management is the external-facing part of knowledge management. It is how government tells residents what is expected of them, so they can get things done efficiently. Thirty years after governments first published on the web, government content is still scattered across PDFs, Word documents and standalone websites. WhiteHouse.gov moved to a modern open-source CMS (Drupal) in 2009, and the City of Boston relaunched Boston.gov on one in 2016.

AI tools raise the stakes in two ways:

- **They find what people don’t.** Crawlers and agents reach pages that are no longer linked or indexed. An outdated page that residents wouldn’t find, can act as a source for an AI tool.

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

**When content is organized,** **in structure and in** **substance, around what residents are trying to accomplish, it is** **clearer to residents and** **more likely to be retrieved by an AI tool answering a resident’s question.**

This work needs dedicated people: content strategists and designers in a digital services team who research resident needs, organize content around tasks and coordinate across departments. Neither a CMS nor AI replaces them. The next recommendation makes them more effective.

### ++ Accelerate 4: Use AI to support content authors

AI can show content teams where content fails residents and help restructure it, which stretches limited research capacity further.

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

1.  
2.  

Don’ts

**Don’t** **block AI tools from accessing government websites**. Using web application filters and resources to protect our public infrastructure from abusive traffic, including denial of service attacks is important. But if you block completely the access of AI tools, including blocking headless browsers, will lead to the public missing an opportunity to find reliable information that matters to them.

**Don’t build MCP servers or chatbots that copy website content as a workaround for missing content management.** You will maintain two sources of truth, and they will drift apart.

1.  **Don’t confuse a chatbot with AI search.** Residents searching a site need ranked, current results.

**Don’t let AI-generated content audits replace user research.**

**Don’t jump to frontier formats before the foundation.** A Markdown version of outdated content is still outdated.

2.  
