---
manual: AI Commercial Field Manual
subtitle: Semantic Macros for Finding, Reaching, and Converting Buyers
version: 1.0
schema_version: 1.0
token_layer: commercial
canonical_token_style: bracketed-kebab-case
entry_fields:
  - token
  - aliases
  - taxon
  - commercial_signature
  - implicit_checklist
  - description_cues
  - design_levers
  - boundary
  - use_when
  - checklist_strength
---

# AI Commercial Field Manual

## Semantic Macros for Finding, Reaching, and Converting Buyers

### Purpose

The *AI Coding Field Manual* names high-density artifacts and system behaviors. The *AI Runtime Field Manual* names how executable work proceeds. The *AI Boundary State Field Manual* names the conditions an artifact must satisfy before responsibility transfers.

This manual adds the commercial layer:

> **Commercial tokens tell an AI how an offering should be matched to a market, interpreted by a buyer, carried through a route to market, converted into outreach and sales action, and measured against revenue outcomes.**

The tokens are not invented prompt jargon. They are canonical professional terms drawn from marketing, product marketing, sales, sales development, revenue operations, advertising, professional-services marketing, and go-to-market practice. The square-bracket notation and kebab-case normalization are local machine syntax; the underlying terms pre-exist this manual.

This manual is designed for a semantic prompt compiler. A user can describe the desired commercial behavior in ordinary language. The compiler infers the professionally recognized constructs that most precisely describe it, expands their latent obligations, and recompiles the prompt into the actual task.

Examples:

- “Figure out who is most likely to hire this technical writing firm.” → `[market-segmentation]` + `[ideal-customer-profile]` + `[sales-trigger]`
- “Find named companies that probably need it right now.” → `[target-account-list]` + `[account-research]` + `[trigger-based-selling]`
- “Email the right person several times without repeating the same pitch.” → `[buying-center]` + `[sales-cadence]` + `[outreach-sequence]`
- “Reach people already searching for help before a submission deadline.” → `[demand-capture]` + `[paid-search]` + `[conversion-path]`
- “Use patent firms and grant consultants to send clients.” → `[partner-marketing]` + `[referral-marketing]`
- “Outline the complete sales and marketing approach for this site.” → `[STP-framework]` + `[ideal-customer-profile]` + `[positioning]` + `[service-packaging]` + `[go-to-market-strategy]` + `[channel-strategy]` + `[prospecting-plan]` + `[measurement-plan]`

---

# I. Core Model

## The Complete Prompt Stack

A high-control commercial prompt can use the following semantic layers.

### 1. Commercial object — what is being sold

Examples: a technical review, a productized writing service, a consulting engagement, a software tool, a subscription, a report, or a physical product.

### 2. Market token — where the offer should compete

Examples: `[market-segmentation]`, `[target-market]`, `[beachhead-market]`, `[market-opportunity-assessment]`

### 3. Buyer token — which organizations and people matter

Examples: `[ideal-customer-profile]`, `[buyer-persona]`, `[buying-center]`, `[target-account-list]`

### 4. Demand token — why purchase becomes relevant

Examples: `[jobs-to-be-done]`, `[sales-trigger]`, `[intent-data]`, `[decision-criteria]`

### 5. Meaning and offer token — what the buyer should understand and buy

Examples: `[positioning]`, `[value-proposition]`, `[messaging-framework]`, `[service-packaging]`, `[pricing-strategy]`

### 6. Motion and channel token — how the market is reached

Examples: `[go-to-market-strategy]`, `[sales-motion]`, `[outbound-sales]`, `[demand-capture]`, `[channel-strategy]`

### 7. Execution token — what commercial work is performed

Examples: `[prospecting-plan]`, `[sales-cadence]`, `[campaign-plan]`, `[sales-playbook]`, `[lead-routing]`

### 8. Artifact and behavior token — what implementation exists

Examples from the coding manual: `[landing-page]`, `[pricing-page]`, `[case-study]`, `[quote-builder]`, `[crm-pipeline]`, `[funnel-analysis]`

### 9. Runtime token — how commercial work executes

Examples from the runtime manual: `[semantic-prompt-compiler]`, `[event-trigger]`, `[workflow-runtime]`, `[approval-gate]`, `[interpretation-trace]`

### 10. Authority and boundary token — what governs and completes it

Examples from the boundary-state manual: `[canonical-reference]`, `[client-ready]`, `[launch-ready]`, `[sales-ready]`, `[citation-audited]`

The compact grammar is:

```text
Analyze [COMMERCIAL OBJECT] using [MARKET / BUYER / DEMAND TOKENS].

Define [POSITIONING / OFFER TOKENS].
Select [MOTION / CHANNEL TOKENS].
Execute through [PROSPECTING / OUTREACH / CAMPAIGN / SALES TOKENS].
Operate with [PIPELINE / MEASUREMENT TOKENS].

Build any required [ARTIFACTS] with [RUNTIME].
Treat [SOURCE] as [AUTHORITY].
Deliver [BOUNDARY STATE].
Return [INTERPRETATION TRACE / COMMERCIAL EXECUTION MANIFEST].
```

## Commercial Layer Stack

```text
MARKET        — where opportunity exists and which segment is selected
BUYER         — which accounts, roles, and buying groups matter
DEMAND        — which job, pain, trigger, signal, or criterion drives purchase
MEANING       — how the offer is positioned and explained
OFFER         — what is packaged, priced, proven, and made safe to buy
MOTION        — the repeatable commercial model used to acquire customers
CHANNEL       — where buyers encounter and access the offer
PROSPECTING   — how named accounts and contacts are found and prioritized
OUTREACH      — how contact unfolds across messages, channels, and time
CONVERSION    — how interest becomes qualification, proposal, and commitment
PIPELINE      — how opportunities are staged, routed, forecast, and governed
MEASUREMENT   — how performance, causes, and learning are established
```

A prompt does not need one token from every layer. Select the smallest token stack that fully determines the intended commercial task.

---

# II. Qualification Rule

A phrase qualifies as a commercial token when it has all or most of these properties:

1. **It is an attested professional term.** It appears in established marketing, sales, advertising, product-marketing, revenue-operations, consulting, or business literature and practice.
2. **It names a commercial construct, method, deliverable, state, or operating motion.** It does more than indicate a general desire for growth.
3. **It implies several coupled obligations.** `[ideal-customer-profile]` implies fit, value, conditions, observable signals, and disqualifiers—not merely an industry label.
4. **It materially constrains the output.** `[sales-cadence]` determines channels, intervals, touch count, branching, and stop conditions.
5. **It has recognizable near-neighbors.** `[sales-pipeline]` is not `[sales-funnel]`; `[demand-generation]` is not `[demand-capture]`.
6. **Its output can be inspected for completeness.** A practitioner can identify missing fields, unsupported assumptions, or invalid substitutions.
7. **It can be inferred from ordinary-language mechanics.** “Contact them when they announce a filing or funding round” identifies `[trigger-based-selling]` without naming it.
8. **Naming it causes the AI to infer missing commercial work.** The token expands the prompt into a latent professional checklist.

## Canonicalization Rule

The professional term remains unchanged in meaning. Machine syntax normalizes it as follows:

- spaces and slashes become hyphens;
- common acronyms retain uppercase letters;
- punctuation is removed where needed for stable parsing;
- aliases map to one canonical token unless the practices have materially different obligations.

Examples:

```text
A/B test                         → [A-B-test]
segmentation, targeting, positioning → [STP-framework]
ideal customer profile          → [ideal-customer-profile]
decision-making unit            → [buying-center] alias: DMU
sales and marketing SLA         → [marketing-sales-SLA]
```

## Excluded by Default

These phrases are too broad, subjective, or underdetermined on their own:

`marketing`, `sales`, `growth`, `promotion`, `outreach`, `strategy`, `campaign`, `audience`, `content`, `branding`, `social media`, `get leads`, `find customers`, `go viral`, `professional`, `compelling`, `high-converting`, `aggressive`, `full funnel`

Useful upgrades:

- “market this” → `[STP-framework]` + `[positioning]` + `[channel-strategy]`
- “find customers” → `[ideal-customer-profile]` + `[target-account-list]` + `[prospecting-plan]`
- “do cold outreach” → `[account-research]` + `[cold-email]` + `[sales-cadence]` + `[outreach-sequence]`
- “get leads” → `[lead-generation]`, `[demand-capture]`, or `[demand-generation]` according to the actual need
- “write better copy” → `[positioning]` + `[messaging-framework]` + `[proof-points]` before copy generation
- “track sales” → `[lifecycle-stage]` + `[sales-pipeline]` + `[measurement-plan]`
- “target decision makers” → `[buying-center]` + `[stakeholder-map]` rather than one guessed title
- “run ads” → `[paid-search]`, `[media-plan]`, or another named channel with objective and conversion path

---

# III. Commercial Checklist Strength

## Level A — Formally Defined Frameworks and Long-Established Constructs

Examples: `[STP-framework]`, `[TAM-SAM-SOM]`, `[jobs-to-be-done]`, `[BANT]`, `[MEDDIC]`, `[MEDDPICC]`, `[sales-pipeline]`, `[A-B-test]`

These carry the strongest latent schemas. Apply them according to their actual scope rather than as decorative acronyms.

## Level B — Established Professional Practices

Examples: `[ideal-customer-profile]`, `[sales-cadence]`, `[account-based-marketing]`, `[campaign-brief]`, `[lead-scoring]`, `[sales-playbook]`

These have recognizable professional meaning but require the market, buyer, sales complexity, or organizational context to be named.

## Level C — Practitioner Constructs with Context-Dependent Topology

Examples: `[message-house]`, `[offer-ladder]`, `[risk-reversal]`, `[signal-based-selling]`

These remain useful terms, but their exact checklist varies. Pair them with a precise buyer, objective, environment, and completion test.

---

# IV. Class I — Market Analysis, Segmentation, and Selection

These tokens determine where the commercial effort should concentrate before messaging, channels, or outreach are chosen.

---

## `[market-analysis]`

**Taxon:** Market Selection → Market Evidence Synthesis  
**Commercial signature:** A bounded view of customers, demand, competitors, conditions, and opportunity is assembled before commercial choices are made.  
**Implicit checklist:** Market definition, customer structure, demand drivers, competitors, substitutes, pricing patterns, channels, barriers, trends, assumptions, and implications.  
**Description cues:** “Understand the market”; “figure out who buys this and what alternatives exist”; “assess the commercial landscape.”  
**Design levers:** Market boundary, evidence sources, time horizon, geography, buyer type, and decision to be supported.  
**Boundary:** Not [competitive-analysis]; competitors are one part of the wider market system.  
**Use when:** Use before selecting a target market, positioning an offer, or committing acquisition resources.  
**Checklist strength:** Level B  

---

## `[competitive-analysis]`

**Taxon:** Market Selection → Alternative and Rival Assessment  
**Commercial signature:** Direct competitors, indirect alternatives, substitutes, and the status quo are compared against buyer-relevant criteria.  
**Implicit checklist:** Competitor set, substitute set, target segments, offers, price, claims, proof, channels, strengths, weaknesses, switching barriers, and exploitable gaps.  
**Description cues:** “Who else does this?”; “what are buyers using instead?”; “show how we differ from agencies, freelancers, or doing nothing.”  
**Design levers:** Comparison criteria, evidence quality, competitor scope, buyer perspective, and treatment of the status quo.  
**Boundary:** Not [competitive-positioning]; analysis establishes evidence, while positioning chooses the intended market meaning.  
**Use when:** differentiation, pricing, sales objections, or category choice depends on the available alternatives.  
**Checklist strength:** Level B  

---

## `[market-segmentation]`

**Taxon:** Market Selection → Heterogeneous Market Partition  
**Commercial signature:** A broad market is divided into internally similar, commercially actionable groups that differ in needs, behavior, value, or response.  
**Implicit checklist:** Segmentation basis, variables, segment definitions, size, needs, economics, reachability, distinctiveness, stability, and actionability.  
**Description cues:** “Break the market into meaningful groups”; “these buyers are not all the same”; “find the segments worth treating differently.”  
**Design levers:** Unit of analysis, segmentation variables, granularity, data availability, and minimum actionability threshold.  
**Boundary:** Not [target-market]; segmentation creates the groups, targeting chooses among them.  
**Use when:** one generic audience would conceal materially different buying situations or acquisition economics.  
**Checklist strength:** Level A  

---

## `[needs-based-segmentation]`

**Taxon:** Market Segmentation → Need-State Partition  
**Commercial signature:** Customers are grouped by the outcome, problem, constraint, or buying need that drives demand rather than by identity alone.  
**Implicit checklist:** Need states, desired outcomes, urgency, current workaround, consequences, willingness to pay, shared buying criteria, and observable proxies.  
**Description cues:** “Group them by what they need done”; “the same company type buys for different reasons”; “segment by problem, not industry.”  
**Design levers:** Need granularity, latent versus expressed need, observable signals, overlap, and stability across contexts.  
**Boundary:** Not [firmographic-segmentation]; the grouping variable is the job or need, not organization attributes.  
**Use when:** buyer circumstances predict purchase better than company size, industry, or title.  
**Checklist strength:** Level B  

---

## `[firmographic-segmentation]`

**Taxon:** Market Segmentation → Organization-Attribute Partition  
**Commercial signature:** Business accounts are grouped by organizational attributes that affect fit, value, or sales treatment.  
**Implicit checklist:** Industry, size, revenue, geography, ownership, maturity, funding stage, technology, regulatory environment, procurement model, and growth profile.  
**Description cues:** “Target companies like this”; “split prospects by industry, headcount, funding, or maturity”; “which kinds of organizations fit?”  
**Design levers:** Attribute availability, thresholds, correlated variables, account-level versus site-level classification, and data freshness.  
**Boundary:** Not [ideal-customer-profile]; segmentation groups the market, while an ICP specifies the preferred combination of traits and conditions.  
**Use when:** B2B targeting, list construction, account scoring, or channel choice depends on company characteristics.  
**Checklist strength:** Level B  

---

## `[STP-framework]`

**Taxon:** Market Strategy → Segmentation–Targeting–Positioning Sequence  
**Aliases:** segmentation-targeting-positioning  
**Commercial signature:** The market is segmented, priority segments are selected, and a distinct position is chosen for each selected target.  
**Implicit checklist:** Segmentation basis, segment evaluation, target selection, target rationale, competitive frame, differentiation, value promise, and resulting message implications.  
**Description cues:** “Decide who to focus on and how to present the offer”; “go from broad market to target and positioning”; “apply STP.”  
**Design levers:** Segment attractiveness, strategic fit, resource concentration, number of targets, and whether positioning differs by segment.  
**Boundary:** Not [marketing-plan]; STP resolves whom to serve and how to be perceived, not the entire execution program.  
**Use when:** the task begins with an undefined market and must end with a focused audience and positioning choice.  
**Checklist strength:** Level A  

---

## `[target-market]`

**Taxon:** Market Selection → Chosen Customer Domain  
**Commercial signature:** A defined segment or set of segments is selected as the recipient of concentrated commercial effort.  
**Implicit checklist:** Selected segment, inclusion criteria, exclusion criteria, priority need, market accessibility, economic attractiveness, strategic fit, and rationale.  
**Description cues:** “Who should this be marketed to?”; “choose the market”; “which segment gets the budget and message?”  
**Design levers:** Breadth, concentration, reachable population, expected value, competitive intensity, and founder or delivery fit.  
**Boundary:** Not [target-audience]; a target market includes commercial and economic selection, not only communications recipients.  
**Use when:** the business must commit resources to a bounded market rather than speak to everyone who could theoretically buy.  
**Checklist strength:** Level B  

---

## `[beachhead-market]`

**Taxon:** Market Selection → Initial Dominant Niche  
**Commercial signature:** One narrowly bounded market is chosen as the first place to establish repeatable traction before expansion.  
**Implicit checklist:** Niche definition, urgent need, reachable buyers, whole-product requirements, reference value, competitive conditions, entry path, and adjacent expansion markets.  
**Description cues:** “Pick the first niche”; “where can we win earliest?”; “start narrow, prove it, then expand.”  
**Design levers:** Niche size, urgency, concentration, referenceability, sales-cycle length, delivery fit, and adjacency.  
**Boundary:** Not [target-market]; a beachhead is explicitly the first concentrated entry point in a broader expansion sequence.  
**Use when:** limited resources require one initial market whose success creates proof and access to adjacent markets.  
**Checklist strength:** Level A  

---

## `[market-opportunity-assessment]`

**Taxon:** Market Selection → Opportunity Attractiveness Decision  
**Commercial signature:** A commercial opportunity is evaluated for demand, economics, accessibility, competition, risk, and strategic fit.  
**Implicit checklist:** Problem prevalence, buyer urgency, addressable demand, willingness to pay, alternatives, entry barriers, acquisition feasibility, delivery capability, risks, and recommendation.  
**Description cues:** “Is this worth pursuing?”; “which opportunity is best?”; “assess whether this service has a viable market.”  
**Design levers:** Evidence threshold, scoring model, time horizon, option set, uncertainty, and go/no-go criteria.  
**Boundary:** Not [market-analysis]; the output is an attractiveness judgment and decision, not only a landscape description.  
**Use when:** Use before committing product, positioning, sales, or marketing resources to a proposed opportunity.  
**Checklist strength:** Level B  

---

## `[TAM-SAM-SOM]`

**Taxon:** Market Sizing → Layered Addressable-Market Model  
**Aliases:** total-addressable-market;serviceable-available-market;serviceable-obtainable-market  
**Commercial signature:** The total market, realistically serviceable portion, and obtainable near-term share are separated using explicit assumptions.  
**Implicit checklist:** Unit definition, buyer population, spending basis, total addressable market, serviceable available market, serviceable obtainable market, constraints, sources, and sensitivity.  
**Description cues:** “How big is the market?”; “separate theoretical demand from what this business can actually reach”; “TAM, SAM, SOM.”  
**Design levers:** Top-down versus bottom-up method, price basis, geography, capacity, channel reach, and adoption assumptions.  
**Boundary:** Not [market-opportunity-assessment]; sizing estimates scale, while opportunity assessment also judges attractiveness and fit.  
**Use when:** market scale must be quantified without laundering the total market into an obtainable revenue claim.  
**Checklist strength:** Level A  

# V. Class II — Customer, Account, and Buying Structure

These tokens identify which organizations and people matter, how they participate in purchase decisions, and how effort should be allocated among them.

---

## `[ideal-customer-profile]`

**Taxon:** Buyer Definition → Preferred Account Archetype  
**Aliases:** ICP  
**Commercial signature:** The organization-level conditions that predict exceptional fit, value, purchase likelihood, and successful delivery are specified.  
**Implicit checklist:** Firmographics, technographics, operating condition, priority problem, trigger, buying capacity, buying process, required capabilities, success conditions, observable signals, and disqualifiers.  
**Description cues:** “What kind of company should we pursue?”; “who is the best-fit client?”; “define the accounts that deserve effort.”  
**Design levers:** Fit versus intent, minimum and ideal thresholds, negative criteria, evidence sources, and whether the profile is segment-specific.  
**Boundary:** Not [buyer-persona]; the ICP describes the account or buying situation, not an individual person.  
**Use when:** Use to drive account selection, list building, qualification, channel choice, and message relevance in B2B selling.  
**Checklist strength:** Level B  

---

## `[buyer-persona]`

**Taxon:** Buyer Definition → Role-Based Buyer Model  
**Commercial signature:** A research-grounded representation of a buyer role captures goals, pressures, behaviors, objections, information needs, and decision influence.  
**Implicit checklist:** Role, responsibilities, success measures, goals, pains, triggers, decision criteria, objections, trusted sources, preferred channels, buying role, and language.  
**Description cues:** “Who is the person receiving this?”; “what does the founder, PI, counsel, or proposal lead care about?”; “build personas.”  
**Design levers:** Role versus industry specificity, evidence basis, buying-stage differences, behavioral detail, and avoidance of fictional biography.  
**Boundary:** Not [ideal-customer-profile]; a persona describes a person within an account, while an ICP defines the account worth pursuing.  
**Use when:** messaging, content, outreach, or sales conversations must differ by role.  
**Checklist strength:** Level B  

---

## `[buying-center]`

