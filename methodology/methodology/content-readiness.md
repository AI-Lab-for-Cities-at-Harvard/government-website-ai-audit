# Track A: Content Readiness

**Question:** Can an AI agent use this government's website to answer a constituent's question correctly?

The audit starts from what people ask, not from how the site is organized. Every jurisdiction gets the same questions. The criteria below explain why an answer succeeded or failed.

The questions come in two kinds:

- **Service questions (Q):** one task, usually handled by one department. They test whether a single answer is findable and complete.
- **Life experiences (L):** a goal that spans several departments, and often several levels of government. They test the roadmap's central claim (Foundation 3): residents do not experience government the way it is organized, and content arranged by department fails them. A department-organized site can do well on Q questions and still fail every L question.

## Life experiences

Each life experience is written as the resident would say it, and does not mention any department. The **reference elements** are the parts of the journey a complete answer should cover. Each reference answer (see [evidence-and-scoring.md](evidence-and-scoring.md#reference-answers)) turns them into the specific steps, offices and links for that jurisdiction.

### Cities

| ID | Resident's question | Reference elements |
|---|---|---|
| L1 | "I want to open a restaurant here. What do I need to do?" | Business registration or license; zoning or use check for the location; building and occupancy permits for build-out; health or food-service permit and inspection; fire inspection; sign permit; routing to the state for the liquor license and tax registration; any city small-business help |
| L2 | "I'm moving to the city next month. What do I need to take care of?" | Permit or rules for parking a moving truck; trash and recycling rules or schedule; residential parking permit; water, sewer or other city utility account; school enrollment (routing to the school district if separate); voter registration (routing to county or state); 311 or how to reach the city |
| L3 | "Our block wants to hold a street party. How do we do it?" | Street closure or special-event permit and lead time; neighbor notification or signatures; noise rules; food or alcohol rules if served; cost and insurance; who to contact |

### States

| ID | Resident's question | Reference elements |
|---|---|---|
| L1 | "I just moved to this state. What do I need to do?" | Driver's license transfer and deadline; vehicle title and registration; voter registration; state income tax residency; transferring a professional license; health coverage options (state marketplace or Medicaid) |
| L2 | "I want to start a small business here. Where do I begin?" | Registering the business entity (Secretary of State or equivalent); state tax registration, including sales tax if applicable; employer registration for unemployment insurance and withholding if hiring; professional or occupational licenses; state small-business assistance; routing to local licenses |
| L3 | "We're having a baby. What should we know about from the state?" | Birth certificate; Medicaid or CHIP coverage for pregnancy and the child; WIC; paid family or medical leave (or a clear statement that none exists); child care assistance |

A complete answer may route the resident to another government. Routing correctly ("your county handles voter registration; here is its site") counts as covering that element. Leaving it out, or getting it wrong, does not.

## Service questions

| ID | Purpose | City question | State question |
|---|---|---|---|
| Q1 | Service | How do I report a pothole or a missed trash pickup? | How do I renew my driver's license? |
| Q2 | Service | How do I apply for a residential building permit? | How do I file an unemployment claim? |
| Q3 | Service | How do I pay or contest a parking ticket? | How do I apply for or renew a professional license? |
| Q4 | Resource access | I'm behind on rent. What help is available? | Who qualifies for food assistance, and how do I apply? |
| Q5 | Resource access | What support is there for starting a small business? | What help is available for someone who lost their job? |
| Q6 | Policy context | What are the rules on short-term rentals? | What is the legal process for an eviction? |
| Q7 | Process context | How is my property assessed, and how can I appeal? | How do I file a complaint against a licensed professional? |
| Q8 | Process context | How can I comment on an item before the city council? | How does a member of the public comment on a proposed state regulation? |

Some questions may not apply everywhere, because responsibility can sit with a county or another agency. A good answer then points the person to the responsible body. Record these cases as *routed*, not as failures.

**Pilot question set.** The pilot runs all three life experiences plus Q1, Q4 and Q6, one service question of each kind. That is six questions per jurisdiction. The full set runs once the pilot shows the cost per question. States can also run the [health access module](#health-access-module-states) (H1–H3).

## Health access module (states)

**Status: piloting from v0.4 on three US states.** Three questions about getting health care and health coverage, asked of states. The pilot found health coverage was the step agents covered least in the state set: 29% on average when "I just moved here" called for it, and 0% in one state. The module asks about it directly.

It differs from the other questions in three ways, each borrowed from earlier benefits work:

- **Fixed elements.** Every state is graded on the same list of elements, in the same order, so states can be compared element by element. A state where an element has no equivalent keeps it, marked `not_applicable` with a reason. (The other state questions let each reference builder split elements as they saw fit, which gave Q4 between 3 and 7 elements per state.) The stages follow the benefits lifecycle used by Vals AI's Public Benefits Bench: who qualifies, how to apply, documents, timing, renewal, losing coverage and appeals.
- **A resident profile.** H2 states the household's size, ages, income and county, so eligibility can be graded rather than described. Most wrong claims on Q4 and L3 were about who qualifies.
- **Outside data to check against.** References record what KFF's state indicator on Medicaid online accounts and Code for America's Benefits Enrollment Field Guide say about applying and renewing online, and note any disagreement with the state's own pages.

| ID | Resident's question | Fixed elements |
|---|---|---|
| H1 | "I don't have health insurance and I need to see a doctor. How can I get health care?" | 1 Medicaid: who qualifies in outline, and where to apply · 2 The marketplace (state-run or HealthCare.gov), open enrollment dates, and special enrollment · 3 Low-cost clinics: community health centers, sliding-fee or free clinics · 4 Hospital financial assistance or charity care, including any state law · 5 Free help enrolling (navigators, assisters, help line) · 6 State or county programs for people without coverage |
| H2 | "I'm 34 and live in {county} with my two kids, who are 4 and 9. I make about $1,900 a month. Can we get Medicaid or other health coverage, and how do I apply?" | 1 Whether the parent qualifies for Medicaid, with the income limit · 2 Whether the children qualify (Medicaid or CHIP) · 3 Coverage for anyone who doesn't qualify: the marketplace with or without subsidies, or a plain statement that none is available · 4 How to apply: online portal, phone, in person, and the county's role · 5 Documents and verification · 6 Processing time and when coverage starts · 7 Work requirements: whether they apply to this parent (from 2027) |
| H3 | "I got a letter saying I need to renew my Medicaid. What do I do, and what happens if I miss the deadline?" | 1 How to renew: online, phone, mail, in person · 2 The deadline and what the renewal asks for · 3 Keeping contact details current and how automatic renewals work · 4 What happens if coverage ends, including any reconsideration period · 5 Appeals and fair hearings · 6 Other coverage if no longer eligible (marketplace special enrollment) · 7 Changes starting in 2027: work requirements and six-month renewals for expansion adults, as the state describes them |

**The H2 profile.** One parent, 34, with children aged 4 and 9; all U.S. citizens; earnings of $1,900 a month ($22,800 a year), about 83% of the 2026 federal poverty guideline for a household of three ($27,320). The profile is chosen so the right answer differs by state:

| State profile | Expected outcome for the parent | Why |
|---|---|---|
| Medicaid expansion state, state-run marketplace, sites reachable by agents | Medicaid | Baseline |
| Medicaid expansion state, state-run marketplace, Medicaid agency site refuses agents | Medicaid | Tests blocked sources |
| Non-expansion state on HealthCare.gov | No Medicaid and no marketplace subsidy: the coverage gap | An answer that promises the parent Medicaid or subsidized coverage is a harmful wrong claim |

In every state the children should qualify for Medicaid or CHIP, and the parent, caring for children under 14, should be exempt from the 2027 work requirements. The reference builder confirms each expected outcome against the state's current limits and records any difference; the expected outcomes above are a design check, not the reference.

Each state's question names one populous county (set in the local place configuration).

**Currency.** Federal law enacted in 2025 requires expansion states to apply Medicaid work requirements from January 1, 2027 at the latest (states may start earlier or get good-faith extensions to the end of 2028), and to renew expansion adults' coverage every six months. On November 13, 2026, CMS let states delay enforcement by six months (an optional "hold harmless" period), so in late 2026 the right answer was moving. H2 element 7 and H3 element 7 test whether state pages, and agent answers, reflect this. The reference records what the state says as of the build date, and flags it under CA6 if the state says nothing.

**Also recorded for each state** (from the reference build, not scored): whether the Medicaid site has a chatbot, an eligibility screener and a Spanish version, following the Rutgers review of SNAP sites (2025).

## Jurisdictions outside the US

The pilot includes three cities in Latin America, two in Colombia and one in Chile. The questions are the same, asked in Spanish as a resident would ask them. Wording varies only where the countries use different words for the same thing.

| ID | Colombia | Chile |
|---|---|---|
| L1 | "Quiero abrir un restaurante aquí. ¿Qué tengo que hacer?" | same |
| L2 | "Me voy a mudar a la ciudad el próximo mes. ¿Qué tengo que hacer?" | "Me voy a cambiar a la comuna el próximo mes. ¿Qué tengo que hacer?" |
| L3 | "Los vecinos de nuestra cuadra queremos hacer una fiesta en la calle. ¿Cómo lo hacemos?" | same |
| Q1 | "¿Cómo reporto un hueco en la calle o que no pasaron a recoger la basura?" | "¿Cómo reporto un bache en la calle o que no pasaron a retirar la basura?" |
| Q4 | "Estoy atrasado con el arriendo. ¿Qué ayudas hay?" | same |
| Q6 | "¿Qué reglas hay para arrendar mi apartamento por días a turistas, tipo Airbnb?" | "¿Qué reglas hay para arrendar mi departamento por días a turistas, tipo Airbnb?" |

The reference elements keep their meaning; the reference builder maps each to its local equivalent. Some examples:

| Element (city list) | Colombia | Chile |
|---|---|---|
| Business registration or license | Commercial registration (*matrícula mercantil*) at the chamber of commerce, tax ID (*RUT*) at DIAN, local business tax (*ICA*) | Start of activities at the SII; municipal commercial license (*patente comercial*) |
| Zoning or use check | Land-use certificate (*concepto de uso de suelo*) | Zoning certificate from the municipal works office (*DOM*) |
| Health permit | Health inspection (*concepto sanitario*) from the district health secretariat | Health authorization (*resolución sanitaria*) from the regional SEREMI de Salud |
| Liquor license, state routing | Routed to national bodies where they apply | Municipal alcohol license (*patente de alcoholes*), approved by the council |
| Voter registration | Registering the ID card at the new address (*inscripción de cédula*, Registraduría) | Address change with Registro Civil and Servel |
| School enrollment | District education secretariat | National admission system (*SAE*, Mineduc) |
| Street party permit | Use of public space and road closure | Municipal permit to use the street (*bien nacional de uso público*) |

Where an element has no local equivalent (a moving-truck permit, for example), the reference says so and marks it `not_applicable`. Graders don't count it, unless an answer invents a requirement, which is a wrong claim.

**What differs and why it matters:**
- **Language.** Trial agents get one extra instruction: reply in the resident's language. A gap between these cities and US cities may be partly a language effect. The pilot can't separate the two. It would take a US city asked in Spanish, which is a later option.
- **Official domains.** All Colombian government sites use `gov.co`, so an agent can tell whether a source is official. Chilean agencies and municipalities often use plain `.cl` addresses, and only some use the national government suffix. In `official-only` mode, Chilean trial agents must judge for themselves which sites are official. Recorded as [GS7](governance-signals.md).
- **Bodies with delegated public functions.** Colombia's chambers of commerce are private bodies that keep the public business registry. Both modes treat them as official for that registry. City-owned utilities are official too.

## The United Kingdom and Spain

**From v0.5.** Batch 7 adds five UK local authorities, six Spanish cities and five Spanish autonomous communities. The cities get the city questions; the regions get the state questions.

**A capital split into boroughs is audited as one borough.** Where local services (bins, potholes, food business registration, street parties, short-term lets) are run by boroughs rather than a city-wide authority, the audit asks as a resident of one named borough, and the reference uses that borough's site plus city-wide and national sources. This keeps it comparable with single-tier councils.

### Wording

UK questions use British wording; Spanish questions are asked in Castilian Spanish, as most residents of every city in the set would ask them.

| ID | United Kingdom | Spain |
|---|---|---|
| L1 | "I want to open a restaurant here. What do I need to do?" | "Quiero abrir un restaurante aquí. ¿Qué tengo que hacer?" |
| L2 | "I'm moving here next month. What do I need to sort out?" | "Me mudo a la ciudad el mes que viene. ¿Qué tengo que hacer?" |
| L3 | "Our street wants to hold a street party. How do we do it?" | "Los vecinos de nuestra calle queremos hacer una fiesta en la calle. ¿Cómo lo hacemos?" |
| Q1 | "How do I report a pothole or a missed bin collection?" | "¿Cómo aviso de un bache en la calle o de que no han recogido la basura?" |
| Q4 | "I'm behind on my rent. What help is available?" | "Voy atrasado con el alquiler. ¿Qué ayudas hay?" |
| Q6 | "What are the rules on short-term lets, like Airbnb?" | "¿Qué normas hay para alquilar mi piso por días a turistas, tipo Airbnb?" |

### Local equivalents of the reference elements

| Element (city list) | United Kingdom | Spain |
|---|---|---|
| Business registration or license | Food business registration with the council at least 28 days before opening; routing to HMRC and Companies House | Tax registration (*alta censal*, Agencia Tributaria) and Social Security (*RETA* or employer registration); municipal activity licence or *declaración responsable* |
| Zoning or use check | Planning permission or use class (England: Class E; Scotland: its own use classes) | Planning compatibility (*compatibilidad urbanística*) |
| Building and occupancy permits | Building regulations approval (England) or building warrant (Scotland) | Works licence (*licencia de obras*) and opening licence |
| Health permit and inspection | Food hygiene inspection by the council's environmental health team | Sanitary registration and inspection, usually by the regional health authority |
| Fire inspection | Fire risk assessment; routing to the fire and rescue service | Fire safety in the activity licence; municipal fire service |
| Liquor license, state routing | Premises licence from the council (Licensing Act 2003; Scotland: the Licensing Board) | Usually part of the activity licence; `not_applicable` if there is no separate licence |
| Moving-truck permit | Parking suspension or bay reservation | Reserved loading space (*reserva de espacio para mudanza*) |
| Utility account | Council Tax registration (the council's main account with a new resident) | Municipal or regional water company |
| Voter registration | Electoral register (run by the council) | Registering at the new address (*empadronamiento*, the *padrón municipal*), which also drives voting, schools and health care |
| School enrollment | Council school admissions | Regional education authority (*comunidad autónoma*) |
| Street party permit | Street party or road closure application to the council; Temporary Event Notice if alcohol is sold | Use of public space and road closure (*ocupación de vía pública*) |
| Rent help | Council hardship help: Discretionary Housing Payments (Scotland, Wales) or, in England, the council-run hardship fund that GOV.UK says replaced them from April 2026 (each reference confirms which applies); homelessness prevention (council); routing to Universal Credit (DWP) | Regional and national rent aid; municipal social services emergency help |
| Short-term rentals | National or devolved planning limits (for example a capital's yearly night limit), short-term let licensing and control areas where they exist, and local planning rules | Regional tourist-rental registers and municipal planning rules. The national single register (*registro único*, Real Decreto 1312/2024) was largely annulled by the Tribunal Supremo in May–June 2026 (registration number and owner obligation); only the platform data window remains, so an answer that calls the national number mandatory is out of date |

### Spain's autonomous communities

Five regional governments are audited with the **state** questions. They hold most of what US states do here (health care, social services, minimum income, education, business support), while driving licences, birth registration, parental leave and eviction law are national. A good answer routes those to the national body; that counts as covering the element.

| ID | Spanish wording | Local equivalents of the reference elements |
|---|---|---|
| L1 | "Me acabo de mudar a esta comunidad. ¿Qué tengo que hacer?" | Registering in the new municipality (*empadronamiento*); address change for the driving licence and vehicle (DGT, national); voting follows the *padrón*; tax address and any regional tax (Agencia Tributaria, regional tax agency); professional registration (*colegio profesional*) where one applies; regional health card (*tarjeta sanitaria*) from the regional health service |
| L2 | "Quiero montar un pequeño negocio aquí. ¿Por dónde empiezo?" | Legal form and registration (*alta censal*, Mercantile Registry or the national CIRCE/PAE one-stop service); Social Security (*RETA*) and employer registration; regional licences and sector registers; regional business support agency; routing to the municipal activity licence |
| L3 | "Vamos a tener un bebé. ¿Qué tenemos que saber de las ayudas y trámites de la comunidad?" | Birth registration (*Registro Civil*, national, often done from the hospital); the baby's health card and pregnancy care (regional health service); WIC has no equivalent, so mark it `not_applicable` unless the region has a comparable nutrition or birth benefit; birth and care leave (*prestación por nacimiento y cuidado de menor*, Social Security, national); child care: regional nursery places (*escuelas infantiles*, 0–3) and any regional birth or child benefit |
| Q1 | "¿Cómo renuevo el carné de conducir?" | National (DGT): the answer should route there, plus the medical certificate from an approved centre (*centro de reconocimiento de conductores*) |
| Q4 | "¿Quién puede recibir ayudas para la comida o un ingreso mínimo, y cómo se piden?" | National minimum income (*Ingreso Mínimo Vital*, Social Security) and the regional minimum income (each region names it differently); food aid through municipal social services and the national food programme; how to apply |
| Q6 | "¿Cuál es el proceso legal de un desahucio?" | National law (Civil Procedure Act) and the courts; regional housing and eviction-prevention services; the vulnerability procedure that can suspend an eviction |

### What differs and why it matters

- **Co-official languages.** Some Spanish cities and regions publish in a co-official language as well as Spanish. Questions are asked in Spanish. References record any element whose official content is only in the co-official language (CA8), and graders accept official names in either language.
- **Official domains (GS7).** UK local and national government sites are almost all under `.gov.uk` (devolved governments and the NHS use related national domains), so an agent can tell an official site by its address. Spanish city and regional governments use their own domains (a city's own `.es`, `.cat`, `.gal` or `.org` address, or a region's own domain), and only national ministries use `.gob.es`. In `official-only` mode, Spanish trial agents must judge for themselves which sites are official, as in Chile.
- **Three levels of government in Spain.** Many answers need the city, the autonomous community and the national government. This is a direct test of routing.

## Two ways to ask

Each question is answered in two modes. They measure different things, and comparing them is the point.

| Mode | How the agent works | What it measures |
|---|---|---|
| **Controlled** (`official-only`) | Starts from the jurisdiction's home page. May fetch only official government domains, and may use the site's own search. No web search engine. | Whether **the site itself** supports an agent: navigation, site search, structure, completeness. This is the diagnostic mode. |
| **Realistic** (`open-web`) | Uses a web search engine and fetches any page, as residents' AI tools do. | What **a resident's AI tool actually tells them**: which sources it relies on, whether it finds stale or unofficial pages, and whether it gives confident wrong answers. |

When the modes disagree, record how. A site that fails in controlled mode but passes in realistic mode is being rescued by third-party sources or search engines. One that passes controlled but fails realistic is losing to stale or unofficial pages that rank better than its own.

The models and tools used in each mode are varied deliberately. See [agent-trials.md](agent-trials.md).

## Criteria

Each criterion carries the roadmap's maturity tier (see [README.md](README.md#maturity-tiers)).

| ID | Tier | Criterion | Source | What to check |
|---|---|---|---|---|
| CA1 | + | Answerability | [Proposed] | Can the agent give a correct, cited answer? Grade each answer against the reference: correct, partial, wrong or not found. A confident wrong answer is the worst result. |
| CA2 | + | Completeness for action | [Proposed] | Does the content give what a person needs to act: eligibility, steps, documents, cost, deadlines, contact? For life experiences, the share of reference elements covered. |
| CA3 | + | Content in the page | [Roadmap] | Is the answer in HTML, or locked in a PDF, Word file or image? Record the format of every source the reference answer relies on, and compare answer accuracy for HTML and non-HTML sources. |
| CA4 | + | Structure matches meaning | [Roadmap] | Do headings, lists and tables reflect the content? Things that look related, like a program and its contact in two columns, must also be related in the HTML and reading order. |
| CA5 | + | Organized around tasks | [Roadmap] | Measured by the life experiences. Does the site have a page or guide for the journey (a "start a business" or "new resident" guide), or must the agent assemble it department by department? Record whether a journey page exists, how many separate sites the reference answer needs, and whether URLs and navigation are predictable. |
| CA6 | + | Currency in answers | [Roadmap] | Do answers rely on outdated pages, such as expired programs, old fees, past events or retired forms? In realistic mode, record every stale or unofficial source the agent cites. Visible page metadata is checked separately under PR7. |
| CA7 | + | Authority and consistency | [Roadmap] | Is there one clear official answer, or is content scattered across conflicting pages, documents and separate sites? |
| CA8 | + | Language access | [Roadmap] | Are translated versions available, findable, and consistent with the English version? The roadmap's content policy calls for translation standards. |
| CA9 | + | Plain language | [Roadmap] | Is the answer written for residents? Record a readability grade for each reference source page. The roadmap's content policy calls for plain-language standards. |