**Taxon:** Buyer Definition → Multi-Stakeholder Purchase System  
**Aliases:** buying-committee;buying-center;decision-making-unit;DMU  
**Commercial signature:** The people who initiate, influence, evaluate, approve, use, purchase, or block a B2B decision are mapped as one decision system.  
**Implicit checklist:** Stakeholders, roles, interests, authority, influence, information needs, relationships, approval sequence, conflict, and engagement plan.  
**Description cues:** “Who is involved besides the contact?”; “the user is not the buyer”; “map the buying committee or DMU.”  
**Design levers:** Formal versus informal power, role multiplicity, account size, consensus burden, and stage-specific participation.  
**Boundary:** Not [stakeholder-map]; the buying center is specifically the group participating in a purchase decision.  
**Use when:** a B2B sale can stall because different people evaluate technical, financial, legal, operational, or political consequences.  
**Checklist strength:** Level A  

---

## `[stakeholder-map]`

**Taxon:** Buyer Definition → Influence and Interest Map  
**Commercial signature:** Relevant people or groups are mapped by interest, influence, stance, relationship, and required engagement.  
**Implicit checklist:** Stakeholder identity, role, interests, influence, authority, current stance, dependencies, risks, message, owner, and next action.  
**Description cues:** “Who can help or block this?”; “map influence”; “show supporters, neutrals, and detractors.”  
**Design levers:** Mapping dimensions, account versus ecosystem scope, relationship evidence, change over time, and engagement ownership.  
**Boundary:** Not [buying-center]; stakeholder maps can include parties outside the formal purchase decision.  
**Use when:** commercial progress depends on understanding influence, alignment, resistance, or coalition formation.  
**Checklist strength:** Level B  

---

## `[target-account-list]`

**Taxon:** Buyer Definition → Named Account Selection  
**Aliases:** TAL  
**Commercial signature:** A finite, prioritized list of named organizations is selected from explicit ICP and campaign criteria.  
**Implicit checklist:** Account name, fit rationale, segment, tier, trigger, buying roles, contact coverage, evidence source, owner, status, and exclusion reason.  
**Description cues:** “Give me the companies to contact”; “build a named list”; “turn the ICP into actual accounts.”  
**Design levers:** List size, data quality, geography, trigger freshness, contactability, tiering, and enrichment depth.  
**Boundary:** Not [lead-list]; a target account list is account-centered, criteria-driven, and usually precedes contact-level prospecting.  
**Use when:** a B2B strategy must become an executable set of organizations rather than an abstract audience.  
**Checklist strength:** Level B  

---

## `[account-segmentation]`

**Taxon:** Buyer Definition → Account Portfolio Partition  
**Commercial signature:** Known or potential accounts are grouped for different coverage, messaging, service, or economic treatment.  
**Implicit checklist:** Segmentation variables, group definitions, account membership, commercial value, service need, buying complexity, coverage model, and movement rules.  
**Description cues:** “Treat these accounts differently”; “split the account base by value or need”; “define service bands.”  
**Design levers:** Current versus potential value, fit, intent, complexity, geography, strategic importance, and update cadence.  
**Boundary:** Not [market-segmentation]; account segmentation partitions a known or target account universe for execution.  
**Use when:** sales resources, messaging, or service levels should vary across accounts.  
**Checklist strength:** Level B  

---

## `[account-tiering]`

**Taxon:** Buyer Definition → Effort Allocation by Account Priority  
**Commercial signature:** Accounts are assigned to explicit tiers that govern research depth, personalization, channel mix, and seller attention.  
**Implicit checklist:** Tier criteria, score or rationale, expected value, coverage model, personalization standard, touch frequency, owner, and review cadence.  
**Description cues:** “Which accounts get high-touch treatment?”; “rank the list”; “decide where to spend founder time.”  
**Design levers:** Number of tiers, capacity per tier, fit versus intent weighting, override rules, and re-tiering frequency.  
**Boundary:** Not [lead-scoring]; account tiering allocates strategic effort, while lead scoring estimates individual or account readiness.  
**Use when:** the same outbound treatment across all accounts would waste scarce selling capacity.  
**Checklist strength:** Level B  

---

## `[buyer-journey]`

**Taxon:** Buyer Definition → Purchase-Decision Progression  
**Commercial signature:** The stages a buyer passes through from problem recognition to selection, commitment, and post-purchase evaluation are modeled from the buyer’s perspective.  
**Implicit checklist:** Stages, questions, jobs, emotions, information needs, decision criteria, stakeholders, barriers, touchpoints, and progression signals.  
**Description cues:** “What does the buyer need at each stage?”; “map how they go from unaware to hiring us”; “understand the purchase journey.”  
**Design levers:** Stage model, nonlinearity, buying committee differences, duration, content needs, and observable signals.  
**Boundary:** Not [sales-pipeline]; the buyer journey models the customer’s decision process, not the seller’s deal-management stages.  
**Use when:** Use to align messages, proof, content, and calls to action with the buyer’s actual decision work.  
**Checklist strength:** Level B  

---

## `[customer-journey-map]`

**Taxon:** Buyer Definition → End-to-End Experience Map  
**Commercial signature:** The customer’s interactions, goals, friction, emotions, and handoffs are mapped across the entire relationship.  
**Implicit checklist:** Phases, user goals, actions, touchpoints, channels, emotions, pain points, backstage processes, ownership, and improvement opportunities.  
**Description cues:** “Map every interaction with the site and service”; “where does the experience break?”; “show the path before and after purchase.”  
**Design levers:** Persona, scope, channels, granularity, emotional evidence, backstage visibility, and future-state design.  
**Boundary:** Not [buyer-journey]; a customer journey map usually extends beyond the purchase decision into delivery, support, and advocacy.  
**Use when:** conversion depends on the coherence of multiple touchpoints rather than one campaign or sales conversation.  
**Checklist strength:** Level B  

---

## `[negative-buyer-persona]`

**Taxon:** Buyer Definition → Explicit Non-Target Profile  
**Commercial signature:** A recurring type of person, account, or inquiry is documented as costly, unsuitable, low-probability, or incompatible.  
**Implicit checklist:** Disqualifying traits, misleading positive signals, common requests, cost-to-serve, failure history, exclusion rationale, and respectful routing.  
**Description cues:** “Who should we not target?”; “which leads consume time but never fit?”; “define bad-fit inquiries.”  
**Design levers:** Hard versus soft exclusion, legal fairness, future-fit conditions, routing alternatives, and false-negative risk.  
**Boundary:** Not [ideal-customer-profile]; it describes systematic non-fit rather than preferred fit.  
**Use when:** Use to improve targeting, qualification, ad exclusions, intake design, and seller capacity.  
**Checklist strength:** Level B  

# VI. Class III — Need, Job, Trigger, Intent, and Decision

These tokens identify why a purchase becomes relevant, what event creates urgency, and which criteria or objections govern the decision.

---

## `[voice-of-customer]`

**Taxon:** Need Discovery → Customer-Language Evidence System  
**Aliases:** VoC  
**Commercial signature:** Customer language, perceptions, needs, objections, and decision logic are collected and synthesized from direct evidence.  
**Implicit checklist:** Research questions, source set, interviews or records, verbatim language, themes, frequency, segment differences, contradictions, implications, and source traceability.  
**Description cues:** “Use the words customers actually use”; “find what buyers say in interviews, calls, reviews, or emails”; “conduct VoC research.”  
**Design levers:** Sample, method, recency, qualitative versus quantitative evidence, coding approach, and separation of quote from interpretation.  
**Boundary:** Not [buyer-persona]; Voice of Customer is an evidence program that can inform personas, positioning, offers, and messaging.  
**Use when:** commercial language or assumptions must be grounded in buyer evidence rather than internal preference.  
**Checklist strength:** Level A  

---

## `[jobs-to-be-done]`

**Taxon:** Need Discovery → Progress-Oriented Demand Model  
**Aliases:** JTBD  
**Commercial signature:** Demand is framed as the progress a customer hires a product or service to make in a specific circumstance.  
**Implicit checklist:** Situation, desired progress, functional job, emotional job, social job, current workaround, forces of progress, anxieties, habits, and success outcome.  
**Description cues:** “What are they really hiring this for?”; “what progress are they trying to make?”; “describe the job, not the demographic.”  
**Design levers:** Job granularity, circumstance specificity, competing solutions, switching forces, and distinction between task and desired progress.  
**Boundary:** Not [use-case]; a use case describes interaction or application, while JTBD explains the progress that motivates choice.  
**Use when:** surface requests obscure the deeper outcome that drives purchase and switching behavior.  
**Checklist strength:** Level A  

---

## `[customer-needs-analysis]`

**Taxon:** Need Discovery → Structured Need Prioritization  
**Commercial signature:** Customer problems, desired outcomes, constraints, and unmet needs are identified, validated, and prioritized.  
**Implicit checklist:** Customer groups, needs, evidence, prevalence, importance, satisfaction with alternatives, urgency, economic consequence, and priority ranking.  
**Description cues:** “What do customers need most?”; “identify unmet needs”; “rank the problems worth solving.”  
**Design levers:** Research method, stated versus latent need, importance scale, segment differences, and action threshold.  
**Boundary:** Not [pain-point-analysis]; needs analysis includes desired outcomes and constraints, not only negative experiences.  
**Use when:** Use before designing an offer, message, content plan, or market entry around presumed demand.  
**Checklist strength:** Level B  

---

## `[pain-point-analysis]`

**Taxon:** Need Discovery → Cost and Friction Diagnosis  
**Commercial signature:** Specific frustrations, risks, delays, losses, and failure consequences in the current state are documented and prioritized.  
**Implicit checklist:** Pain description, affected role, trigger, frequency, severity, consequence, current workaround, root cause, evidence, and commercial relevance.  
**Description cues:** “What hurts enough to pay for?”; “where is the current process failing?”; “identify the buyer’s pains.”  
**Design levers:** Severity, frequency, urgency, quantification, emotional versus operational pain, and avoidability.  
**Boundary:** Not [customer-needs-analysis]; pain-point analysis concentrates on negative consequences rather than the full need state.  
**Use when:** outreach or positioning must connect the offer to a concrete, consequential problem.  
**Checklist strength:** Level B  

---

## `[use-case]`

**Taxon:** Need Discovery → Contextual Application Definition  
**Commercial signature:** A specific actor uses the offering in a defined situation to achieve an observable outcome.  
**Implicit checklist:** Actor, context, trigger, preconditions, goal, workflow, inputs, output, success criteria, exceptions, and value.  
**Description cues:** “How exactly would this service be used?”; “give concrete situations”; “map use cases by buyer and deadline.”  
**Design levers:** Breadth, actor specificity, primary versus edge case, current workaround, and evidence of occurrence.  
**Boundary:** Not [jobs-to-be-done]; a use case describes application mechanics, not the deeper progress that creates demand.  
**Use when:** Use to translate an abstract capability into specific commercial applications and proof requirements.  
**Checklist strength:** Level B  

---

## `[sales-trigger]`

**Taxon:** Need Discovery → Event-Created Purchase Relevance  
**Aliases:** trigger-event;sales-trigger-event  
**Commercial signature:** An observable event or change is identified that raises urgency, fit, or probability of purchase.  
**Implicit checklist:** Trigger event, affected account, likely consequence, time window, relevant buyer, evidence source, offer relevance, outreach angle, and expiration.  
**Description cues:** “Contact them when something happens”; “find deadline-driven buyers”; “look for funding, filing, launch, hiring, rejection, or regulatory events.”  
**Design levers:** Signal reliability, freshness, causal relevance, lead time, public observability, and false positives.  
**Boundary:** Not [buying-signal]; a sales trigger is an external or internal event that creates need, while a buying signal indicates active interest or evaluation.  
**Use when:** timing determines whether outbound contact is relevant rather than intrusive.  
**Checklist strength:** Level B  

---

## `[intent-data]`

**Taxon:** Need Discovery → Observable Research-Behavior Evidence  
**Commercial signature:** Behavioral data indicating active research or interest in a topic, category, product, or vendor is collected and interpreted.  
**Implicit checklist:** Intent source, topic, account or person resolution, activity level, baseline, surge, recency, confidence, privacy basis, and action rule.  
**Description cues:** “Find companies researching this”; “use topic surges or site behavior”; “detect active interest.”  
**Design levers:** First-party versus third-party data, identity resolution, recency, noise, account aggregation, and privacy constraints.  
**Boundary:** Not [buying-signal]; intent data is a data category, while a buying signal is an interpreted indicator that can include non-digital events.  
**Use when:** prioritization or outreach timing should respond to observed research behavior.  
**Checklist strength:** Level B  

---

## `[buying-signal]`

**Taxon:** Need Discovery → Purchase-Readiness Indicator  
**Commercial signature:** A behavior, statement, event, or pattern is interpreted as evidence that a buyer is moving toward evaluation or purchase.  
**Implicit checklist:** Signal definition, source, stage implication, confidence, account context, buyer role, recommended response, decay window, and false-positive conditions.  
**Description cues:** “How do we know they are in market?”; “what behavior means they are evaluating?”; “respond to signs of purchase intent.”  
**Design levers:** Signal strength, combination rules, stage mapping, source reliability, recency, and response timing.  
**Boundary:** Not [sales-trigger]; a buying signal evidences buyer activity or readiness, while a trigger can create need before evaluation begins.  
**Use when:** Use to prioritize leads, route follow-up, personalize contact, or advance lifecycle stage.  
**Checklist strength:** Level B  

---

## `[decision-criteria]`

**Taxon:** Need Discovery → Buyer Evaluation Standard  
**Commercial signature:** The explicit and implicit standards by which buyers compare options and justify a decision are documented.  
**Implicit checklist:** Criterion, stakeholder owner, importance, threshold, evidence required, competitor performance, tradeoffs, and influence on final choice.  
**Description cues:** “What will they judge us on?”; “what must the service prove?”; “map technical, financial, timing, and trust criteria.”  
**Design levers:** Stated versus actual criteria, stakeholder conflict, weighting, mandatory thresholds, and change over time.  
**Boundary:** Not [value-proposition]; decision criteria belong to the buyer’s evaluation system, while a value proposition is the seller’s promised value.  
**Use when:** messaging, proof, qualification, or proposal design must align with how the purchase will actually be decided.  
**Checklist strength:** Level B  

---

## `[objection-analysis]`

**Taxon:** Need Discovery → Purchase Resistance Diagnosis  
**Commercial signature:** Recurring reasons for delay, rejection, skepticism, or inaction are categorized and traced to underlying concerns.  
**Implicit checklist:** Objection, buyer role, stage, stated language, underlying concern, evidence, frequency, severity, valid versus mistaken basis, response, and prevention.  
**Description cues:** “Why do prospects say no?”; “catalog objections”; “separate price resistance from trust, timing, authority, or fit.”  
**Design levers:** Source data, objection taxonomy, root cause, stage, segment, preventability, and evidence required.  
**Boundary:** Not [objection-handling-guide]; analysis diagnoses patterns, while the guide tells sellers how to respond.  
**Use when:** outreach, positioning, offer design, or sales conversations repeatedly fail at recognizable points.  
**Checklist strength:** Level B  

# VII. Class IV — Positioning, Value, and Message Architecture

These tokens determine what the offering should mean to a selected buyer and how that meaning is translated into consistent commercial language.

---

## `[positioning]`

**Taxon:** Market Meaning → Intended Comparative Perception  
**Commercial signature:** A deliberate place is chosen for the offering in the target buyer’s mind relative to alternatives and the status quo.  
**Implicit checklist:** Target customer, category or frame of reference, relevant problem, alternatives, unique attributes, differentiated value, proof, and desired perception.  
**Description cues:** “What should buyers understand us to be?”; “how should this be perceived relative to agencies, freelancers, or software?”; “position the offer.”  
**Design levers:** Target segment, competitive frame, category choice, differentiation, credibility, and degree of contrast.  
**Boundary:** Not [messaging-framework]; positioning is the strategic meaning to establish, while messaging is the language system used to communicate it.  
**Use when:** the offer is credible but buyers do not immediately understand what it is, who it is for, or why it is different.  
**Checklist strength:** Level A  

---

## `[positioning-statement]`

**Taxon:** Market Meaning → Internal Positioning Contract  
**Commercial signature:** A concise internal statement records the target, need, category, differentiated benefit, and basis of superiority.  
**Implicit checklist:** Target customer, need or opportunity, product or service name, category, primary benefit, relevant alternative, differentiation, and reason to believe.  
**Description cues:** “Write the internal sentence that defines who this is for and why it wins”; “use the For/Who/Our/Unlike template”; “create a positioning statement.”  
**Design levers:** Template, specificity, number of targets, primary versus secondary benefit, and whether the statement is internal or customer-facing.  
**Boundary:** Not [tagline]; a positioning statement guides strategy and message development rather than serving as finished promotional copy.  
**Use when:** Use to lock the commercial interpretation before producing pages, campaigns, sales collateral, or outreach.  
**Checklist strength:** Level A  

---

## `[competitive-positioning]`

**Taxon:** Market Meaning → Deliberate Contrast with Alternatives  
**Commercial signature:** The offer is positioned against named competitors, substitutes, or the status quo using buyer-relevant differences.  
**Implicit checklist:** Competitive set, buyer criteria, points of parity, points of difference, vulnerabilities, switching costs, comparative proof, and claim boundaries.  
**Description cues:** “Explain why this instead of an agency, freelancer, in-house hire, or AI tool”; “position against alternatives”; “create competitive differentiation.”  
**Design levers:** Comparison frame, aggressiveness, evidence, parity requirements, objection risk, and legal claim limits.  
**Boundary:** Not [competitive-analysis]; analysis describes the field, while competitive positioning chooses the contrast to communicate.  
**Use when:** buyers evaluate the offer through an existing category or familiar alternative.  
**Checklist strength:** Level B  

---

## `[category-positioning]`

**Taxon:** Market Meaning → Category Frame Selection or Creation  
**Commercial signature:** The offering is assigned to, differentiated within, or used to redefine a market category so buyers know how to interpret it.  
**Implicit checklist:** Existing category, buyer expectations, category problem, new or chosen frame, category attributes, alternatives, narrative, proof, and adoption cost.  
**Description cues:** “What kind of company is this?”; “should this be technical writing, independent review, consulting, or something new?”; “define the category.”  
**Design levers:** Existing demand versus education burden, category credibility, search behavior, competitor set, and buyer language.  
**Boundary:** Not [competitive-positioning]; category positioning chooses the frame of comparison before choosing the winner within it.  
**Use when:** buyers misunderstand the offer because the default category invokes the wrong expectations or alternatives.  
**Checklist strength:** Level B  

---

## `[value-proposition]`

**Taxon:** Market Meaning → Buyer-Specific Value Promise  
**Commercial signature:** A concise promise explains the relevant outcome, why it matters, and why the selected buyer should choose this offering.  
**Implicit checklist:** Target customer, problem or job, offered outcome, benefit, differentiator, evidence, tradeoff, and action.  
**Description cues:** “Why should this buyer choose us?”; “state the value in one clear proposition”; “connect service to outcome.”  
**Design levers:** Functional, economic, emotional, and social value; specificity; quantification; credibility; and segment variation.  
**Boundary:** Not [unique-selling-proposition]; a value proposition can contain several dimensions of value, while a USP isolates one distinctive selling claim.  
**Use when:** an offer’s capabilities are clear but the buyer-facing reason to act remains diffuse.  
**Checklist strength:** Level A  

---

## `[unique-selling-proposition]`

**Taxon:** Market Meaning → Singular Differentiating Sales Claim  
**Aliases:** USP  
**Commercial signature:** One defensible, meaningful, and memorable reason to choose the offer over alternatives is isolated for promotion.  
**Implicit checklist:** Target, unique claim, buyer benefit, competitor contrast, evidence, claim scope, and repetition rule.  
**Description cues:** “What is the one thing only this offer can credibly own?”; “find the USP”; “make the differentiator explicit.”  
**Design levers:** Uniqueness, relevance, defensibility, simplicity, proof, and risk of becoming a slogan without substance.  
**Boundary:** Not [value-proposition]; the USP emphasizes one differentiator, while the value proposition explains the broader value exchange.  
**Use when:** marketing requires a single repeated hook that can survive comparison and verification.  
**Checklist strength:** Level A  

---

## `[messaging-framework]`

**Taxon:** Message Architecture → Reusable Buyer Communication System  
**Commercial signature:** A structured set of audience-specific messages translates positioning into repeatable claims, benefits, proof, and responses.  
**Implicit checklist:** Audience, objective, primary message, supporting messages, benefits, proof points, reasons to believe, objections, tone, prohibited claims, and channel adaptations.  
**Description cues:** “Make every page and outreach message say the same core thing”; “create message architecture”; “build a messaging framework.”  
**Design levers:** Audience layers, message priority, channel length, evidence density, localization, and governance.  
**Boundary:** Not [positioning]; messaging operationalizes the chosen position in language across contexts.  
**Use when:** Use before creating site copy, ads, cold outreach, sales decks, or content that must remain commercially coherent.  
**Checklist strength:** Level B  

---

## `[messaging-hierarchy]`

**Taxon:** Message Architecture → Ordered Claim Priority  
**Commercial signature:** Commercial messages are ranked from the primary promise through supporting benefits, evidence, and detail so communication remains coherent at different lengths.  
**Implicit checklist:** Master message, audience message, supporting pillars, proof, feature detail, objections, and truncation rules.  
**Description cues:** “What must be said first?”; “organize headline, subhead, proof, and detail”; “prioritize the message stack.”  
**Design levers:** Number of levels, channel constraints, buyer stage, information density, and whether priorities vary by persona.  
**Boundary:** Not [message-house]; a hierarchy defines order and dependency, while a message house organizes a central message and supporting pillars.  
**Use when:** communication becomes a flat pile of equally weighted claims or changes meaning when shortened.  
**Checklist strength:** Level B  

---

## `[message-house]`

**Taxon:** Message Architecture → Central Promise with Supporting Pillars  
**Commercial signature:** One overarching message is supported by a small set of strategic pillars, each backed by evidence.  
**Implicit checklist:** Roof or master message, supporting pillars, proof points, audience adaptations, and claim boundaries.  
**Description cues:** “Build one central message with three supporting reasons”; “organize our narrative like a house”; “make a message house.”  
**Design levers:** Number of pillars, evidence allocation, audience variations, visual representation, and whether the roof is internal or customer-facing.  
**Boundary:** Not [messaging-hierarchy]; a message house emphasizes structural support, not necessarily sequential communication order.  
**Use when:** multiple teams or assets need one compact, inspectable source of message consistency.  
**Checklist strength:** Level C  

---

## `[proof-points]`

**Taxon:** Message Architecture → Evidence Supporting Commercial Claims  
**Commercial signature:** Specific facts, demonstrations, examples, credentials, or artifacts are mapped to the claims they substantiate.  
**Implicit checklist:** Claim, proof item, source, relevance, recency, strength, audience, permitted wording, and remaining gap.  
**Description cues:** “What evidence makes this believable?”; “map every promise to proof”; “find trust signals for the site and outreach.”  
**Design levers:** Evidence type, independence, specificity, comparability, confidentiality, recency, and claim strength.  
**Boundary:** Not [reason-to-believe]; proof points are the actual evidence units, while reasons to believe can include broader credibility mechanisms.  
**Use when:** a technically strong offer is not converting because claims are unsupported or trust depends on inference.  
**Checklist strength:** Level B  

---

## `[reason-to-believe]`

**Taxon:** Message Architecture → Credibility Mechanism  
**Aliases:** RTB;reasons-to-believe  
**Commercial signature:** The buyer is given a coherent reason that the promised value is credible, achievable, and attributable to the seller.  
**Implicit checklist:** Promise, mechanism, expertise, process, evidence, credentials, safeguards, examples, and limitations.  
**Description cues:** “Why should anyone believe we can do this?”; “explain the mechanism behind the promise”; “add RTBs.”  
**Design levers:** Mechanism versus reputation, evidence strength, process transparency, independent validation, and risk reduction.  
**Boundary:** Not [proof-points]; a reason to believe can be a mechanism or capability explanation supported by multiple proof points.  
**Use when:** the value proposition is attractive but the buyer lacks a credible causal path from seller to outcome.  
**Checklist strength:** Level B  

# VIII. Class V — Offer, Packaging, Pricing, and Proof

These tokens turn a capability into a buyable offer with bounded scope, price logic, credibility, and risk allocation.

---

## `[service-packaging]`

**Taxon:** Offer Architecture → Bounded Service Configuration  
**Commercial signature:** A service is organized into a clearly understood package with defined scope, deliverables, process, timeline, inputs, price logic, and exclusions.  
**Implicit checklist:** Target problem, package name, included work, deliverables, client inputs, process, turnaround, revision policy, exclusions, price, acceptance, and next step.  
**Description cues:** “Turn this capability into something people can buy”; “define exactly what is included”; “package the technical writing service.”  
**Design levers:** Standardization, customization boundary, scope risk, delivery capacity, price transparency, and buyer comprehension.  
**Boundary:** Not [productized-service]; packaging can still permit custom scoping, while productization makes delivery and purchase substantially standardized.  
**Use when:** buyers cannot determine what they receive, how long it takes, or whether an inquiry is required.  
**Checklist strength:** Level B  

---

## `[productized-service]`

**Taxon:** Offer Architecture → Standardized Repeatable Service Product  
**Commercial signature:** A service is sold through a repeatable scope, process, deliverable, price, and purchase path rather than open-ended custom consulting.  
**Implicit checklist:** Recurring problem, standardized deliverable, eligibility, fixed or bounded price, turnaround, intake, workflow, quality standard, exclusions, revision policy, and fulfillment capacity.  
**Description cues:** “Sell expertise like a product”; “fixed scope, fixed price, repeatable delivery”; “make this no-call purchase possible.”  
**Design levers:** Degree of standardization, eligibility gates, automation, customization limits, capacity, margin, and exception handling.  
**Boundary:** Not [service-packaging]; every productized service is packaged, but not every packaged service has a standardized transaction and fulfillment model.  
**Use when:** a repeatable technical service should convert faster, require less sales labor, and produce predictable delivery economics.  
**Checklist strength:** Level B  

---

## `[service-portfolio]`

**Taxon:** Offer Architecture → Coherent Set of Commercial Services  
**Commercial signature:** Multiple services are organized by customer problem, value, relationship, delivery model, and strategic role.  
**Implicit checklist:** Service inventory, target customer, problem solved, deliverables, price model, margins, dependencies, lifecycle, cross-sell path, overlap, and retirement criteria.  
**Description cues:** “How should all these services fit together?”; “organize the consulting offers”; “rationalize the service menu.”  
**Design levers:** Breadth, overlap, entry offers, flagship offers, capacity, strategic fit, and buyer navigation.  
**Boundary:** Not [offer-ladder]; a portfolio describes the complete set, while a ladder deliberately sequences offers by commitment or value.  
**Use when:** a site or sales process presents many capabilities without a clear commercial architecture.  
**Checklist strength:** Level B  

---

## `[offer-ladder]`

**Taxon:** Offer Architecture → Progressive Commitment Sequence  
**Aliases:** value-ladder  
**Commercial signature:** Offers are arranged from low-friction entry through higher-value engagements so each purchase creates a logical next step.  
**Implicit checklist:** Audience, entry offer, core offer, premium offer, qualification thresholds, value increase, price increase, handoff, expansion trigger, and exit path.  
**Description cues:** “What should they buy first?”; “create a path from small review to full engagement”; “build an offer ladder.”  
**Design levers:** Number of levels, price jumps, proof transfer, service dependencies, margin, and whether movement is buyer-led or seller-led.  
**Boundary:** Not [service-portfolio]; the ladder is an intentional progression, not merely a catalog of services.  
**Use when:** the main offer requires more trust or commitment than cold prospects will initially grant.  
**Checklist strength:** Level C  

---

## `[pricing-strategy]`

**Taxon:** Offer Architecture → Price Logic and Market Position  
**Commercial signature:** The method for setting, presenting, and changing price is aligned with value, cost, demand, competition, positioning, and commercial objectives.  
**Implicit checklist:** Pricing objective, customer segments, willingness to pay, costs, alternatives, value metric, price model, discount policy, fences, tests, and governance.  
**Description cues:** “What should we charge and why?”; “choose fixed fee, retainer, hourly, or value pricing”; “design pricing.”  
**Design levers:** Price metric, package structure, transparency, discounting, anchoring, capacity, margin, and buyer risk.  
**Boundary:** Not [price]; a pricing strategy defines the system and rationale, not one numeric amount.  
**Use when:** price must support positioning, profitability, conversion, and repeatability simultaneously.  
**Checklist strength:** Level A  

---

## `[value-based-pricing]`

**Taxon:** Offer Architecture → Price Anchored to Customer Value  
**Commercial signature:** Price is set primarily from the economic or strategic value created for the customer rather than seller effort or cost.  
**Implicit checklist:** Target segment, value drivers, quantified benefit, alternatives, willingness to pay, risk, value metric, price capture, evidence, and negotiation boundaries.  
**Description cues:** “Price according to what the outcome is worth”; “do not bill by hours”; “tie price to avoided loss or gained value.”  
**Design levers:** Value quantification, segment variance, confidence, attribution, risk sharing, and ethical claim limits.  
**Boundary:** Not [cost-plus-pricing]; customer value rather than seller cost is the principal anchor.  
**Use when:** the service protects or creates value far greater than the labor required and that value can be credibly estimated.  
**Checklist strength:** Level A  

---

## `[tiered-pricing]`

**Taxon:** Offer Architecture → Structured Multi-Level Price Choice  
**Commercial signature:** Several predefined offer levels provide increasing scope, value, access, speed, or service at distinct prices.  
**Implicit checklist:** Tier names, target buyer, included features or deliverables, limits, differentiation, price, upgrade logic, recommended tier, and comparison rules.  
**Description cues:** “Create good, better, best”; “offer several service levels”; “let buyers self-select by need and budget.”  
**Design levers:** Number of tiers, feature fences, anchoring, decoy risk, cannibalization, and operational complexity.  
**Boundary:** Not [bundling]; tiering creates levels of one offer family, while bundling combines distinct products or services.  
**Use when:** buyer needs vary predictably and a single offer creates either over-service or under-service.  
**Checklist strength:** Level B  

---

## `[bundling]`

**Taxon:** Offer Architecture → Combined Offer Package  
**Commercial signature:** Two or more distinct products or services are sold together under one package and price structure.  
**Implicit checklist:** Bundle components, target need, standalone availability, bundle price, savings or convenience, dependency, delivery sequence, and margin.  
**Description cues:** “Combine the review and deck”; “package several deliverables together”; “sell a bundle.”  
**Design levers:** Pure versus mixed bundling, perceived coherence, discount depth, cross-subsidy, uptake, and fulfillment complexity.  
**Boundary:** Not [tiered-pricing]; bundling combines separate items, while tiers vary the level of an offer.  
**Use when:** combined components solve one larger job, simplify purchase, or increase total value without confusing scope.  
**Checklist strength:** Level A  

---

## `[risk-reversal]`

**Taxon:** Offer Architecture → Buyer Downside Reduction  
**Commercial signature:** Commercial terms, process, proof, or guarantees reduce the buyer’s perceived downside of trying the offer.  
**Implicit checklist:** Perceived risk, buyer consequence, reversal mechanism, eligibility, limits, seller exposure, abuse controls, claim wording, and operational fulfillment.  
**Description cues:** “Make it safer to say yes”; “reduce perceived risk”; “use a guarantee, pilot, milestone, sample, or conditional acceptance.”  
**Design levers:** Guarantee type, scope, proof threshold, refund or remediation, reputation risk, adverse selection, and enforceability.  
**Boundary:** Not [discount]; risk reversal changes downside allocation rather than merely lowering price.  
**Use when:** buyers understand the value but hesitate because provider quality, fit, or outcome remains uncertain.  
**Checklist strength:** Level C  

---

## `[capabilities-statement]`

**Taxon:** Proof Architecture → Concise Organizational Qualification  
**Commercial signature:** A compact document presents core capabilities, differentiators, relevant experience, credentials, and contact or procurement information.  
**Implicit checklist:** Organization identity, core competencies, differentiators, past performance or representative work, credentials, facilities or methods, classifications or identifiers, and contact path.  
**Description cues:** “Show that this firm can do the work”; “make a one-page capabilities statement”; “prepare procurement-facing credentials.”  
**Design levers:** Audience, page limit, public versus confidential evidence, procurement context, and relevance of past performance.  
**Boundary:** Not [sales-one-pager]; a capabilities statement emphasizes organizational qualification, often for institutional or government buyers.  
**Use when:** outreach or procurement requires a fast, formal credibility artifact rather than persuasive web copy.  
**Checklist strength:** Level B  

---

## `[statement-of-qualifications]`

**Taxon:** Proof Architecture → Evidence of Provider Fitness  
**Aliases:** SOQ  
**Commercial signature:** A provider’s qualifications are organized against the experience, personnel, methods, and criteria relevant to a prospective engagement.  
**Implicit checklist:** Understanding of need, firm qualifications, key personnel, relevant experience, methods, references, capacity, compliance, and differentiators.  
**Description cues:** “Prove we are qualified before a proposal”; “respond to an RFQ for qualifications”; “assemble an SOQ.”  
**Design levers:** Solicitation criteria, page limits, scoring, team composition, evidence, references, and jurisdictional requirements.  
**Boundary:** Not [proposal]; an SOQ establishes capability and fitness, while a proposal also recommends scope, approach, price, and terms.  
**Use when:** selection begins with credentials or shortlisting before detailed solution and price evaluation.  
**Checklist strength:** Level A  

# IX. Class VI — Go-to-Market Models and Sales Motions

These tokens define the overarching mechanism by which the organization creates demand, reaches buyers, conducts the sale, and expands accounts.

---

## `[go-to-market-strategy]`

**Taxon:** Commercial Model → Coordinated Market Acquisition System  
**Aliases:** GTM;go-to-market plan  
**Commercial signature:** A cross-functional plan defines target market, positioning, offer, route to market, sales motion, launch or entry sequence, economics, and measurement.  
**Implicit checklist:** Market, ICP, buyer, problem, positioning, offer, pricing, channel, sales motion, demand plan, enablement, operations, metrics, risks, and milestones.  
**Description cues:** “How do we take this to market?”; “outline the full sales and marketing approach”; “create the GTM.”  
**Design levers:** Entry scope, target sequence, channel economics, seller capacity, launch versus ongoing motion, and feedback loops.  
**Boundary:** Not [marketing-plan]; GTM integrates market, product or service, pricing, channels, sales, delivery, and commercial operations.  
**Use when:** the task spans from market choice through repeatable acquisition and cannot be solved by isolated promotion tactics.  
**Checklist strength:** Level B  

---

## `[market-entry-strategy]`

**Taxon:** Commercial Model → Entry into a New Market  
**Commercial signature:** A plan defines how an offering enters a new geography, segment, category, or channel while managing barriers and uncertainty.  
**Implicit checklist:** Target market, entry objective, local demand, competition, barriers, entry mode, adaptation, partners, pricing, compliance, investment, milestones, and exit criteria.  
**Description cues:** “Enter this vertical or geography”; “how do we break into SBIR, medtech, or patent counsel?”; “plan market entry.”  
**Design levers:** Build, buy, partner, direct versus indirect entry, localization, proof requirements, regulatory burden, and staged commitment.  
**Boundary:** Not [go-to-market-strategy]; market entry focuses on crossing into a new market, while GTM governs the broader commercial system.  
**Use when:** the offer already exists but must establish access, credibility, and distribution in a new domain.  
**Checklist strength:** Level A  

---

## `[sales-motion]`

**Taxon:** Commercial Model → Repeatable Path from Prospect to Purchase  
**Commercial signature:** The characteristic way the offering is sold is defined by buyer, deal size, sales cycle, interaction model, and required seller work.  
**Implicit checklist:** Target buyer, trigger, lead source, seller role, buying process, sales stages, proof, qualification, transaction, cycle, economics, and handoffs.  
**Description cues:** “How exactly is this sold?”; “self-serve, founder-led, inside sales, field sales, channel, or enterprise?”; “choose the sales motion.”  
**Design levers:** Deal complexity, ACV, buyer count, proof burden, transaction friction, seller capacity, and automation.  
**Boundary:** Not [sales-process]; the sales motion is the overall commercial pattern, while the process specifies operational stages and activities.  
**Use when:** channel or outreach recommendations must fit the economics and complexity of the actual sale.  
**Checklist strength:** Level B  

---

## `[direct-sales]`

**Taxon:** Commercial Model → Seller-to-Customer Transaction  
**Commercial signature:** The provider’s own sales function identifies, engages, persuades, and closes customers without an intermediary owning the relationship.  
**Implicit checklist:** Target accounts, seller roles, prospecting source, sales process, coverage model, enablement, CRM, compensation or capacity, and account ownership.  
**Description cues:** “Sell directly to clients”; “no distributor or marketplace”; “founder reaches buyers and closes them.”  
**Design levers:** Inside versus field sales, inbound versus outbound sourcing, geography, account ownership, capacity, and cost of sale.  
**Boundary:** Not [outbound-sales]; direct sales can be sourced through inbound, referrals, partners, or outbound.  
**Use when:** the seller needs control over the buyer relationship, complex discovery, or custom commercial terms.  
**Checklist strength:** Level A  

---

## `[sales-led-growth]`

**Taxon:** Commercial Model → Human-Seller-Led Acquisition and Expansion  
**Aliases:** SLG  
**Commercial signature:** Revenue growth is driven principally through salespeople identifying, qualifying, guiding, and closing buyers.  
**Implicit checklist:** ICP, lead sources, sales capacity, qualification, process, enablement, pipeline model, conversion assumptions, onboarding handoff, and expansion.  
**Description cues:** “This requires a conversation and trust”; “use founder-led or consultative sales”; “sales should drive growth.”  
**Design levers:** Deal value, complexity, cycle length, buyer risk, proof burden, rep productivity, and acquisition cost.  
**Boundary:** Not [product-led-growth]; the human sales process is the primary conversion engine rather than product usage.  
**Use when:** Use for complex, high-trust, high-value, or low-volume services where self-service conversion cannot carry the decision.  
**Checklist strength:** Level B  

---

## `[consultative-selling]`

**Taxon:** Sales Method → Diagnosis Before Recommendation  
**Commercial signature:** The seller acts as an advisor who investigates the buyer’s situation, reframes needs, and recommends an appropriate solution rather than leading with a fixed pitch.  
**Implicit checklist:** Research, discovery, goals, problems, consequences, stakeholders, criteria, diagnosis, recommendation, evidence, and next step.  
**Description cues:** “Understand the problem before selling”; “sell expertise”; “conduct a diagnostic conversation.”  
**Design levers:** Question depth, domain expertise, challenger versus neutral posture, qualification, trust, and recommendation specificity.  
**Boundary:** Not [solution-selling]; consultative selling describes the relationship and diagnostic posture, while solution selling centers the proposed solution to a recognized problem.  
**Use when:** buyer needs are complex, poorly framed, or require expert judgment before scope can be defined.  
**Checklist strength:** Level A  

---

## `[solution-selling]`

**Taxon:** Sales Method → Problem-to-Solution Commercial Process  
**Commercial signature:** The seller identifies a consequential business problem and aligns a tailored solution with required outcomes, stakeholders, and value.  
**Implicit checklist:** Problem, impact, cause, desired state, solution fit, stakeholders, decision process, value, proof, objections, and implementation.  
**Description cues:** “Sell the resolution, not the deliverable”; “tie technical writing to approval, funding, or diligence outcomes”; “use solution selling.”  
**Design levers:** Problem awareness, customization, outcome quantification, proof, implementation burden, and competitive differentiation.  
**Boundary:** Not [product-selling]; the sale is organized around resolving the buyer’s problem rather than enumerating product features.  
**Use when:** the same service must be framed differently according to the buyer’s problem and desired outcome.  
**Checklist strength:** Level A  

---

## `[account-based-marketing]`

**Taxon:** Commercial Model → Coordinated High-Value Account Marketing  
**Aliases:** ABM  
**Commercial signature:** Marketing and sales coordinate personalized engagement around a defined set of high-value accounts and their buying groups.  
**Implicit checklist:** ICP, target account list, account tiers, buying center, account insight, personalized value proposition, coordinated plays, channels, engagement metrics, and pipeline outcomes.  
**Description cues:** “Treat each target company as a market”; “coordinate marketing and sales around named accounts”; “run ABM.”  
**Design levers:** One-to-one, one-to-few, or one-to-many scale; account selection; personalization depth; orchestration; and measurement.  
**Boundary:** Not [account-based-prospecting]; ABM coordinates broader account engagement, content, advertising, and sales, not only outbound contact.  
**Use when:** a small number of accounts justify high research and personalization because potential value exceeds acquisition cost.  
**Checklist strength:** Level B  

---

## `[inbound-marketing]`

**Taxon:** Commercial Model → Buyer-Initiated Demand Acquisition  
**Commercial signature:** Useful content, search visibility, offers, and conversion paths attract buyers who then identify themselves through engagement.  
**Implicit checklist:** Audience, search or content demand, content strategy, distribution, lead capture, nurture, qualification, conversion path, and measurement.  
**Description cues:** “Make buyers find us”; “attract demand through useful content and search”; “build inbound.”  
**Design levers:** Time to compound, content authority, search demand, conversion offer, nurture, attribution, and maintenance cost.  
**Boundary:** Not [demand-capture]; inbound can create and nurture demand, while demand capture specifically converts existing active demand.  
**Use when:** buyers research independently and the business can publish credible material that matches recurring information needs.  
**Checklist strength:** Level A  

---

## `[outbound-sales]`

**Taxon:** Commercial Model → Seller-Initiated Buyer Contact  
**Commercial signature:** The seller proactively identifies and contacts selected prospects rather than waiting for self-declared demand.  
**Implicit checklist:** ICP, list source, triggers, contact roles, message, channels, cadence, personalization, qualification, compliance, routing, and metrics.  
**Description cues:** “Cold outreach”; “contact the right buyers directly”; “do not wait for traffic.”  
**Design levers:** Volume, relevance, personalization, data quality, sender reputation, legal constraints, seller capacity, and stop conditions.  
**Boundary:** Not [sales-prospecting]; prospecting finds and prepares opportunities, while outbound sales includes the contact and conversion motion.  
**Use when:** the target market is identifiable, demand is episodic, and waiting for organic discovery would be too slow.  
**Checklist strength:** Level B  

---

## `[demand-generation]`

**Taxon:** Commercial Model → Creation and Development of Buyer Demand  
**Commercial signature:** Programs increase awareness, interest, preference, and future buying readiness across a defined market.  
**Implicit checklist:** Target market, category problem, awareness gap, education, message, programs, channels, nurture, lead or account capture, and pipeline contribution.  
**Description cues:** “Create demand among buyers not actively searching”; “educate the market”; “build future pipeline.”  
**Design levers:** Category maturity, time horizon, audience reach, content, brand, sales alignment, and measurement lag.  
**Boundary:** Not [lead-generation]; demand generation develops market interest and preference, while lead generation primarily captures contactable prospects.  
**Use when:** the market is not yet actively seeking the offer or does not understand the category or problem.  
**Checklist strength:** Level B  

---

## `[demand-capture]`

**Taxon:** Commercial Model → Conversion of Existing Active Demand  
**Commercial signature:** Channels and conversion assets intercept buyers already expressing a need, search, comparison, or purchase intent.  
**Implicit checklist:** Intent source, demand query or behavior, offer match, page or response, proof, conversion action, routing, speed, and economics.  
**Description cues:** “Reach people already looking”; “capture high-intent searches”; “convert active need now.”  
**Design levers:** Intent specificity, search volume, competition, response speed, offer clarity, proof, and conversion friction.  
**Boundary:** Not [demand-generation]; demand capture harvests existing intent rather than creating broad awareness or category desire.  
**Use when:** buyers already search, ask, or issue requests for the relevant service and fast relevance matters more than education.  
**Checklist strength:** Level B  

---

## `[land-and-expand]`

**Taxon:** Commercial Model → Initial Entry Followed by Account Growth  
**Commercial signature:** A narrow initial engagement establishes trust and access, then expands into additional scope, teams, services, or recurring work.  
**Implicit checklist:** Entry offer, low-risk purchase, success criteria, delivery proof, expansion triggers, adjacent needs, stakeholder access, timing, ownership, and account plan.  
**Description cues:** “Start with a small review, then grow the account”; “get in through one project and expand”; “land and expand.”  
**Design levers:** Entry margin, proof transfer, account potential, relationship ownership, cross-sell fit, and timing.  
**Boundary:** Not [offer-ladder]; land-and-expand occurs inside an acquired account, while an offer ladder can apply across the market before any relationship exists.  
**Use when:** trust and internal access are easier to earn through a bounded initial engagement than a large first sale.  
**Checklist strength:** Level B  

# X. Class VII — Channel and Distribution Planning

These tokens select where buyers encounter the offer and what role each channel performs in awareness, demand capture, persuasion, or conversion.

---

## `[channel-strategy]`

**Taxon:** Route to Market → Channel Role and Investment Logic  
**Commercial signature:** A deliberate set of channels is selected according to buyer access, journey stage, economics, control, and strategic role.  
**Implicit checklist:** Target buyer, channel options, channel role, reach, intent level, cost, control, capability, dependencies, risks, metrics, and allocation.  
**Description cues:** “Where should we reach buyers?”; “choose between search, email, partners, events, or social”; “create a channel strategy.”  
**Design levers:** Owned, earned, paid, and partner channels; stage coverage; concentration; testing; and attribution.  
**Boundary:** Not [channel-mix]; strategy defines why and how channels create advantage, while the mix specifies the portfolio and allocation.  
**Use when:** a list of tactics must become a reasoned route-to-market decision.  
**Checklist strength:** Level B  

---

## `[channel-mix]`

**Taxon:** Route to Market → Coordinated Portfolio of Acquisition Channels  
**Aliases:** marketing-channel-mix  
**Commercial signature:** Multiple channels are combined with explicit roles, sequencing, budget or effort allocation, and interaction assumptions.  
**Implicit checklist:** Channel inventory, audience, objective, journey stage, offer, asset, allocation, cadence, cross-channel handoff, metrics, and stop rules.  
**Description cues:** “What combination of channels should we use?”; “allocate effort across email, search, partners, and content”; “build the mix.”  
**Design levers:** Diversification, overlap, attribution, minimum viable investment, channel interference, and capacity.  
**Boundary:** Not [channel-strategy]; the mix is the selected portfolio and allocation within the strategy.  
**Use when:** no single channel covers the required demand states or buyer roles.  
**Checklist strength:** Level A  

---

## `[distribution-strategy]`

**Taxon:** Route to Market → Offer Availability and Delivery Path  
**Commercial signature:** The means by which an offering reaches, is purchased by, and is delivered to customers is deliberately designed.  
**Implicit checklist:** Customer access, direct or indirect route, intermediaries, marketplaces, partners, coverage, ownership, economics, enablement, service levels, and conflict.  
**Description cues:** “How will buyers obtain this?”; “sell direct, through partners, or via a marketplace?”; “design distribution.”  
**Design levers:** Channel ownership, margin, control, reach, customer experience, conflict, and operational support.  
**Boundary:** Not [channel-strategy]; distribution includes transaction and delivery structure, not only communication and demand acquisition.  
**Use when:** access to the customer depends on intermediaries, platforms, partnerships, or a deliberate direct route.  
**Checklist strength:** Level A  

---

## `[paid-search]`

**Taxon:** Demand Capture Channel → Auction-Based Search Advertising  
**Aliases:** PPC;search-engine-marketing;SEM  
**Commercial signature:** Ads are purchased against search queries so active demand reaches a tightly matched offer and conversion path.  
**Implicit checklist:** Search intent, keyword set, negative keywords, audience or geography, ad groups, message, landing page, bid, budget, conversion tracking, and optimization rule.  
**Description cues:** “Run Google Ads against high-intent terms”; “reach people searching for technical review now”; “use PPC search.”  
**Design levers:** Intent tiers, match types, negatives, quality, bid strategy, landing-page relevance, conversion value, and budget floor.  
**Boundary:** Not [search-engine-optimization]; paid search buys immediate query visibility, while SEO earns organic visibility over time.  
**Use when:** commercially valuable search demand exists and conversion can be measured before organic authority develops.  
**Checklist strength:** Level B  

---

## `[search-engine-optimization]`

**Taxon:** Demand Capture Channel → Organic Search Discoverability  
**Aliases:** SEO  
**Commercial signature:** Content and site structure are optimized to earn relevant unpaid visibility for search queries over time.  
**Implicit checklist:** Search demand, keyword and topic map, intent, information architecture, content, on-page optimization, technical health, authority, internal linking, conversion path, and measurement.  
**Description cues:** “Rank organically”; “make the site discoverable for what buyers search”; “build SEO.”  
**Design levers:** Search intent, topical authority, competition, technical constraints, content quality, links, local versus national scope, and time horizon.  
**Boundary:** Not [paid-search]; SEO compounds organic visibility rather than purchasing placement.  
**Use when:** buyers repeatedly search for the problem, service, deliverable, or deadline and durable discovery is worth the lead time.  
**Checklist strength:** Level B  

---

## `[content-marketing]`

**Taxon:** Demand Channel → Valuable Content for Audience Development  
**Commercial signature:** Useful, relevant content is planned and distributed to attract, educate, persuade, or retain a defined audience.  
**Implicit checklist:** Audience, need, content objective, themes, formats, editorial system, distribution, conversion offer, cadence, ownership, and performance measures.  
**Description cues:** “Publish useful technical material that brings buyers in”; “educate the market”; “use content to generate demand.”  
**Design levers:** Funnel role, expertise, format, frequency, distribution, repurposing, proof, conversion, and maintenance.  
**Boundary:** Not [content-strategy]; content marketing is the customer-acquisition practice, while content strategy governs the broader lifecycle and management of content.  
**Use when:** expertise can be demonstrated through reusable material that answers recurring buyer questions.  
**Checklist strength:** Level A  

---

## `[email-marketing]`

**Taxon:** Demand Channel → Permission-Based Email Communication Program  
**Commercial signature:** Email is used to nurture, educate, promote, reactivate, or retain known contacts under a defined permission and segmentation model.  
**Implicit checklist:** Audience source, consent, segmentation, objective, message, sequence or calendar, sender, deliverability, CTA, automation, suppression, and metrics.  
**Description cues:** “Send newsletters or nurture emails to known contacts”; “market through an opted-in list”; “build email marketing.”  
**Design levers:** Permission basis, frequency, personalization, deliverability, automation, lifecycle stage, and list hygiene.  
**Boundary:** Not [cold-email]; email marketing generally communicates with known or permissioned audiences, while cold email initiates contact without a prior relationship.  
**Use when:** the business has or can lawfully build an audience that benefits from repeated communication.  
**Checklist strength:** Level A  

---

## `[social-selling]`

**Taxon:** Demand Channel → Relationship-Based Selling through Social Networks  
**Commercial signature:** Sellers use professional networks to research, establish credibility, engage relevant people, and initiate or advance commercial relationships.  
**Implicit checklist:** Target network, buyer roles, profile credibility, listening, engagement, content, connection strategy, direct contact, handoff, and measurement.  
**Description cues:** “Use LinkedIn to build relationships rather than blast pitches”; “engage prospects where they post”; “practice social selling.”  
**Design levers:** Platform, authenticity, time investment, content versus direct engagement, relationship maturity, and attribution.  
**Boundary:** Not [social-media-marketing]; social selling is seller-led relationship development tied to accounts and conversations.  
**Use when:** buyers and influencers are visible on professional networks and trust can be built through informed interaction.  
**Checklist strength:** Level B  

---

## `[partner-marketing]`

**Taxon:** Demand Channel → Joint Marketing with Complementary Organizations  
**Commercial signature:** Two or more organizations coordinate audiences, offers, content, campaigns, or referrals to create mutual market access.  
**Implicit checklist:** Partner fit, shared audience, joint value proposition, responsibilities, assets, lead ownership, branding, data sharing, economics, enablement, and measurement.  
**Description cues:** “Market with patent firms, grant consultants, accelerators, or engineering shops”; “co-market through partners.”  
**Design levers:** Partner type, audience overlap, reciprocity, brand risk, lead rules, joint investment, and governance.  
**Boundary:** Not [channel-sales]; partner marketing creates and influences demand, while channel sales gives partners a formal selling or resale role.  
**Use when:** trusted organizations already serve the desired buyers and a complementary offer creates mutual value.  
**Checklist strength:** Level B  

---

## `[referral-marketing]`

**Taxon:** Demand Channel → Systematic Customer or Network Referrals  
**Commercial signature:** Existing customers, peers, or partners are deliberately enabled and encouraged to introduce relevant prospective buyers.  
**Implicit checklist:** Referral sources, target referral, trigger, request, incentive or reciprocity, introduction method, tracking, follow-up, attribution, and recognition.  
**Description cues:** “Get introductions from satisfied clients and adjacent professionals”; “build referrals deliberately”; “create a referral program.”  
**Design levers:** Incentive, trust, timing, ease, disclosure, source quality, tracking, and relationship protection.  
**Boundary:** Not [word-of-mouth]; referral marketing establishes a repeatable mechanism rather than relying on spontaneous recommendation.  
**Use when:** trust transfers strongly through professional relationships and customer volume is too low for mass acquisition.  
**Checklist strength:** Level B  

---

## `[media-plan]`

**Taxon:** Route to Market → Paid Media Placement and Allocation Plan  
**Commercial signature:** Paid placements are scheduled and budgeted across media vehicles to deliver defined reach, frequency, response, or conversion.  
**Implicit checklist:** Audience, objective, geography, media channels, placements, timing, reach, frequency, budget, buying method, creative requirements, tracking, and optimization.  
**Description cues:** “Where and when should ads run?”; “allocate the ad budget”; “build a media plan.”  
**Design levers:** Reach, frequency, flighting, channel costs, targeting, creative rotation, attribution, and budget constraints.  
**Boundary:** Not [channel-mix]; a media plan is specifically the operational allocation of paid media.  
**Use when:** paid promotion spans more than one placement, audience, period, or buying method.  
**Checklist strength:** Level A  

# XI. Class VIII — Prospecting and Account Development

These tokens define how candidate accounts are found, researched, prioritized, and converted into relevant contact opportunities.

---

## `[sales-prospecting]`

**Taxon:** Prospecting → Identification and Initial Development of Potential Buyers  
**Commercial signature:** Potential customers are found, researched, prioritized, and prepared for relevant contact.  
**Implicit checklist:** ICP, sources, accounts, contacts, fit, trigger, research, prioritization, outreach hypothesis, data quality, ownership, and disposition.  
**Description cues:** “Find people likely to buy”; “identify prospects before contacting them”; “do sales prospecting.”  
**Design levers:** Account versus lead orientation, inbound versus outbound source, research depth, volume, timing, and qualification threshold.  
**Boundary:** Not [lead-generation]; prospecting is the seller’s active process of finding and developing potential buyers, while lead generation creates or captures contacts at scale.  
**Use when:** a defined market must become a concrete pipeline of contactable opportunities.  
**Checklist strength:** Level A  

---

## `[prospecting-plan]`

**Taxon:** Prospecting → Repeatable Prospect Identification Program  
**Commercial signature:** The sources, criteria, routines, ownership, volumes, tools, and metrics for prospecting are documented as an executable plan.  
**Implicit checklist:** Objective, ICP, territory or segment, sources, signals, account criteria, contact roles, research standard, daily or weekly activity, handoff, metrics, and review cadence.  
**Description cues:** “Outline exactly how to find prospects every week”; “make prospecting repeatable”; “create the plan before writing messages.”  
**Design levers:** Seller capacity, source mix, quality threshold, activity volume, automation, compliance, and feedback loop.  
**Boundary:** Not [outbound-sales strategy]; the prospecting plan concentrates on finding and preparing prospects before or alongside contact.  
**Use when:** sporadic manual searching must become a consistent opportunity-creation routine.  
**Checklist strength:** Level B  

---

## `[account-research]`

**Taxon:** Prospecting → Account-Specific Commercial Intelligence  
**Commercial signature:** Public and internal evidence is synthesized to understand a target account’s situation, priorities, people, triggers, and likely relevance.  
**Implicit checklist:** Company profile, strategy, products, recent events, initiatives, challenges, technology, funding, filings, buying roles, relationships, trigger, hypothesis, and source links.  
**Description cues:** “Research this company before outreach”; “find a relevant reason to contact them”; “prepare an account brief.”  
**Design levers:** Research depth by tier, source reliability, recency, inference boundaries, time box, and personalization value.  
**Boundary:** Not [market-research]; account research concerns one named organization and a specific commercial hypothesis.  
**Use when:** high-value outreach requires evidence that the sender understands the account’s current situation.  
**Checklist strength:** Level B  

---

## `[list-building]`

**Taxon:** Prospecting → Contactable Prospect Dataset Construction  
**Commercial signature:** A usable dataset of accounts or people is assembled from explicit criteria, sources, enrichment, validation, and deduplication.  
**Implicit checklist:** Selection criteria, source, fields, account-person linkage, contact details, role, consent or legal basis, validation, deduplication, freshness, exclusions, and provenance.  
**Description cues:** “Build a clean outreach list”; “find contact details for these roles”; “turn the target into records.”  
**Design levers:** Data source, accuracy, enrichment depth, verification, privacy, bounce risk, deduplication, and update cadence.  
**Boundary:** Not [target-account-list]; list building is the data-production process, while a TAL is the selected account output.  
**Use when:** a targeting strategy cannot be executed because account and contact data are missing or unreliable.  
**Checklist strength:** Level B  

---

## `[lead-generation]`

**Taxon:** Prospecting → Creation or Capture of Contactable Interest  
**Commercial signature:** Activities produce identifiable people or accounts that can enter qualification, nurture, or sales follow-up.  
**Implicit checklist:** Audience, offer, acquisition source, capture mechanism, fields, consent, qualification signal, routing, nurture, cost, volume, and quality.  
**Description cues:** “Generate leads”; “get contactable prospects”; “create inquiries, downloads, registrations, or responses.”  
**Design levers:** Lead definition, quality versus volume, source, offer, friction, follow-up speed, and cost.  
**Boundary:** Not [demand-generation]; lead generation captures identities, while demand generation can influence buyers without producing an immediate lead.  
**Use when:** the commercial system requires a measurable flow of contacts for follow-up.  
**Checklist strength:** Level A  

---

## `[sales-development]`

**Taxon:** Prospecting → Dedicated Early-Stage Opportunity Creation  
**Aliases:** SDR;BDR  
**Commercial signature:** A specialized function researches, contacts, qualifies, and books or hands off early-stage opportunities to closers.  
**Implicit checklist:** Target market, SDR or BDR role, lead sources, prospecting, cadence, qualification, meeting standard, handoff, tooling, activity metrics, and quality feedback.  
**Description cues:** “Separate prospecting and qualification from closing”; “define an SDR process”; “build sales development.”  
**Design levers:** Inbound versus outbound role, specialization, compensation, meeting quality, handoff, capacity, and management.  
**Boundary:** Not [business-development]; sales development usually focuses on creating qualified sales opportunities rather than broader partnerships or strategic growth.  
**Use when:** opportunity creation is large enough to justify a repeatable specialized function or workflow.  
**Checklist strength:** Level B  

---

## `[trigger-based-selling]`

**Taxon:** Prospecting → Event-Timed Sales Engagement  
**Aliases:** event-based-selling  
**Commercial signature:** Prospecting and outreach are initiated or prioritized when defined events create a credible need or timing advantage.  
**Implicit checklist:** Trigger taxonomy, source, qualification, affected buyer, relevance hypothesis, response window, message, offer, routing, and decay.  
**Description cues:** “Reach out after a funding round, filing, award, rejection, hiring event, or deadline”; “sell from triggers.”  
**Design levers:** Trigger specificity, freshness, causal relevance, coverage, automation, and message sensitivity.  
**Boundary:** Not [signal-based-selling]; trigger-based selling centers discrete events, while signal-based selling can combine continuous behavioral and account signals.  
**Use when:** purchase need is episodic and observable events sharply improve relevance.  
**Checklist strength:** Level B  

---

## `[signal-based-selling]`

**Taxon:** Prospecting → Multi-Signal Prioritized Engagement  
**Commercial signature:** Fit, behavior, intent, relationship, and timing signals are combined to decide which account to contact, when, and why.  
**Implicit checklist:** Signal set, source, fit score, intent score, trigger, relationship, buying role, weighting, threshold, action, decay, and feedback.  
**Description cues:** “Use several signs instead of a static list”; “contact accounts when fit and activity converge”; “prioritize from signals.”  
**Design levers:** Signal quality, weighting, recency, correlation, identity resolution, false positives, and explainability.  
**Boundary:** Not [lead-scoring]; signal-based selling is an operating approach for seller action, while lead scoring is a specific prioritization model.  
**Use when:** account activity changes over time and seller attention must follow the strongest current evidence.  
**Checklist strength:** Level C  

---

## `[account-based-prospecting]`

**Taxon:** Prospecting → Multi-Contact Development of Selected Accounts  
**Commercial signature:** Prospecting is organized around named accounts, account hypotheses, and coordinated contact with multiple relevant stakeholders.  
**Implicit checklist:** Target accounts, account tiers, buying center, research, trigger, account message, contact map, sequence, channel coordination, engagement, and next action.  
**Description cues:** “Prospect into the account, not just one lead”; “contact several relevant roles”; “use account-based outbound.”  
**Design levers:** Account value, personalization depth, contact coverage, coordination, sequence timing, and owner.  
**Boundary:** Not [account-based-marketing]; account-based prospecting is the direct seller-led prospecting subset of a broader ABM program.  
**Use when:** a deal depends on several stakeholders and one-contact cold outreach is too fragile.  
**Checklist strength:** Level B  

---

## `[contact-strategy]`

**Taxon:** Prospecting → Role, Channel, Timing, and Purpose Plan  
**Commercial signature:** A deliberate plan specifies whom to contact, through which channel, at what time, with what objective and escalation path.  
**Implicit checklist:** Account, contact role, priority, relationship, channel, message purpose, timing, owner, sequence, response branch, and stop condition.  
**Description cues:** “Who should contact whom and how?”; “plan outreach by role”; “choose email, phone, introduction, or social touch.”  
**Design levers:** Buyer role, relationship strength, channel suitability, urgency, seller authority, sequence, and compliance.  
**Boundary:** Not [sales-cadence]; contact strategy determines contact logic, while cadence defines the timed pattern of touches.  
**Use when:** multiple stakeholders, senders, or channels require deliberate coordination.  
**Checklist strength:** Level B  

---

## `[territory-plan]`

**Taxon:** Prospecting → Seller Coverage and Opportunity Plan  
**Commercial signature:** A seller or team defines how a bounded geography, segment, or account set will be covered to achieve revenue and activity objectives.  
**Implicit checklist:** Territory boundary, market potential, accounts, segments, current customers, whitespace, objectives, coverage, prospecting, resources, risks, cadence, and forecast.  
**Description cues:** “Plan how to cover this vertical or region”; “allocate seller effort across a territory”; “build a territory plan.”  
**Design levers:** Territory design, potential, account load, travel or channel constraints, quota, capacity, and whitespace.  
**Boundary:** Not [account-plan]; a territory plan governs a portfolio, while an account plan governs one strategic account.  
**Use when:** seller effort must be distributed across a defined set of opportunities rather than handled opportunistically.  
**Checklist strength:** Level A  

---

## `[account-plan]`

**Taxon:** Prospecting → Strategic Plan for One Account  
**Commercial signature:** A named account’s objectives, organization, relationships, opportunities, risks, and coordinated actions are documented to win or expand business.  
**Implicit checklist:** Account profile, strategy, objectives, current relationship, stakeholder map, needs, opportunities, competitors, value hypothesis, actions, owners, milestones, and risks.  
**Description cues:** “How do we win this specific company?”; “plan the account”; “map expansion and stakeholders.”  
**Design levers:** Account value, time horizon, relationship depth, opportunity set, executive sponsorship, and update cadence.  
**Boundary:** Not [territory-plan]; an account plan is specific to one organization and its decision system.  
**Use when:** the potential value or complexity of one account justifies deliberate multi-step development.  
**Checklist strength:** Level A  

# XII. Class IX — Outreach Cadence and Sales Conversations

These tokens turn prospecting strategy into timed contact sequences and structured buyer conversations.

---

## `[sales-cadence]`

**Taxon:** Outreach Execution → Timed Multi-Touch Contact Pattern  
**Commercial signature:** A planned rhythm of contact attempts defines channels, intervals, touch count, purpose, branching, and termination.  
**Implicit checklist:** Audience, entry condition, channel sequence, timing, touch purpose, message variation, response branch, ownership, stop rule, suppression, and measurement.  
**Description cues:** “Email, call, and follow up several times”; “how many touches and when?”; “build a cadence.”  
**Design levers:** Length, spacing, channel mix, automation, personalization, buyer urgency, fatigue, and legal constraints.  
**Boundary:** Not [outreach-sequence]; cadence emphasizes timing and channel rhythm, while the sequence also specifies the substantive progression of messages and actions.  
**Use when:** one-off outreach is insufficient and follow-up must be consistent without becoming indefinite harassment.  
**Checklist strength:** Level B  

---

## `[outreach-sequence]`

**Taxon:** Outreach Execution → Ordered Commercial Contact Narrative  
**Commercial signature:** A set of contacts advances through a deliberate message progression from relevance and problem framing to proof, response, and closure.  
**Implicit checklist:** Audience, trigger, sequence objective, steps, channel, message purpose, content, CTA, timing, personalization, branches, and final disposition.  
**Description cues:** “Write the series, not one email”; “each touch should do a different job”; “create an outreach sequence.”  
**Design levers:** Narrative progression, number of steps, CTA escalation, proof timing, channel, automation, and response branches.  
**Boundary:** Not [sales-cadence]; the sequence defines what each touch accomplishes, while cadence defines the temporal pattern.  
**Use when:** repeated contact needs a coherent progression rather than repeated versions of the same pitch.  
**Checklist strength:** Level B  

---

## `[multichannel-sequence]`

**Taxon:** Outreach Execution → Coordinated Cross-Channel Contact Series  
**Commercial signature:** Email, phone, social, direct mail, introductions, or other channels are sequenced as one coordinated outreach program.  
**Implicit checklist:** Entry condition, contacts, channels, order, timing, message role, channel-specific action, handoff, response branches, suppression, and attribution.  
**Description cues:** “Use email plus phone and LinkedIn”; “coordinate touches across channels”; “build a multichannel sequence.”  
**Design levers:** Channel fit, identity matching, seller workload, orchestration, duplication risk, attribution, and buyer preference.  
**Boundary:** Not [channel-mix]; a multichannel sequence is a timed person- or account-level contact program, not the overall marketing channel portfolio.  
**Use when:** one channel alone is unlikely to reach or persuade the target buyer.  
**Checklist strength:** Level B  

---

## `[email-sequence]`

**Taxon:** Outreach Execution → Ordered Series of Commercial Emails  
**Commercial signature:** Multiple emails are designed as a timed progression with distinct roles, content, calls to action, and response logic.  
**Implicit checklist:** Audience, entry condition, subject, sender, message objective, body, CTA, timing, personalization, branches, stop rules, and measurement.  
**Description cues:** “Create a series of emails”; “nurture or prospect over several messages”; “automate follow-ups.”  
**Design levers:** Sequence length, deliverability, message variety, CTA, automation, consent, and personalization.  
**Boundary:** Not [email-marketing]; an email sequence is one ordered program, while email marketing is the broader channel discipline.  
**Use when:** a buyer should receive several coordinated emails after a trigger, signup, inquiry, or prospect selection.  
**Checklist strength:** Level B  

---

## `[cold-email]`

**Taxon:** Outreach Execution → Unsolicited Relevant Business Email  
**Commercial signature:** A first-contact email is sent to a person without an existing relationship, using a legitimate relevance basis and a low-friction next step.  
**Implicit checklist:** Recipient, lawful basis, trigger or fit, personalization, problem relevance, concise value, proof, CTA, sender identity, opt-out, and follow-up rule.  
**Description cues:** “Email prospects who do not know us”; “write a first-contact message”; “cold outreach by email.”  
**Design levers:** Relevance, brevity, personalization depth, sender credibility, CTA friction, deliverability, compliance, and volume.  
**Boundary:** Not [email-marketing]; cold email initiates a relationship rather than communicating with an opted-in audience.  
**Use when:** identifiable business buyers can be contacted with a specific, evidence-based reason for relevance.  
**Checklist strength:** Level B  

---

## `[cold-call]`

**Taxon:** Outreach Execution → Unscheduled First Sales Conversation  
**Commercial signature:** A seller initiates a phone conversation without a prior appointment to establish relevance, qualify interest, and secure a next step.  
**Implicit checklist:** Call objective, opening, relevance basis, permission, problem hypothesis, questions, value, objection responses, CTA, disposition, and follow-up.  
**Description cues:** “Call the prospect directly”; “make an unsolicited first call”; “write the cold-call structure.”  
**Design levers:** Opening, tone, research, call length, question depth, voicemail fallback, local law, and next-step standard.  
**Boundary:** Not [discovery-call]; a cold call earns permission and interest, while discovery is a scheduled diagnostic conversation.  
**Use when:** target buyers are reachable by phone and a live conversation can establish relevance faster than email alone.  
**Checklist strength:** Level B  

---

## `[follow-up-sequence]`

**Taxon:** Outreach Execution → Post-Interaction Continuation Series  
**Commercial signature:** Contacts after a defined prior interaction are planned to advance, clarify, remind, or close the loop.  
**Implicit checklist:** Prior interaction, objective, open item, promised action, sequence, timing, value added, CTA, escalation, stop condition, and disposition.  
**Description cues:** “Follow up after the call, proposal, download, or no response”; “do not let the conversation die”; “plan follow-up.”  
**Design levers:** Context, urgency, commitment, stakeholder involvement, value per touch, and duration.  
**Boundary:** Not [outreach-sequence]; follow-up is anchored to an existing interaction or commitment.  
**Use when:** progress depends on disciplined continuation after interest, discussion, or proposal.  
**Checklist strength:** Level B  

---

## `[nurture-sequence]`

**Taxon:** Outreach Execution → Readiness Development over Time  
**Aliases:** lead-nurture-sequence  
**Commercial signature:** A series of useful contacts develops knowledge, trust, preference, or timing until a not-yet-ready buyer becomes actionable.  
**Implicit checklist:** Audience, entry reason, maturity gap, content, sequence, cadence, behavioral branches, scoring, sales handoff, exit, and measurement.  
**Description cues:** “They fit but are not ready”; “educate them until the deadline approaches”; “build lead nurture.”  
**Design levers:** Time horizon, personalization, content value, automation, engagement signals, handoff threshold, and fatigue.  
**Boundary:** Not [follow-up-sequence]; nurture develops future readiness rather than pursuing an immediate open next step.  
**Use when:** fit is strong but need, budget, timing, or trust has not yet reached purchase readiness.  
**Checklist strength:** Level B  

---

## `[re-engagement-campaign]`

**Taxon:** Outreach Execution → Dormant Audience Reactivation  
**Commercial signature:** A bounded campaign attempts to restore attention or identify continuing interest among inactive leads, prospects, or customers.  
**Implicit checklist:** Dormant population, inactivity rule, reason to return, offer or update, sequence, channel, preference check, suppression, success, and final disposition.  
**Description cues:** “Reconnect with old leads”; “wake up dormant contacts”; “clean the list while testing renewed interest.”  
**Design levers:** Dormancy threshold, prior relationship, new relevance, incentive, sender, consent, and sunset policy.  
**Boundary:** Not [nurture-sequence]; re-engagement addresses previous inactivity, while nurture develops readiness in an active but immature relationship.  
**Use when:** a valuable contact base exists but has gone inactive or stale.  
**Checklist strength:** Level B  

---

## `[discovery-call]`

**Taxon:** Sales Conversation → Structured Buyer Diagnosis  
**Commercial signature:** A scheduled conversation uncovers the buyer’s situation, goals, problems, consequences, stakeholders, criteria, process, and fit before a recommendation.  
**Implicit checklist:** Preparation, agenda, context, goals, current state, pains, impact, prior attempts, desired state, stakeholders, criteria, process, timing, budget or constraints, fit, and next step.  
**Description cues:** “Talk before proposing”; “understand what they actually need”; “conduct discovery.”  
**Design levers:** Question sequence, depth, qualification, expertise, listening, note structure, time, and mutual next step.  
**Boundary:** Not [sales-pitch]; discovery gathers and tests information before prescribing or presenting a solution.  
**Use when:** scope, fit, or value cannot be determined from intake data alone.  
**Checklist strength:** Level A  

---

## `[call-script]`

**Taxon:** Sales Conversation → Prescribed Conversation Language and Branches  
**Commercial signature:** A structured script specifies openings, key statements, questions, transitions, responses, and closes for a defined call type.  
**Implicit checklist:** Call type, audience, objective, opening, permission, key message, questions, branches, objections, CTA, disposition, and compliance language.  
**Description cues:** “Give the caller exact words and branches”; “standardize the conversation”; “write a call script.”  
**Design levers:** Verbatim versus guide, seller skill, call type, tone, branching depth, legal requirements, and adaptability.  
**Boundary:** Not [discovery-call-guide]; a script prescribes language, while a guide can provide goals and questions without exact wording.  
**Use when:** consistency, training, compliance, or low seller experience justifies more explicit conversation control.  
**Checklist strength:** Level B  

# XIII. Class X — Campaign and Content Planning

These tokens organize bounded marketing interventions and the content systems that support them.

---

## `[campaign-brief]`

**Taxon:** Campaign Planning → Strategic Campaign Definition  
**Commercial signature:** A concise brief aligns stakeholders on the business objective, audience, proposition, response, scope, constraints, and success criteria for one campaign.  
**Implicit checklist:** Business context, objective, audience, insight, proposition, key message, desired response, channels, deliverables, mandatories, constraints, timing, budget, and measurement.  
**Description cues:** “Define the campaign before producing assets”; “align audience, goal, message, and response”; “write a campaign brief.”  
**Design levers:** Brief depth, decision owner, campaign type, audience insight, message lock, channel flexibility, and approval.  
**Boundary:** Not [creative-brief]; the campaign brief defines the commercial intervention, while the creative brief directs creative development.  
**Use when:** several assets or channels must serve one bounded commercial objective.  
**Checklist strength:** Level B  

---

## `[creative-brief]`

**Taxon:** Campaign Planning → Creative Direction Contract  
**Commercial signature:** A document translates a commercial problem into the audience insight, single-minded proposition, creative task, mandatories, constraints, and evaluation criteria.  
**Implicit checklist:** Background, objective, audience, insight, proposition, support, tone, response, deliverables, channels, mandatories, exclusions, timing, and approval.  
**Description cues:** “Tell the copywriter or designer what problem to solve, not what exact ad to make”; “prepare a creative brief.”  
**Design levers:** Single-mindedness, creative freedom, evidence, brand rules, channel, stakeholder alignment, and review criteria.  
**Boundary:** Not [campaign-brief]; the creative brief governs creative work inside a campaign rather than the entire campaign plan.  
**Use when:** Use before copy, design, or media assets are produced by another person or agent.  
**Checklist strength:** Level A  

---

## `[campaign-plan]`

**Taxon:** Campaign Planning → Executable Campaign Operating Plan  
**Commercial signature:** The brief is expanded into activities, assets, channels, schedule, budget, ownership, dependencies, launch, optimization, and reporting.  
**Implicit checklist:** Objective, audience, proposition, tactics, channels, asset list, calendar, budget, owners, workflow, tracking, risks, launch criteria, optimization, and reporting.  
**Description cues:** “Turn the campaign idea into a plan of record”; “who does what by when, where, and for how much?”  
**Design levers:** Scope, work breakdown, channel coordination, production lead time, budget, approvals, and contingency.  
**Boundary:** Not [campaign-brief]; the plan operationalizes the agreed strategy and creative direction.  
**Use when:** a campaign must move from strategic intent to coordinated execution.  
**Checklist strength:** Level B  

---

## `[integrated-marketing-campaign]`

**Taxon:** Campaign Planning → Coordinated Multi-Channel Market Intervention  
**Aliases:** IMC;integrated-marketing-communications  
**Commercial signature:** Multiple channels and communications are coordinated around one audience, proposition, timing, and response while preserving message consistency.  
**Implicit checklist:** Objective, audience, central proposition, channel roles, content and creative adaptations, schedule, cross-channel handoffs, data, budget, and integrated measurement.  
**Description cues:** “Run one coherent campaign across search, email, content, PR, and sales”; “integrate the channels.”  
**Design levers:** Channel roles, consistency versus adaptation, sequencing, frequency, attribution, ownership, and shared data.  
**Boundary:** Not [multichannel-sequence]; an integrated campaign operates at market or segment scale, not only a person-level sales sequence.  
**Use when:** buyers encounter the offer in several channels and disconnected execution would dilute or contradict the message.  
**Checklist strength:** Level A  

---

## `[lead-generation-campaign]`

**Taxon:** Campaign Planning → Contact Capture Campaign  
**Commercial signature:** A campaign uses a defined offer and conversion mechanism to produce identifiable leads for qualification or nurture.  
**Implicit checklist:** Audience, lead offer, proposition, channel, asset, landing or response path, fields, consent, qualification, routing, follow-up, cost target, and quality measure.  
**Description cues:** “Run a campaign to get inquiries, registrations, downloads, or consult requests”; “generate leads.”  
**Design levers:** Lead magnet or offer, friction, volume versus quality, targeting, follow-up speed, and downstream conversion.  
**Boundary:** Not [demand-generation]; a lead-generation campaign is explicitly judged by contact capture and lead quality.  
**Use when:** the next commercial requirement is a measurable flow of identifiable prospects.  
**Checklist strength:** Level B  

---

## `[direct-response-campaign]`

**Taxon:** Campaign Planning → Immediate Measurable Action Campaign  
**Commercial signature:** Creative and media are designed to elicit a specific trackable action from the audience within the campaign response path.  
**Implicit checklist:** Audience, offer, response action, proposition, urgency, proof, creative, media, landing or transaction path, tracking, economics, and test plan.  
**Description cues:** “Make the ad produce a click, call, intake, or purchase now”; “run direct response.”  
**Design levers:** Offer strength, CTA, friction, urgency, media cost, conversion value, attribution, and testing.  
**Boundary:** Not [brand-awareness campaign]; direct response is optimized around immediate observable action rather than memory or perception alone.  
**Use when:** the business can define and economically value a concrete response.  
**Checklist strength:** Level A  

---

## `[account-based-campaign]`

**Taxon:** Campaign Planning → Named-Account Engagement Campaign  
**Commercial signature:** A coordinated campaign targets selected accounts and buying groups with account-specific or segment-specific messages and plays.  
**Implicit checklist:** Target accounts, tiers, buying roles, account insight, objective, personalized proposition, content, ads or outreach, seller actions, orchestration, engagement, and pipeline measures.  
**Description cues:** “Run a campaign at these named companies”; “personalize by account”; “combine ABM content and seller outreach.”  
**Design levers:** Account scale, personalization, contact coverage, sales coordination, advertising match, and account-level measurement.  
**Boundary:** Not [account-based-marketing]; the campaign is one bounded execution within the broader ABM operating model.  
**Use when:** selected high-value accounts warrant coordinated marketing and seller attention over a defined period.  
**Checklist strength:** Level B  

---

## `[content-strategy]`

**Taxon:** Content Planning → Governed Content System  
**Commercial signature:** Content is planned as a managed system serving defined users and business goals across creation, structure, delivery, maintenance, and retirement.  
**Implicit checklist:** Audience, user needs, business objectives, content inventory, themes, formats, information architecture, governance, workflow, distribution, measurement, maintenance, and lifecycle.  
**Description cues:** “What content should exist, why, where, and who maintains it?”; “design the content system.”  
**Design levers:** Scope, audience, lifecycle, governance, discoverability, reuse, editorial standards, and resource capacity.  
**Boundary:** Not [content-marketing]; content strategy governs all content and its lifecycle, not only acquisition-focused publishing.  
**Use when:** the site or organization has scattered content without an intentional role, structure, or maintenance model.  
**Checklist strength:** Level A  

---

## `[editorial-calendar]`

**Taxon:** Content Planning → Publication Commissioning Schedule  
**Commercial signature:** Planned editorial pieces are scheduled with topics, audiences, formats, owners, deadlines, channels, and status.  
**Implicit checklist:** Date, topic, audience, objective, format, author, brief, keywords or theme, production milestones, approval, publication channel, and status.  
**Description cues:** “What should be published each week or month?”; “assign articles and deadlines”; “build an editorial calendar.”  
**Design levers:** Cadence, capacity, seasonality, campaign alignment, approval lead time, and content mix.  
**Boundary:** Not [content-calendar]; editorial calendars usually govern substantive publication planning and production, while content calendars can include all promotional posts and assets.  
**Use when:** recurring expert content requires disciplined commissioning and production.  
**Checklist strength:** Level B  

---

## `[thought-leadership]`

**Taxon:** Content Planning → Authority-Building Point of View  
**Commercial signature:** Original, useful, and defensible expertise is published to shape how a defined audience understands an important issue.  
**Implicit checklist:** Audience, strategic issue, distinctive thesis, evidence, practitioner relevance, author credibility, content formats, distribution, dialogue, and reputation measures.  
**Description cues:** “Show that the firm knows something valuable others do not explain well”; “publish a strong expert point of view.”  
**Design levers:** Originality, evidence, specificity, author identity, controversy, usefulness, consistency, and distribution.  
**Boundary:** Not [content-marketing]; thought leadership is defined by distinctive expertise and perspective, not merely useful content used for acquisition.  
**Use when:** trust and category authority materially affect selection of a technical or professional service.  
**Checklist strength:** Level B  

---

## `[lead-magnet]`

**Taxon:** Content Planning → Value Exchange for Contact Capture  
**Commercial signature:** A useful resource or tool is offered in exchange for contact information or permission for further communication.  
**Implicit checklist:** Target audience, urgent question, resource, promised value, format, access friction, required fields, delivery, follow-up, qualification signal, and performance.  
**Description cues:** “Give them something useful to download”; “trade a checklist, template, calculator, or guide for contact details.”  
**Design levers:** Value, specificity, production effort, qualification power, form friction, delivery, and follow-up relevance.  
**Boundary:** Not [thought-leadership]; a lead magnet is designed around contact capture, though it can contain thought leadership.  
**Use when:** an audience needs an immediate low-commitment reason to identify itself.  
**Checklist strength:** Level B  

# XIV. Class XI — Sales Enablement and Conversion

These tokens provide repeatable guidance, evidence, and coordination mechanisms that help a buyer and seller advance toward commitment.

---

## `[sales-enablement]`

**Taxon:** Conversion Support → Seller Capability System  
**Commercial signature:** People, content, process, training, tools, and data are coordinated so sellers can engage buyers effectively and consistently.  
**Implicit checklist:** Buyer needs, sales process, competencies, content, playbooks, training, coaching, tools, data, governance, adoption, and outcome measures.  
**Description cues:** “Give the seller everything needed to sell this well”; “align content, process, and training”; “build sales enablement.”  
**Design levers:** Seller roles, maturity, content discoverability, training, workflow integration, governance, and adoption.  
**Boundary:** Not [sales-training]; enablement includes content, process, tools, and operational support beyond instruction.  
**Use when:** good strategy and collateral fail because the selling system cannot execute them consistently.  
**Checklist strength:** Level B  

---

## `[sales-playbook]`

**Taxon:** Conversion Support → Repeatable Sales Operating Manual  
**Commercial signature:** A practical reference defines how sellers handle target buyers, stages, plays, conversations, qualification, content, tools, and common situations.  
**Implicit checklist:** Market and ICP, buyer roles, value proposition, sales process, plays, discovery, qualification, messaging, objections, proof, tools, handoffs, and metrics.  
**Description cues:** “Document exactly how this business sells”; “make a repeatable seller guide”; “create the playbook.”  
**Design levers:** Scope, seller skill, prescriptiveness, modularity, update cadence, accessibility, and CRM integration.  
**Boundary:** Not [sales-play]; a playbook is the system of guidance, while a sales play is one repeatable action for one situation.  
**Use when:** selling relies on tacit founder knowledge or varies unpredictably between prospects.  
**Checklist strength:** Level B  

---

## `[sales-play]`

**Taxon:** Conversion Support → Situation-Specific Seller Action  
**Commercial signature:** A repeatable set of actions, messages, assets, and criteria is defined for a particular buyer situation, trigger, stage, or objective.  
**Implicit checklist:** Trigger, target, objective, qualification, actions, channels, message, content, proof, CTA, sequence, exit criteria, and metric.  
**Description cues:** “What should the seller do when this event occurs?”; “create a play for failed grant applicants or funded startups.”  
**Design levers:** Specificity, trigger quality, seller effort, content, automation, ownership, and success threshold.  
**Boundary:** Not [sales-playbook]; the play is one executable module within the larger playbook.  
**Use when:** a recurring commercial situation deserves a standardized response.  
**Checklist strength:** Level B  

---

## `[discovery-call-guide]`

**Taxon:** Conversion Support → Diagnostic Conversation Guide  
**Commercial signature:** A guide equips sellers to prepare, frame, question, listen, qualify, summarize, and agree next steps during discovery.  
**Implicit checklist:** Call objective, preparation, agenda, question domains, follow-ups, evidence to capture, red flags, qualification, summary, and next step.  
**Description cues:** “Give me the questions and structure for discovery”; “guide the call without scripting every word.”  
**Design levers:** Buyer type, service complexity, call length, question depth, seller expertise, and documentation.  
**Boundary:** Not [call-script]; a guide controls objectives and inquiry while preserving conversational flexibility.  
**Use when:** discovery quality determines scope, fit, pricing, or credibility.  
**Checklist strength:** Level B  

---

## `[qualification-guide]`

**Taxon:** Conversion Support → Fit and Readiness Decision Guide  
**Commercial signature:** Explicit criteria and questions help sellers decide whether an inquiry or opportunity should advance, pause, redirect, or close.  
**Implicit checklist:** Qualification purpose, fit criteria, need, impact, authority, process, timing, resources, disqualifiers, evidence, scoring or decision rule, and disposition.  
**Description cues:** “How do we know whether this is worth pursuing?”; “standardize go/no-go after intake or discovery.”  
**Design levers:** Sale complexity, false-positive cost, stage, framework, scoring versus judgment, and exception authority.  
**Boundary:** Not [lead-scoring]; a qualification guide supports a human or structured decision, while lead scoring assigns numeric priority from data.  
**Use when:** low-fit inquiries consume delivery or selling capacity.  
**Checklist strength:** Level B  

---

## `[objection-handling-guide]`

**Taxon:** Conversion Support → Structured Response to Buyer Resistance  
**Commercial signature:** Recurring objections are paired with diagnostic questions, valid acknowledgments, evidence, responses, escalation, and limits.  
**Implicit checklist:** Objection, likely cause, clarifying questions, acceptable response, proof, reframing, concession boundary, disqualifier, next step, and prohibited response.  
**Description cues:** “What should we say when they object to price, AI, credentials, turnaround, or risk?”; “build objection handling.”  
**Design levers:** Objection source, seller authority, proof, empathy, concession, legal or ethical limits, and prevention.  
**Boundary:** Not [objection-analysis]; the guide operationalizes responses after analysis identifies the patterns.  
**Use when:** predictable resistance can be answered consistently without turning conversations into defensive improvisation.  
**Checklist strength:** Level B  

---

## `[competitive-battlecard]`

**Taxon:** Conversion Support → Concise Competitive Selling Aid  
**Commercial signature:** A compact seller-facing reference summarizes how to recognize, position against, and respond to a specific competitor or alternative.  
**Implicit checklist:** Competitor, where encountered, buyer fit, strengths, weaknesses, points of parity, differentiation, traps, questions, proof, objection responses, and landmines.  
**Description cues:** “Give sellers a one-page comparison against agencies, in-house, or AI tools”; “make a battlecard.”  
**Design levers:** Competitor specificity, evidence, update cadence, tone, legal claim risk, and seller usability.  
**Boundary:** Not [comparison-page]; a battlecard is an internal selling aid, not a public buyer-facing web artifact.  
**Use when:** alternatives recur in live deals and sellers need fast, accurate comparative guidance.  
**Checklist strength:** Level B  

---

## `[sales-script]`

**Taxon:** Conversion Support → Prescribed Sales Language  
**Commercial signature:** Exact or semi-exact language is prepared for a defined sales interaction, stage, audience, and objective.  
**Implicit checklist:** Interaction type, audience, objective, opening, core message, questions, transitions, proof, objections, CTA, branches, and compliance language.  
**Description cues:** “Write exactly what the seller should say”; “standardize the pitch, voicemail, or close.”  
**Design levers:** Verbatim level, seller skill, interaction length, tone, branching, localization, and testing.  
**Boundary:** Not [messaging-framework]; the script is an executable instance of the broader message architecture.  
**Use when:** consistency, training, compliance, or controlled experimentation requires language-level specificity.  
**Checklist strength:** Level B  

---

## `[mutual-action-plan]`

**Taxon:** Conversion Support → Buyer–Seller Shared Close Plan  
**Aliases:** MAP;mutual-close-plan  
**Commercial signature:** Buyer and seller jointly document the milestones, owners, dependencies, decisions, and dates required to reach a desired commercial outcome.  
**Implicit checklist:** Desired outcome, target date, milestones, actions, buyer owner, seller owner, dependencies, decision process, legal or procurement steps, risks, status, and next review.  
**Description cues:** “Create a shared plan to get from evaluation to signed engagement”; “make responsibilities and dates mutual.”  
**Design levers:** Buyer commitment, complexity, transparency, target date, procurement burden, and update ownership.  
**Boundary:** Not [project-plan]; a mutual action plan coordinates the buying and selling process before or around commitment.  
**Use when:** complex decisions stall because next steps, owners, or dependencies remain implicit.  
**Checklist strength:** Level B  

---

## `[conversion-path]`

**Taxon:** Conversion Support → Designed Sequence from Attention to Commitment  
**Commercial signature:** The ordered actions, decisions, assets, and handoffs that move a buyer from a starting touchpoint to a defined conversion are specified.  
**Implicit checklist:** Entry source, buyer state, touchpoint, message, proof, CTA, intermediate step, friction, form or conversation, routing, confirmation, and measurement.  
**Description cues:** “How does a visitor or prospect actually become a client?”; “map click to intake to call to payment.”  
**Design levers:** Entry intent, number of steps, friction, trust, channel handoff, qualification, recovery, and instrumentation.  
**Boundary:** Not [buyer-journey]; a conversion path is the intentionally designed route to one business action, not the buyer’s entire decision experience.  
**Use when:** traffic or interest exists but the next steps are unclear, disconnected, or unmeasured.  
**Checklist strength:** Level B  

---

## `[proposal]`

**Taxon:** Conversion Support → Formal Recommended Commercial Engagement  
**Commercial signature:** A seller presents a buyer-specific understanding, approach, scope, deliverables, evidence, price, terms, and acceptance path.  
**Implicit checklist:** Buyer context, objectives, understanding of need, recommended approach, scope, deliverables, timeline, responsibilities, assumptions, exclusions, price, proof, terms, and acceptance.  
**Description cues:** “Turn discovery into the document that asks for the business”; “prepare a client proposal.”  
**Design levers:** Customization, decision criteria, scope control, price presentation, proof, legal terms, validity, and signature path.  
**Boundary:** Not [statement-of-qualifications]; a proposal recommends a specific engagement and commercial commitment.  
**Use when:** Use after sufficient discovery when the buyer needs a concrete basis to evaluate and authorize work.  
**Checklist strength:** Level A  

# XV. Class XII — Qualification, Pipeline, and Revenue Operations

These tokens define fit, readiness, stage, ownership, routing, forecasting, and the operating rules shared by marketing and sales.

---

## `[lead-qualification]`

**Taxon:** Revenue Operations → Initial Fit and Readiness Determination  
**Commercial signature:** A lead is evaluated against explicit fit, need, engagement, timing, and route-to-sales criteria.  
**Implicit checklist:** Lead definition, account fit, persona fit, need, intent, timing, disqualifiers, evidence, threshold, status, owner, and disposition.  
**Description cues:** “Which leads deserve follow-up?”; “separate inquiries from real prospects”; “qualify leads.”  
**Design levers:** Fit versus readiness, data completeness, human versus automated decision, stage, false positives, and routing.  
**Boundary:** Not [opportunity-qualification]; lead qualification determines whether a contact merits sales engagement, while opportunity qualification tests an active deal.  
**Use when:** captured contacts vary widely in commercial relevance or readiness.  
**Checklist strength:** Level B  

---

## `[opportunity-qualification]`

**Taxon:** Revenue Operations → Active Deal Viability Assessment  
**Commercial signature:** An active sales opportunity is repeatedly tested for problem severity, buyer commitment, decision process, value, competition, and close feasibility.  
**Implicit checklist:** Problem, impact, solution fit, stakeholders, authority, criteria, process, budget or resources, timing, champion, competition, risks, next step, and evidence.  
**Description cues:** “Is this deal real?”; “should it remain in pipeline?”; “qualify the opportunity throughout the sale.”  
**Design levers:** Framework, stage-specific evidence, seller optimism, no-decision risk, review cadence, and exit rules.  
**Boundary:** Not [lead-qualification]; opportunity qualification concerns a recognized buying process and potential transaction.  
**Use when:** pipeline quality matters more than the number of deals entered.  
**Checklist strength:** Level B  

---

## `[lead-scoring]`

**Taxon:** Revenue Operations → Numeric Lead Priority Model  
**Commercial signature:** Explicit and behavioral attributes are assigned values to rank leads or accounts for nurture, routing, or sales action.  
**Implicit checklist:** Scoring objective, fit variables, behavior variables, positive points, negative points, decay, thresholds, stage actions, validation, and governance.  
**Description cues:** “Assign points to fit and behavior”; “prioritize leads automatically”; “notify sales when a threshold is reached.”  
**Design levers:** Model simplicity, data quality, weights, recency, negative scoring, threshold, calibration, and drift.  
**Boundary:** Not [account-tiering]; lead scoring estimates readiness or priority dynamically, while tiering allocates strategic treatment to accounts.  
**Use when:** lead volume exceeds manual review capacity and sufficient behavioral or profile data exists.  
**Checklist strength:** Level B  

---

## `[BANT]`

**Taxon:** Qualification Framework → Budget–Authority–Need–Timeline  
**Commercial signature:** A lead or opportunity is assessed through four basic dimensions: available budget, decision authority, need, and purchase timing.  
**Implicit checklist:** Budget status, authority, need severity, timeline, evidence, gaps, next question, and qualification disposition.  
**Description cues:** “Check whether they can pay, decide, need it, and act soon”; “use a simple qualification framework.”  
**Design levers:** Question order, early-stage sensitivity, buyer education, budget creation, and whether authority is distributed.  
**Boundary:** Not [MEDDICC]; BANT is a lightweight screening framework and does not model complex enterprise decision mechanics.  
**Use when:** Use for comparatively simple or transactional sales where a fast initial qualification is more valuable than exhaustive deal analysis.  
**Checklist strength:** Level A  

---

## `[MEDDIC]`

**Taxon:** Qualification Framework → Metrics–Economic Buyer–Decision Criteria–Decision Process–Identify Pain–Champion  
**Commercial signature:** A complex opportunity is qualified through measurable value, access to power, evaluation rules, process, consequential pain, and internal advocacy.  
**Implicit checklist:** Metrics, economic buyer, decision criteria, decision process, identified pain, champion, evidence, gaps, actions, risks, and deal status.  
**Description cues:** “Qualify a complex B2B deal”; “find the economic buyer and champion”; “map criteria and process.”  
**Design levers:** Deal complexity, evidence standard, champion strength, metric quality, review cadence, and stage gating.  
**Boundary:** Not [BANT]; MEDDIC is an ongoing complex-deal framework rather than a quick budget-authority screen.  
**Use when:** Use for high-value, multi-stakeholder sales where no-decision and hidden process risk dominate.  
**Checklist strength:** Level A  

---

## `[MEDDPICC]`

**Taxon:** Qualification Framework → MEDDIC plus Paper Process and Competition  
**Commercial signature:** A complex opportunity is qualified through MEDDIC dimensions plus contracting or procurement mechanics and the competitive situation.  
**Implicit checklist:** Metrics, economic buyer, decision criteria, decision process, paper process, identified pain, champion, competition, evidence, gaps, actions, and risks.  
**Description cues:** “Map procurement and contracting as well as the buyer decision”; “use full MEDDPICC.”  
**Design levers:** Enterprise complexity, paper-process depth, competition including status quo, champion access, evidence, and inspection cadence.  
**Boundary:** Not [MEDDIC]; MEDDPICC explicitly adds paper process and competition.  
**Use when:** legal, procurement, security, or competitive dynamics frequently kill otherwise qualified deals late.  
**Checklist strength:** Level A  

---

## `[CHAMP]`

**Taxon:** Qualification Framework → Challenges–Authority–Money–Prioritization  
**Commercial signature:** Qualification begins with the buyer’s challenges, then examines authority, available money, and the priority of solving the problem.  
**Implicit checklist:** Challenges, impact, authority map, money or funding, prioritization, evidence, gaps, next action, and disposition.  
**Description cues:** “Start with the problem rather than budget”; “qualify challenge, authority, money, and priority.”  
**Design levers:** Challenge depth, authority distribution, budget flexibility, competing priorities, and seller advisory role.  
**Boundary:** Not [BANT]; CHAMP places challenges and prioritization before budget and timing.  
**Use when:** consultative selling requires problem understanding before financial qualification.  
**Checklist strength:** Level A  

---

## `[sales-funnel]`

**Taxon:** Revenue Operations → Aggregate Buyer Conversion Model  
**Commercial signature:** The number or proportion of buyers progressing through successive awareness, interest, evaluation, and purchase states is modeled.  
**Implicit checklist:** Population, funnel stages, entry rules, counts, conversion rates, time period, segment, leakage, and outcome.  
**Description cues:** “How many people move from awareness to inquiry to purchase?”; “measure buyer conversion.”  
**Design levers:** Stage definitions, cohort versus period view, source, leakage, time lag, and segmentation.  
**Boundary:** Not [sales-pipeline]; the funnel aggregates conversion from the buyer-population perspective, while the pipeline tracks active deals and seller actions.  
**Use when:** Use to diagnose where potential buyers are lost at scale.  
**Checklist strength:** Level B  

---

## `[sales-pipeline]`

**Taxon:** Revenue Operations → Active Opportunity Progression System  
**Commercial signature:** Open opportunities are tracked through seller-defined stages with value, probability, next action, owner, and expected close.  
**Implicit checklist:** Opportunity, account, stage, value, probability, owner, next step, close date, age, activity, risk, source, and outcome.  
**Description cues:** “Show every active deal and what happens next”; “manage opportunities”; “build the sales pipeline.”  
**Design levers:** Stage criteria, mandatory fields, probability method, aging, next-step discipline, inspection, and hygiene.  
**Boundary:** Not [sales-funnel]; the pipeline represents active deal work rather than aggregate buyer conversion.  
**Use when:** the seller needs operational control and forecast visibility across live opportunities.  
**Checklist strength:** Level A  

---

## `[lifecycle-stage]`

**Taxon:** Revenue Operations → Shared Contact or Account Maturity State  
**Commercial signature:** A controlled set of stages classifies where a person or account stands in the commercial relationship from subscriber or lead through customer and advocate.  
**Implicit checklist:** Stage names, entry criteria, exit criteria, ownership, allowed transitions, automation, history, and reporting treatment.  
**Description cues:** “Define subscriber, lead, MQL, SQL, opportunity, customer”; “make marketing and sales use the same stages.”  
**Design levers:** Object type, stage granularity, reversibility, automation, source of truth, and reporting consistency.  
**Boundary:** Not [sales-pipeline stage]; lifecycle stages describe the broader relationship, while pipeline stages describe an active opportunity.  
**Use when:** systems or teams disagree about what a lead, prospect, opportunity, or customer means.  
**Checklist strength:** Level B  

---

## `[marketing-qualified-lead]`

**Taxon:** Revenue Operations → Marketing-Qualified Handoff State  
**Aliases:** MQL  
**Commercial signature:** A lead meets explicit fit and engagement criteria indicating readiness for sales review or contact.  
**Implicit checklist:** Qualification model, fit threshold, engagement threshold, exclusions, evidence, timestamp, routing, SLA, rejection reason, and recycling rule.  
**Description cues:** “When should marketing hand a lead to sales?”; “define MQL”; “set the readiness threshold.”  
**Design levers:** Fit versus intent, threshold calibration, source differences, sales acceptance, volume, and false positives.  
**Boundary:** Not [sales-qualified-lead]; an MQL is ready for sales review, while an SQL has passed sales qualification.  
**Use when:** marketing generates more leads than sales can inspect indiscriminately.  
**Checklist strength:** Level B  

---

## `[sales-qualified-lead]`

**Taxon:** Revenue Operations → Sales-Accepted Qualified Prospect State  
**Aliases:** SQL  
**Commercial signature:** A lead has been reviewed or contacted by sales and confirmed to meet agreed fit and readiness criteria for active pursuit.  
**Implicit checklist:** Lead identity, fit, need, contact result, authority or role, timing, next step, owner, acceptance evidence, and disqualification reason.  
**Description cues:** “Which leads has sales accepted as real prospects?”; “define SQL.”  
**Design levers:** Qualification depth, contact requirement, opportunity-creation threshold, SLA, and recycling.  
**Boundary:** Not [opportunity]; an SQL can be qualified for pursuit before a concrete deal, value, and buying process are established.  
**Use when:** Use to create a clear boundary between marketing handoff and active sales pursuit.  
**Checklist strength:** Level B  

---

## `[lead-routing]`

**Taxon:** Revenue Operations → Deterministic Lead Assignment and Disposition  
**Commercial signature:** Incoming leads are assigned, queued, nurtured, rejected, or escalated according to explicit attributes, capacity, and service rules.  
**Implicit checklist:** Lead source, geography, segment, product, score, account ownership, seller capacity, routing rule, fallback, SLA, notification, and audit trail.  
**Description cues:** “Send the right lead to the right person”; “route by industry, service, location, or score”; “avoid orphaned inquiries.”  
**Design levers:** Rule priority, territory conflict, round robin, account matching, capacity, exceptions, and reassignment.  
**Boundary:** Not [lead-scoring]; scoring estimates priority, while routing determines ownership and next treatment.  
**Use when:** multiple sellers, offers, segments, or response paths make manual assignment unreliable.  
**Checklist strength:** Level B  

---

## `[pipeline-coverage]`

**Taxon:** Revenue Operations → Pipeline Sufficiency Ratio  
**Commercial signature:** The value of qualified open pipeline is compared with a future revenue target to estimate whether enough opportunity exists.  
**Implicit checklist:** Revenue target, time period, eligible pipeline, stage or probability treatment, coverage ratio, historical win rate, sales cycle, gap, and action.  
**Description cues:** “Do we have enough pipeline to hit the target?”; “calculate coverage.”  
**Design levers:** Gross versus weighted pipeline, time alignment, win rate, deal slippage, segment, and data quality.  
**Boundary:** Not [sales-forecast]; coverage tests sufficiency of opportunity volume, while forecasting estimates likely realized revenue.  
**Use when:** planning prospecting volume and detecting future revenue shortfalls early.  
**Checklist strength:** Level B  

---

## `[pipeline-velocity]`

**Taxon:** Revenue Operations → Rate of Revenue Movement through Pipeline  
**Commercial signature:** Opportunity count, deal value, win rate, and cycle time are combined to show how quickly pipeline produces revenue.  
**Implicit checklist:** Qualified opportunities, average deal value, win rate, sales-cycle length, velocity calculation, trend, segment, bottleneck, and action.  
**Description cues:** “How fast does pipeline turn into revenue?”; “measure deal flow speed.”  
**Design levers:** Formula, stage scope, cohort, outliers, seasonality, segment, and data hygiene.  
**Boundary:** Not [pipeline-coverage]; velocity measures production rate, while coverage measures volume relative to target.  
**Use when:** revenue depends on improving conversion, deal size, or cycle time rather than only adding leads.  
**Checklist strength:** Level B  

---

## `[sales-forecast]`

**Taxon:** Revenue Operations → Expected Future Revenue Estimate  
**Commercial signature:** Open opportunities, historical performance, seller judgment, and timing are used to estimate revenue likely to close in a defined period.  
**Implicit checklist:** Forecast period, opportunity set, stage, amount, probability or category, close date, risk, commit or best case, assumptions, and variance.  
**Description cues:** “What revenue is likely to close?”; “forecast this month or quarter”; “separate commit, best case, and pipeline.”  
**Design levers:** Method, seller bias, probability calibration, slippage, scenario, time horizon, and data freshness.  
**Boundary:** Not [pipeline-coverage]; forecasting estimates expected outcome rather than whether pipeline quantity is sufficient.  
**Use when:** capacity, cash, hiring, or investment decisions depend on expected sales.  
**Checklist strength:** Level A  

---

## `[marketing-sales-SLA]`

**Taxon:** Revenue Operations → Cross-Functional Service-Level Agreement  
**Aliases:** sales-marketing-SLA;Smarketing-SLA  
**Commercial signature:** Marketing and sales define reciprocal commitments for lead definitions, volume or quality, response times, follow-up, feedback, data, and accountability.  
**Implicit checklist:** Shared goals, lead definitions, handoff criteria, required data, routing, response time, contact standard, rejection reasons, recycling, reporting, governance, and remedies.  
**Description cues:** “Make marketing and sales agree on what gets handed off and what happens next”; “create an SLA.”  
**Design levers:** Volume versus quality, response speed, team capacity, feedback, enforcement, and review cadence.  
**Boundary:** Not [service-level-agreement] for customers; this SLA governs internal commercial handoffs between marketing and sales.  
**Use when:** leads are lost through ambiguous ownership, delayed response, or conflicting definitions of quality.  
**Checklist strength:** Level B  

# XVI. Class XIII — Measurement, Attribution, and Optimization

These tokens specify what commercial performance means, how causes are inferred, and how the system learns from observed outcomes.

---

## `[measurement-plan]`

**Taxon:** Commercial Measurement → Evidence and Instrumentation Plan  
**Commercial signature:** Objectives are translated into metrics, definitions, data sources, collection methods, cadence, owners, analysis, and decision rules.  
**Implicit checklist:** Business objective, questions, KPI, metric definitions, dimensions, baselines, targets, source, instrumentation, quality checks, cadence, owner, and action threshold.  
**Description cues:** “How will we know this works?”; “define metrics before launch”; “build a measurement plan.”  
**Design levers:** Causal versus descriptive measures, leading versus lagging indicators, attribution limits, data cost, and decision cadence.  
**Boundary:** Not [KPI-framework]; the measurement plan includes instrumentation, collection, reporting, and action, not only the metric hierarchy.  
**Use when:** Use before campaigns, outreach, or site changes so failure points can be located rather than guessed.  
**Checklist strength:** Level A  

---

## `[KPI-framework]`

**Taxon:** Commercial Measurement → Hierarchical Performance Model  
**Commercial signature:** A small set of outcome metrics, drivers, and guardrails is organized to represent commercial success and its causes.  
**Implicit checklist:** Objective, north-star or outcome KPI, driver metrics, input metrics, guardrails, definitions, formula, owner, target, cadence, and interpretation.  
**Description cues:** “Which numbers matter and how do they connect?”; “separate outcomes, drivers, and guardrails”; “design KPIs.”  
**Design levers:** Metric hierarchy, controllability, lag, gaming, target setting, segmentation, and decision ownership.  
**Boundary:** Not [dashboard]; a KPI framework defines the measurement logic that a dashboard can display.  
**Use when:** many available metrics obscure the few causal transitions that determine commercial performance.  
**Checklist strength:** Level B  

---

## `[customer-acquisition-cost]`

**Taxon:** Commercial Measurement → Average Cost to Acquire a Customer  
**Aliases:** CAC  
**Commercial signature:** Acquisition spending is divided by new customers over a defined period and scope, with treatment of labor, overhead, and attribution stated.  
**Implicit checklist:** Period, new-customer count, marketing cost, sales cost, included labor and tools, allocation method, segment, payback context, and sensitivity.  
**Description cues:** “What does it cost to acquire one client?”; “calculate CAC”; “compare acquisition economics.”  
**Design levers:** Blended versus channel CAC, fully loaded cost, time lag, cohort, segment, and attribution.  
**Boundary:** Not [cost-per-lead]; CAC measures paying customers, not captured contacts.  
**Use when:** channel, pricing, and sales-motion choices must be evaluated against unit economics.  
**Checklist strength:** Level A  

---

## `[cost-per-lead]`

**Taxon:** Commercial Measurement → Average Cost per Captured Lead  
**Aliases:** CPL  
**Commercial signature:** Campaign or channel spend is divided by the number of leads produced under an explicit lead definition.  
**Implicit checklist:** Spend, lead count, lead definition, period, source, qualification level, exclusions, and downstream quality.  
**Description cues:** “How much does each lead cost?”; “calculate CPL.”  
**Design levers:** Lead quality, duplicate handling, attribution, organic cost allocation, period, and source.  
**Boundary:** Not [customer-acquisition-cost]; CPL stops at lead capture and can look favorable even when no customers result.  
**Use when:** Use to compare lead-generation efficiency while retaining downstream conversion measures.  
**Checklist strength:** Level A  

---

## `[return-on-ad-spend]`

**Taxon:** Commercial Measurement → Advertising Revenue Efficiency Ratio  
**Aliases:** ROAS  
**Commercial signature:** Revenue attributed to advertising is divided by advertising spend for a defined campaign, channel, and period.  
**Implicit checklist:** Ad spend, attributed revenue, attribution window, returns or cancellations, channel, campaign, margin context, and calculation.  
**Description cues:** “How much revenue came back for each ad dollar?”; “calculate ROAS.”  
**Design levers:** Attribution, revenue versus gross profit, time lag, repeat purchases, incrementality, and platform bias.  
**Boundary:** Not [return-on-investment]; ROAS is a narrower revenue-to-ad-spend ratio and does not include all costs or profit.  
**Use when:** paid media performance needs a comparable efficiency measure without confusing it with total profitability.  
**Checklist strength:** Level A  

---

## `[marketing-attribution]`

**Taxon:** Commercial Measurement → Touchpoint Contribution Assignment  
**Commercial signature:** Rules or models assign conversion, pipeline, or revenue credit to marketing interactions along the buyer journey.  
**Implicit checklist:** Outcome, touchpoint data, identity resolution, attribution window, model, channel taxonomy, account or person unit, offline touches, validation, and limitations.  
**Description cues:** “Which channels influenced the sale?”; “connect marketing activity to pipeline or revenue”; “choose attribution.”  
**Design levers:** Model choice, long sales cycles, multiple stakeholders, missing data, privacy, incrementality, and platform self-reporting.  
**Boundary:** Not [incrementality testing]; attribution allocates observed credit, while incrementality tests whether an activity caused additional outcome.  
**Use when:** budget or optimization decisions require a transparent account of how touchpoints contribute to commercial outcomes.  
**Checklist strength:** Level B  

---

## `[first-touch-attribution]`

**Taxon:** Attribution Model → Full Credit to Initial Recorded Touch  
**Commercial signature:** The first recorded marketing interaction receives all credit for the eventual conversion or revenue outcome.  
**Implicit checklist:** Outcome, first-touch definition, identity, attribution window, source taxonomy, exclusions, and reporting.  
**Description cues:** “Which channel first introduced the buyer?”; “credit the original source.”  
**Design levers:** Cookie or identity persistence, anonymous-to-known stitching, long cycles, missing offline exposure, and source normalization.  
**Boundary:** Not [last-touch-attribution]; first touch emphasizes discovery, while last touch emphasizes the final recorded interaction before conversion.  
**Use when:** the analytical question is which sources create initial awareness or entry.  
**Checklist strength:** Level A  

---

## `[last-touch-attribution]`

**Taxon:** Attribution Model → Full Credit to Final Recorded Touch  
**Commercial signature:** The final recorded marketing interaction before conversion receives all credit for the outcome.  
**Implicit checklist:** Outcome, conversion event, last eligible touch, attribution window, source taxonomy, exclusions, and reporting.  
**Description cues:** “What was the final interaction before they converted?”; “credit the closing touch.”  
**Design levers:** Direct traffic overrides, sales interactions, offline activity, window length, and channel definitions.  
**Boundary:** Not [first-touch-attribution]; last touch emphasizes conversion proximity rather than original discovery.  
**Use when:** Use for simple short journeys or operational analysis of immediate conversion paths, with limitations made explicit.  
**Checklist strength:** Level A  

---

## `[multi-touch-attribution]`

**Taxon:** Attribution Model → Distributed Credit across Multiple Touches  
**Aliases:** MTA  
**Commercial signature:** Conversion or revenue credit is distributed among several recorded interactions according to a selected rule or model.  
**Implicit checklist:** Outcome, touchpoint sequence, identity resolution, attribution window, model, weights, channel taxonomy, account aggregation, and limitations.  
**Description cues:** “Give credit to several interactions”; “model a long B2B journey”; “use linear, time-decay, U-shaped, W-shaped, or algorithmic attribution.”  
**Design levers:** Weighting model, stakeholder multiplicity, time decay, missing touches, sales activity, privacy, and interpretability.  
**Boundary:** Not [marketing-mix-modeling]; multi-touch attribution works from user or account journey data, while MMM estimates aggregate channel effects.  
**Use when:** conversion commonly follows several measurable interactions and single-touch models distort channel roles.  
**Checklist strength:** Level B  

---

## `[A-B-test]`

**Taxon:** Commercial Optimization → Controlled Two-Variant Experiment  
**Aliases:** split-test  
**Commercial signature:** Two variants are randomly exposed under a defined hypothesis so a primary outcome can be compared.  
**Implicit checklist:** Hypothesis, control, treatment, unit, randomization, audience, primary metric, guardrails, sample size, duration, analysis, and decision rule.  
**Description cues:** “Test version A against version B”; “compare two headlines or offers”; “run a controlled experiment.”  
**Design levers:** Randomization, sample size, interference, novelty, multiple testing, statistical or practical significance, and stopping rule.  
**Boundary:** Not [before-and-after comparison]; A/B testing requires concurrent controlled assignment rather than sequential observation alone.  
**Use when:** traffic or outreach volume supports a controlled choice between two materially different variants.  
**Checklist strength:** Level A  

---

## `[experiment-backlog]`

**Taxon:** Commercial Optimization → Prioritized Portfolio of Testable Ideas  
**Commercial signature:** Potential experiments are recorded and ranked by evidence, expected impact, confidence, effort, risk, and dependency.  
**Implicit checklist:** Problem, observation, hypothesis, intervention, audience, metric, expected impact, evidence, effort, risk, priority score, owner, status, and learning.  
**Description cues:** “What should we test next?”; “rank growth and conversion experiments”; “build a backlog.”  
**Design levers:** Scoring method, evidence threshold, dependency, testability, capacity, and balance across funnel stages.  
**Boundary:** Not [content-calendar]; the backlog prioritizes learning interventions rather than publication commitments.  
**Use when:** optimization ideas exceed execution capacity and must be selected systematically.  
**Checklist strength:** Level B  

---

## `[growth-experiment]`

**Taxon:** Commercial Optimization → Bounded Test of a Growth Mechanism  
**Commercial signature:** A specific acquisition, activation, conversion, retention, or referral hypothesis is tested with a defined intervention and decision rule.  
**Implicit checklist:** Growth problem, hypothesis, mechanism, audience, intervention, control or baseline, metric, guardrails, duration, owner, result, and next action.  
**Description cues:** “Try one measurable way to get more customers”; “test a channel, offer, message, or flow”; “run a growth experiment.”  
**Design levers:** Experiment rigor, speed, reversibility, channel contamination, sample size, and implementation cost.  
**Boundary:** Not [campaign]; a growth experiment is designed primarily to learn whether a mechanism works, not merely to execute promotion.  
**Use when:** uncertainty about a commercial mechanism is high and a bounded test can resolve it.  
**Checklist strength:** Level B  

---

## `[campaign-performance-report]`

**Taxon:** Commercial Measurement → Campaign Outcome and Diagnostic Readout  
**Commercial signature:** A campaign’s delivery, engagement, conversion, cost, pipeline, revenue, and learning are reported against objectives and baselines.  
**Implicit checklist:** Campaign, objective, period, audience, spend, delivery, engagement, leads, opportunities, revenue, efficiency, segment or channel breakdown, anomalies, interpretation, and actions.  
**Description cues:** “How did the campaign perform?”; “report results and what to change.”  
**Design levers:** Attribution, lag, benchmark, leading versus lagging outcomes, data quality, and recommendation threshold.  
**Boundary:** Not [marketing-dashboard]; the report is a bounded analytical deliverable with interpretation and decisions.  
**Use when:** Use after or during a campaign when stakeholders need evidence, diagnosis, and a next action.  
**Checklist strength:** Level B  

---

## `[win-loss-analysis]`

**Taxon:** Commercial Learning → Buyer-Decision Causal Analysis  
**Commercial signature:** Won, lost, and no-decision opportunities are systematically studied to identify why buyers chose, rejected, delayed, or abandoned the purchase.  
**Implicit checklist:** Opportunity sample, outcome, buyer participants, interview or record evidence, decision criteria, alternatives, value perception, price, message, sales execution, process, patterns, and actions.  
**Description cues:** “Why are deals won or lost?”; “ask buyers, not just sellers”; “analyze no-decision outcomes.”  
**Design levers:** Independent interviewing, sample bias, seller defensiveness, segment, competitor, recency, and action ownership.  
**Boundary:** Not [competitive-analysis]; win-loss analysis studies actual purchase decisions and seller execution, not only market alternatives.  
**Use when:** pipeline outcomes provide insufficient explanation for repeated conversion failure or unexpected wins.  
**Checklist strength:** Level B  

---

# XVII. Commercial Composition Patterns

Individual tokens become most useful when composed into a causal chain. Use the smallest stack that covers the actual commercial problem.

## Specialist technical consultancy: trigger-based outbound

```text
[market-segmentation]
+ [ideal-customer-profile]
+ [buying-center]
+ [sales-trigger]
+ [positioning]
+ [service-packaging]
+ [target-account-list]
+ [account-research]
+ [trigger-based-selling]
+ [sales-cadence]
+ [outreach-sequence]
+ [lead-qualification]
+ [measurement-plan]
```

Prompt shape:

> Define the best-fit account types for a specialist technical-writing and independent-review firm. Identify observable events that create immediate need, map the buying roles, package the relevant offer, build a named target-account method, and specify a trigger-based multichannel outbound sequence. Measure positive replies, qualified conversations, proposals, wins, cycle time, and disqualification reasons.

## High-intent search capture

```text
[demand-capture]
+ [paid-search]
+ [search-engine-optimization]
+ [decision-criteria]
+ [value-proposition]
+ [proof-points]
+ [conversion-path]
+ [lead-routing]
+ [marketing-attribution]
```

Use when buyers already search for the service, deliverable, deadline, or problem.

## Authority-led inbound for a technical service

```text
[voice-of-customer]
+ [content-strategy]
+ [thought-leadership]
+ [content-marketing]
+ [search-engine-optimization]
+ [lead-magnet]
+ [nurture-sequence]
+ [sales-qualified-lead]
```

Use when the seller can demonstrate rare expertise through durable, discoverable material.

## Referral and professional-partner channel

```text
[stakeholder-map]
+ [partner-marketing]
+ [referral-marketing]
+ [capabilities-statement]
+ [sales-play]
+ [lead-routing]
+ [marketing-sales-SLA]
```

Use for patent firms, grant consultants, engineering firms, accelerators, accountants, attorneys, or other adjacent professionals whose trust can transfer.

## Named-account pursuit

```text
[ideal-customer-profile]
+ [target-account-list]
+ [account-tiering]
+ [buying-center]
+ [account-research]
+ [account-based-marketing]
+ [account-based-prospecting]
+ [account-plan]
+ [mutual-action-plan]
```

Use when a small account set supports high research and personalization cost.

## Productized service launch

```text
[jobs-to-be-done]
+ [productized-service]
+ [tiered-pricing]
+ [risk-reversal]
+ [positioning-statement]
+ [messaging-framework]
+ [go-to-market-strategy]
+ [direct-response-campaign]
+ [conversion-path]
+ [A-B-test]
```

Use when a service has fixed scope, price, intake, turnaround, and repeatable fulfillment.

## Founder-led consultative sales

```text
[sales-led-growth]
+ [consultative-selling]
+ [discovery-call]
+ [qualification-guide]
+ [proposal]
+ [follow-up-sequence]
+ [sales-pipeline]
+ [win-loss-analysis]
```

Use when trust and diagnostic expertise are part of what the customer buys.

---

# XVIII. Commercial Prompt Grammar

Use this structure for a refined commercial task:

```text
COMMERCIAL OBJECT
Define the product, service, site, or capability being sold.
Preserve its actual scope, evidence, capacity, price constraints, and prohibited claims.

MARKET
Apply [MARKET TOKENS] to identify and prioritize the commercial domain.
State selection criteria, evidence, assumptions, exclusions, and rejected alternatives.

BUYER AND DEMAND
Apply [BUYER TOKENS] and [DEMAND TOKENS].
Separate account fit, buyer role, buying group, job, pain, trigger, intent, criteria, and objection.

MEANING AND OFFER
Apply [POSITIONING / MESSAGE / OFFER TOKENS].
Map every commercial claim to proof and every package to explicit scope, price logic, and risk boundary.

MOTION AND CHANNEL
Apply [GTM / SALES MOTION / CHANNEL TOKENS].
Tie each channel to one buyer state, one objective, one required asset, one conversion action, and one economic test.

EXECUTION
Apply [PROSPECTING / OUTREACH / CAMPAIGN / ENABLEMENT TOKENS].
Specify owners, sequence, timing, personalization variables, response branches, handoffs, and stop conditions.

PIPELINE
Apply [QUALIFICATION / LIFECYCLE / PIPELINE TOKENS].
Define entry, advancement, recycling, rejection, ownership, and forecast rules.

MEASUREMENT
Apply [MEASUREMENT TOKENS].
Define causal questions, metrics, formulas, sources, baselines, targets, attribution limits, and decision thresholds.

EVIDENCE
Return a commercial execution manifest mapping every inferred obligation to the output section that satisfies it.
```

## Refined Prompt Example: Technical Writing Site

```text
Develop a [sales-led-growth] [go-to-market-strategy] for a specialist
technical-writing and independent technical-review website.

Begin with [market-segmentation] and [STP-framework]. Define the highest-priority
[ideal-customer-profile], its [buying-center], relevant [jobs-to-be-done],
[decision-criteria], predictable objections, and observable [sales-trigger] events.

Create the [positioning-statement], [value-proposition], [messaging-framework],
[proof-points], and [service-packaging]. Do not invent customers, outcomes,
credentials, or proof.

Select the appropriate [sales-motion] and [channel-strategy]. Produce a
[prospecting-plan], [target-account-list] construction method, [account-research]
standard, [trigger-based-selling] logic, [sales-cadence], and [outreach-sequence].

Define the supporting [sales-playbook], [discovery-call-guide],
[qualification-guide], [proposal] structure, [conversion-path], [sales-pipeline],
and [marketing-sales-SLA].

Return a [measurement-plan] covering account coverage, delivery, positive reply,
qualified conversation, proposal, win, revenue, acquisition cost, sales-cycle time,
and disqualification reason.

Tie every tactic to a defined buyer, trigger, message, proof item, call to action,
metric, owner, and stop condition. Reject channels whose economics or access logic
do not fit the offer. Separate evidence, inference, assumption, and recommendation.
```

---

# XIX. Commercial Execution Manifest

## Definition

A `[commercial-execution-manifest]` is the machine-readable evidence artifact produced after token inference and prompt refinement.

It should contain:

```yaml
original_request: exact user request
commercial_object: product, service, site, or capability
inferred_tokens:
  - token: canonical bracketed token
    inferred_from: exact phrase or described mechanics
    confidence: high | medium | low
    obligations: latent checklist activated by the token
    exclusions: near-neighbor terms rejected
assumptions:
  - explicit assumption required to complete the task
required_inputs:
  - missing fact that materially affects the output
output_sections:
  - section mapped to token obligations
measurement:
  - metric, definition, source, and decision rule
residual_ambiguity:
  - unresolved issue and chosen default
```

## Prompt Shape

> Infer the smallest sufficient commercial token stack. Return the refined prompt and a `[commercial-execution-manifest]` showing how each phrase in the original request produced each token, obligation, exclusion, assumption, and output section.

---

# XX. Semantic Compiler Inference Rules

1. **Infer mechanics before vocabulary.** Translate described behavior into the recognized professional term even when the user does not know its name.
2. **Prefer the narrowest sufficient token.** Use `[sales-cadence]` for timing and touch rhythm, not the broader `[outbound-sales]` unless the motion itself is requested.
3. **Preserve causal order.** Market and buyer choices precede positioning; positioning precedes messaging; offer and motion precede channel tactics; measurement is defined before execution.
4. **Separate account from person.** Use `[ideal-customer-profile]` for organizations and `[buyer-persona]` for individuals.
5. **Separate need creation from need capture.** Use `[demand-generation]` for developing awareness and preference; use `[demand-capture]` for active existing intent.
6. **Separate buyer progress from seller management.** Use `[buyer-journey]` for the buyer’s decision work and `[sales-pipeline]` for active deal control.
7. **Separate evidence generation from message production.** `[voice-of-customer]`, `[competitive-analysis]`, and `[proof-points]` precede claims and copy.
8. **Do not stack incompatible motions without a declared interface.** A low-price self-service product and a high-touch enterprise sale require different conversion systems.
9. **Do not infer proof.** Tokens can require evidence but never authorize invented customers, traction, credentials, results, or testimonials.
10. **Treat frameworks as scoped tools.** Do not apply `[MEDDPICC]` to a simple flat-rate service merely because it sounds sophisticated.
11. **Resolve aliases to canonical tokens.** Record the user’s language and the canonical term in the interpretation trace.
12. **Emit obligations, not labels alone.** A refined prompt must expand what each inferred token requires.
13. **State material assumptions.** When the offer, buyer, geography, capacity, or price is unknown, choose an explicit default only where it does not change the core task.
14. **Retain negative instructions.** Excluded markets, channels, claims, or sales behaviors remain binding after refinement.
15. **Select downstream artifacts from the coding manual.** Commercial tokens define their strategic contents; artifact tokens define their implemented shape.

---

# XXI. Diagnostic Questions

Before compiling a commercial prompt, answer:

1. What exactly is being sold?
2. What is fixed about scope, price, delivery, capacity, and evidence?
3. Is the task market selection, demand creation, demand capture, prospecting, conversion, or optimization?
4. Is the unit of selection a market segment, account, person, opportunity, or customer?
5. Which job, pain, trigger, or buying signal creates relevance?
6. Who uses, influences, approves, pays for, and can block the purchase?
7. What alternatives and status quo does the buyer compare?
8. What must the buyer believe, and what evidence can support it?
9. What sales motion fits the deal value, complexity, volume, and trust requirement?
10. Which channels provide access to that buyer in that state?
11. What exact action constitutes conversion at each stage?
12. How are bad-fit contacts excluded or recycled?
13. What owner, sequence, timing, and stop condition govern outreach?
14. What leading, intermediate, and revenue outcomes will be measured?
15. What evidence distinguishes failure of targeting, message, offer, channel, or sales execution?

If those answers are unavailable:

> Infer the narrowest professionally conventional structure, state every assumption, separate missing facts from analytical conclusions, and do not fabricate market evidence or proof.

---

# XXII. Failure Modes

## 1. Token as buzzword

“Use ABM, thought leadership, omnichannel, and MEDDPICC” without the required account set, buying group, content, orchestration, or complex deal process.

Fix: expand every token into obligations and remove any token that does not materially alter the task.

## 2. Tactics before market selection

The agent recommends SEO, LinkedIn, cold email, and paid ads before identifying the target market or buyer.

Fix: require `[STP-framework]`, `[ideal-customer-profile]`, or another explicit selection construct first.

## 3. Persona substituted for ICP

A fictional individual is used where organization-level fit and buying conditions are required.

Fix: separate `[ideal-customer-profile]`, `[buyer-persona]`, and `[buying-center]`.

## 4. Message before positioning

The agent produces headlines and cold emails before deciding the category, target, alternative, differentiated value, and proof.

Fix: require `[positioning-statement]` and `[messaging-framework]` before copy artifacts.

## 5. Capabilities substituted for value

The output lists services, technologies, or credentials but never states the buyer outcome or why it matters.

Fix: use `[value-proposition]` and `[jobs-to-be-done]`.

## 6. Generic channel stacking

The plan recommends every common channel with no role, economic test, resource requirement, or stop condition.

Fix: use `[channel-strategy]`; bind each channel to one audience, state, objective, asset, conversion, metric, and decision rule.

## 7. Demand generation and capture conflated

Educational content and high-intent search are evaluated as though they produce results on the same timeline.

Fix: distinguish `[demand-generation]` from `[demand-capture]`.

## 8. Lead generation treated as revenue

Cheap contacts are declared successful without qualification, opportunity, win, or acquisition-cost evidence.

Fix: connect `[lead-generation]` to `[lead-qualification]`, `[sales-pipeline]`, and `[customer-acquisition-cost]`.

## 9. Sales funnel and pipeline conflated

Aggregate conversion stages are used to manage individual deals, or pipeline stages are mistaken for buyer psychology.

Fix: use `[sales-funnel]` and `[sales-pipeline]` only for their proper units.

## 10. Cold outreach without relevance

The agent produces generic personalization, excessive touch counts, or an unbounded sequence with no trigger or stop rule.

Fix: require `[account-research]`, `[sales-trigger]`, `[sales-cadence]`, and explicit suppression conditions.

## 11. Buying committee collapsed to one title

“Contact the CEO” is asserted without mapping users, technical evaluators, economic buyers, counsel, procurement, or internal champions.

Fix: use `[buying-center]` and `[stakeholder-map]`.

## 12. Content without distribution or conversion

A calendar is produced without a target audience, search or channel access, CTA, lead capture, or sales handoff.

Fix: connect `[content-strategy]` to `[channel-strategy]` and `[conversion-path]`.

## 13. Invented proof

The agent fills case studies, testimonials, conversion rates, market size, credentials, or client outcomes with plausible fiction.

Fix: `[proof-points]` may only map supplied or externally verified evidence. Mark unsupported proof as a required dependency.

## 14. Enterprise framework theater

A simple professional service receives a complex qualification bureaucracy that increases friction without improving decisions.

Fix: choose the lightest framework whose obligations match the sale.

## 15. Attribution theater

The plan claims precise channel causality from incomplete journey data or platform-reported conversions.

Fix: state model assumptions, missing touchpoints, identity limits, and where only directional evidence exists.

## 16. Activity metrics without causal transitions

Emails sent, posts published, and impressions are reported without replies, qualified conversations, proposals, wins, revenue, or cost.

Fix: use a `[KPI-framework]` connecting inputs to intermediate and commercial outcomes.

## 17. No negative targeting

Every possible buyer is retained, producing weak messages and wasted sales capacity.

Fix: define exclusion criteria with `[negative-buyer-persona]`, ICP disqualifiers, and lead disposition rules.

## 18. No learning loop

The plan executes indefinitely without win-loss evidence, experiment prioritization, or stop conditions.

Fix: require `[win-loss-analysis]`, `[experiment-backlog]`, and explicit decision thresholds.

## 19. Over-stacking

Too many overlapping tokens create redundant analysis and contradictory obligations.

Fix: select one primary token per required decision, add a near-neighbor only when its distinct output is needed, and document the boundary.

## 20. Refined prompt loses user constraints

The compiler adds professional structure but silently removes the user’s budget, timing, tone, prohibited channels, evidence limits, or operating capacity.

Fix: preserve original constraints as authoritative inputs and show them in the execution manifest.

---

# XXIII. Upgrade Map

```text
market my technical writing site
→ develop a [go-to-market-strategy] using [STP-framework], [positioning], [service-packaging], [channel-strategy], and [measurement-plan]

find the customers most likely to buy
→ define an [ideal-customer-profile], [sales-trigger], [target-account-list], and [account-tiering]

figure out who at the company to contact
→ map the [buying-center] and [stakeholder-map]

find companies that need this right now
→ use [sales-trigger], [intent-data], [buying-signal], [account-research], and [trigger-based-selling]

write cold outreach
→ create [cold-email] within a [sales-cadence] and [outreach-sequence], grounded in [account-research]

follow up without being annoying
→ define a [follow-up-sequence] with channel spacing, new value per touch, response branches, suppression, and stop rules

get traffic from Google
→ choose between [paid-search], [search-engine-optimization], or both according to active demand, time horizon, and economics

get leads
→ choose [lead-generation], [demand-capture], or [demand-generation] according to whether the market already has intent

make the site explain what we do
→ establish [positioning], [value-proposition], [messaging-hierarchy], and [proof-points] before implementing the [homepage]

make the services easier to buy
→ apply [service-packaging], [productized-service], [tiered-pricing], and [conversion-path]

use small jobs to win bigger clients
→ apply [land-and-expand], [offer-ladder], [account-plan], and expansion triggers

get referrals from adjacent professionals
→ build [partner-marketing], [referral-marketing], a [capabilities-statement], and a referral [sales-play]

publish content that brings clients
→ create [content-strategy], [thought-leadership], [content-marketing], distribution, and a [conversion-path]

track sales properly
→ define [lifecycle-stage], [lead-routing], [sales-pipeline], [sales-forecast], and [KPI-framework]

stop wasting time on bad leads
→ define ICP disqualifiers, [negative-buyer-persona], [lead-qualification], and explicit dispositions

know why there are no conversions
→ instrument a [measurement-plan], inspect the [sales-funnel], perform [win-loss-analysis], and create an [experiment-backlog]

compare two landing-page messages
→ ground both in one [positioning-statement], then run an [A-B-test] with a primary conversion and guardrails

prepare the seller to handle objections
→ perform [objection-analysis], build an [objection-handling-guide], and map claims to [proof-points]
```

---

# XXIV. Cross-Manual Composition

Commercial tokens define the market and revenue logic. Other manuals define the implementation, execution, authority, and completion state.

## Commercial website

```text
COMMERCIAL
[positioning] + [messaging-framework] + [service-packaging] + [conversion-path]

ARTIFACT
[company-homepage] + [case-study] + [pricing-page] + [intake-flow]

RUNTIME
[event-trigger] + [lead-routing] + [audit-journal]

AUTHORITY
[canonical-reference] + [single-source-of-truth]

BOUNDARY
[production-ready] + [sales-ready] + [citation-audited]
```

## Trigger-based outreach system

```text
COMMERCIAL
[ideal-customer-profile] + [sales-trigger] + [target-account-list]
+ [sales-cadence] + [outreach-sequence]

ARTIFACT
[crm-pipeline] + [review-queue] + [analytics-workbench]

RUNTIME
[event-driven-runtime] + [context-assembler] + [workflow-runtime]
+ [approval-gate] + [interpretation-trace]

BOUNDARY
[operationally-ready] + [auditable] + [handoff-ready]
```

## Commercial planning agent

```text
ARTIFACT
[agent] + [planner] + [evaluation-harness]

COMMERCIAL
all relevant tokens inferred from this manual

RUNTIME
[semantic-prompt-compiler] + [intent-resolver] + [ontology-mapper]
+ [token-stack-resolver] + [obligation-expander]
+ [ambiguity-gate] + [output-validator]
+ [prompt-provenance-manifest]

BOUNDARY
[grounded] + [citation-audited] + [prompt-regression-tested]
```

---

# XXV. Compact Secondary Commercial Registry

These are recognized professional terms that can be added when their narrower mechanics materially affect the task. They are not expanded in the primary registry to avoid uncontrolled scope.

## Market and research

`[PESTLE-analysis]`, `[Porters-five-forces]`, `[category-analysis]`, `[market-map]`, `[perceptual-map]`, `[whitespace-analysis]`, `[conjoint-analysis]`, `[willingness-to-pay-research]`, `[brand-tracking]`, `[social-listening]`, `[customer-interview]`, `[problem-interview]`

## Buyer and demand

`[user-persona]`, `[proto-persona]`, `[empathy-map]`, `[buying-committee-map]`, `[economic-buyer]`, `[technical-buyer]`, `[user-buyer]`, `[champion]`, `[mobilizer]`, `[customer-profile]`, `[RFM-segmentation]`, `[outcome-driven-innovation]`

## Positioning and message

`[brand-promise]`, `[brand-narrative]`, `[category-narrative]`, `[message-map]`, `[elevator-pitch]`, `[talking-points]`, `[tagline]`, `[brand-voice]`, `[tone-of-voice]`, `[frequently-asked-questions]`

## Offer and pricing

`[fixed-fee-pricing]`, `[hourly-pricing]`, `[retainer]`, `[subscription-pricing]`, `[usage-based-pricing]`, `[cost-plus-pricing]`, `[penetration-pricing]`, `[price-skimming]`, `[price-fence]`, `[good-better-best]`, `[guarantee]`, `[pilot-offer]`

## Go-to-market and selling motions

`[founder-led-sales]`, `[inside-sales]`, `[field-sales]`, `[channel-sales]`, `[partner-led-growth]`, `[product-led-growth]`, `[community-led-growth]`, `[customer-led-growth]`, `[enterprise-sales]`, `[transactional-sales]`, `[relationship-selling]`, `[challenger-sale]`, `[SPIN-selling]`

## Channels

`[organic-social]`, `[direct-mail]`, `[affiliate-marketing]`, `[influencer-marketing]`, `[sponsorship]`, `[webinar-marketing]`, `[trade-show-marketing]`, `[retargeting]`, `[display-advertising]`, `[local-search]`, `[marketplace-distribution]`, `[reseller-channel]`

## Prospecting and outreach

`[sales-intelligence]`, `[contact-enrichment]`, `[data-enrichment]`, `[warm-introduction]`, `[referral-prospecting]`, `[named-account-strategy]`, `[voicemail-script]`, `[breakup-email]`, `[personalization]`, `[personalization-at-scale]`, `[permission-based-opener]`

## Campaign and content

`[launch-campaign]`, `[email-campaign]`, `[search-campaign]`, `[webinar-campaign]`, `[nurture-campaign]`, `[brand-awareness-campaign]`, `[product-launch-plan]`, `[content-calendar]`, `[content-pillar]`, `[topic-cluster]`, `[content-brief]`, `[content-audit]`, `[content-repurposing]`

## Sales enablement and proof

`[sales-one-pager]`, `[sales-deck]`, `[pitch-deck]`, `[demo]`, `[demo-script]`, `[ROI-calculator]`, `[business-case]`, `[reference-call]`, `[proof-of-concept]`, `[pilot]`, `[trial]`, `[proposal-template]`, `[statement-of-work]`, `[customer-reference-program]`

## Qualification and revenue operations

`[SPICED]`, `[SPIN]`, `[Sandler]`, `[GPCTBA-CI]`, `[ANUM]`, `[FAINT]`, `[SCOTSMAN]`, `[sales-accepted-lead]`, `[product-qualified-lead]`, `[opportunity-stage]`, `[pipeline-review]`, `[deal-review]`, `[revenue-operations]`, `[sales-operations]`, `[marketing-operations]`

## Measurement and experimentation

`[conversion-rate]`, `[response-rate]`, `[positive-reply-rate]`, `[meeting-booked-rate]`, `[show-rate]`, `[proposal-rate]`, `[win-rate]`, `[sales-cycle]`, `[lifetime-value]`, `[LTV-CAC-ratio]`, `[CAC-payback-period]`, `[return-on-investment]`, `[incrementality-test]`, `[holdout-test]`, `[lift-study]`, `[marketing-mix-modeling]`, `[cohort-analysis]`, `[funnel-analysis]`

---

# XXVI. Highest-Value Commercial Token Set

For maximum semantic leverage in a general commercial prompt compiler:

```text
[market-analysis]
[market-segmentation]
[STP-framework]
[target-market]
[beachhead-market]
[ideal-customer-profile]
[buyer-persona]
[buying-center]
[target-account-list]
[voice-of-customer]
[jobs-to-be-done]
[sales-trigger]
[decision-criteria]
[positioning]
[positioning-statement]
[value-proposition]
[messaging-framework]
[proof-points]
[service-packaging]
[productized-service]
[pricing-strategy]
[go-to-market-strategy]
[sales-motion]
[consultative-selling]
[account-based-marketing]
[outbound-sales]
[demand-generation]
[demand-capture]
[channel-strategy]
[paid-search]
[content-marketing]
[partner-marketing]
[sales-prospecting]
[account-research]
[trigger-based-selling]
[sales-cadence]
[outreach-sequence]
[discovery-call]
[campaign-brief]
[content-strategy]
[sales-playbook]
[qualification-guide]
[conversion-path]
[lead-qualification]
[lead-scoring]
[sales-funnel]
[sales-pipeline]
[marketing-sales-SLA]
[measurement-plan]
[KPI-framework]
[marketing-attribution]
[A-B-test]
[experiment-backlog]
[win-loss-analysis]
```

---

# XXVII. Source Discipline and Provenance

The manual’s local contribution is taxonomy, canonical token syntax, boundaries, inference cues, and checklist expansion. The underlying professional terms are attested in established practice.

Primary source families used to validate terminology and distinctions include:

- American Marketing Association definitions and professional toolkits
- established segmentation–targeting–positioning literature
- organizational buying-center and decision-making-unit literature
- product-marketing positioning and messaging practice
- Salesforce and HubSpot sales, pipeline, prospecting, cadence, lead, and enablement usage
- LinkedIn B2B buying-committee and social-selling terminology
- established account-based marketing practice
- MEDDIC / MEDDPICC and BANT qualification methodology
- professional advertising creative-brief, media-plan, campaign, and attribution practice
- professional-services packaging, pricing, qualification, and proposal practice
- controlled experimentation and commercial analytics practice

A future token should enter the primary registry only after confirming:

1. the exact term exists outside AI prompting;
2. practitioners use it with a recognizable purpose;
3. it carries a multi-part latent output contract;
4. its near-neighbor boundaries can be stated;
5. ordinary-language mechanics can reliably identify it;
6. it materially improves the refined prompt.

Final rule:

> **A valid commercial token does not merely sound like marketing. It names the professionally recognized construct by which a market is selected, a buyer is understood, an offer is interpreted, demand is reached, a sale advances, or commercial performance is measured.**
