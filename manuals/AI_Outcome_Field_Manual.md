---
manual: AI Outcome Field Manual
subtitle: Semantic Macros for Outcome-Based Strategic Execution and Benefits Realization
version: 1.0
schema_version: 1.0
token_layer: outcome
canonical_token_style: bracketed-kebab-case
entry_fields:
  - token
  - aliases
  - taxon
  - outcome_signature
  - implicit_checklist
  - description_cues
  - decision_levers
  - boundary
  - use_when
  - checklist_strength
---

# AI Outcome Field Manual

## Semantic Macros for Outcome-Based Strategic Execution and Benefits Realization

### Purpose

The *AI Coding Field Manual* names the artifact and functional system to create. The *AI Runtime Field Manual* names how work proceeds while active. The *AI Boundary State Field Manual* names what must be true before responsibility transfers. The *AI Commercial Field Manual* names how an offering reaches and converts a market.

This manual adds the executive layer:

> **Outcome tokens tell an AI what change must exist outside the act of execution, how that change is accepted, which constraints govern it, what causal path can produce it, how work is prioritized by expected contribution, how benefits are realized and sustained, and who has authority to redirect or accept the result.**

These tokens are not synonyms for goals, tasks, deliverables, milestones, or metrics. They are established terms from results-based management, programme and portfolio management, benefits management, evaluation, causal inference, decision analysis, operations research, public policy, engineering management, and organizational governance.

The square-bracket notation and kebab-case normalization are local machine syntax. The underlying professional terms pre-exist this manual.

This manual is designed for a semantic prompt compiler. A user states an intended result in ordinary language. The compiler resolves the most precise outcome constructs, expands their latent obligations, identifies missing acceptance and causal terms, and recompiles the request into an outcome contract that can govern planning and execution.

Examples:

- “Get the redesigned site live and make it produce qualified inquiries.” → `[target-state]` + `[target-outcome]` + `[external-effect]` + `[outcome-criterion]` + `[qualifying-event]`
- “Reach $30,000 in collected revenue without spending more than $4,000.” → `[business-result]` + `[realization-threshold]` + `[budget-constraint]` + `[completion-proof]`
- “Choose the work most likely to cause the result soonest.” → `[expected-outcome-contribution]` + `[probability-of-realization]` + `[time-to-outcome]` + `[bottleneck-contribution]`
- “Show how this prototype produces the measured physical effect.” → `[causal-mechanism]` + `[intervention]` + `[counterfactual]` + `[verification-method]` + `[attribution-boundary]`
- “Keep the intended benefit intact when evidence invalidates the current plan.” → `[assumption-invalidation]` + `[evidence-triggered-reallocation]` + `[outcome-preserving-replanning]`

---

# I. Core Model

## Executive Gravity

A term has **executive gravity** when naming it materially reorganizes the work around an externally realized result rather than around completion of activities or production of artifacts.

A high-gravity outcome token does at least one of the following:

- fixes the state change that must occur;
- distinguishes an output from its external effect;
- establishes the evidence required for acceptance;
- identifies a causal dependency or mechanism;
- turns a limitation into a binding planning constraint;
- ranks work by expected contribution to realization;
- assigns accountable ownership for the result or benefit;
- triggers replanning when evidence breaks the assumed causal path.

The governing question is not “What work should be done?” It is:

> **What must become observably true, for whom, by what causal path, within which constraints, and under whose acceptance authority?**

## The Complete Outcome Prompt Stack

### 1. Outcome specification — what change is sought

Examples: `[target-outcome]`, `[target-state]`, `[present-state]`, `[state-transition]`, `[external-effect]`, `[business-result]`

### 2. Value and ownership — why the change matters and to whom

Examples: `[benefit]`, `[disbenefit]`, `[outcome-owner]`, `[beneficiary]`

### 3. Acceptance — what makes the result count

Examples: `[outcome-criterion]`, `[acceptance-condition]`, `[qualifying-event]`, `[evidence-standard]`, `[realization-threshold]`, `[completion-proof]`

### 4. Constraints — what bounds the feasible strategy

Examples: `[time-constraint]`, `[budget-constraint]`, `[capacity-constraint]`, `[authority-constraint]`, `[quality-floor]`, `[guardrail]`

### 5. Causal decomposition — what must become true along the path

Examples: `[outcome-tree]`, `[results-chain]`, `[impact-pathway]`, `[theory-of-change]`, `[causal-dependency]`, `[intermediate-outcome]`

### 6. Contribution and causality — why the intervention should produce the result

Examples: `[causal-contribution]`, `[causal-mechanism]`, `[intervention]`, `[counterfactual]`, `[attribution]`, `[confounder]`

### 7. Outcome-oriented prioritization — what deserves resources first

Examples: `[expected-outcome-contribution]`, `[probability-of-realization]`, `[time-to-outcome]`, `[value-at-stake]`, `[bottleneck-contribution]`, `[opportunity-cost]`

### 8. Evidence — what is observed before and after realization

Examples: `[input]`, `[activity]`, `[output]`, `[leading-indicator]`, `[lagging-indicator]`, `[proxy-measure]`, `[countermetric]`

### 9. Benefits realization — how value is secured after delivery

Examples: `[benefit-profile]`, `[realization-plan]`, `[benefit-owner]`, `[benefit-dependency]`, `[sustained-benefit]`, `[post-implementation-verification]`

### 10. Adaptation and governance — how authority responds to evidence

Examples: `[evidence-triggered-reallocation]`, `[causal-learning]`, `[recovery-action]`, `[outcome-preserving-replanning]`, `[decision-rights]`, `[exception-threshold]`, `[acceptance-authority]`

The compact grammar is:

```text
Establish [PRESENT STATE].
Define [TARGET OUTCOME] and [TARGET STATE] for [BENEFICIARY].
Express the required [STATE TRANSITION], [EXTERNAL EFFECT], and [BENEFIT].
Assign [OUTCOME OWNER] and [BENEFIT OWNER].

Accept realization only when [OUTCOME CRITERIA] and [ACCEPTANCE CONDITIONS] are met,
shown by [QUALIFYING EVENT], [EVIDENCE STANDARD], [VERIFICATION METHOD],
[REALIZATION THRESHOLD], and [COMPLETION PROOF].

Operate within [CONSTRAINTS], [QUALITY FLOOR], [NON-NEGOTIABLE CONDITIONS], and [GUARDRAILS].
Decompose through [OUTCOME TREE / RESULTS CHAIN / THEORY OF CHANGE].
State [NECESSARY / SUFFICIENT / ENABLING CONDITIONS] and [CAUSAL DEPENDENCIES].

Prioritize by [EXPECTED OUTCOME CONTRIBUTION], [PROBABILITY OF REALIZATION],
[TIME TO OUTCOME], [VALUE AT STAKE], [BOTTLENECK CONTRIBUTION], and [OPPORTUNITY COST].

Track [LEADING INDICATORS], [LAGGING INDICATORS], [PROXY MEASURES], and [COUNTERMETRICS].
Reallocate or replace interventions when [ASSUMPTIONS] fail while preserving the target outcome.
Return an [OUTCOME EXECUTION MANIFEST] and [COMPLETION PROOF].
```

## Outcome Causal Stack

```text
PRESENT STATE
    ↓ intervention acts on
STATE TRANSITION
    ↓ produces
OUTPUT / CAPABILITY
    ↓ used or adopted under enabling conditions
INTERMEDIATE OUTCOME
    ↓ propagates through causal dependencies
FINAL OUTCOME / EXTERNAL EFFECT
    ↓ creates positive or negative value for stakeholders
BENEFIT / DISBENEFIT
    ↓ verified against
OUTCOME CRITERIA / REALIZATION THRESHOLD
    ↓ accepted by
ACCEPTANCE AUTHORITY
    ↓ sustained through
BENEFIT OWNERSHIP / POST-IMPLEMENTATION VERIFICATION
```

An output can exist without an outcome. An outcome can occur without producing the intended benefit. A benefit can appear temporarily without being sustained. Completion of execution therefore does not establish benefits realization.

---

# II. Qualification Rule

A phrase qualifies as an outcome token when it has all or most of these properties:

1. **It is an attested professional term.** It appears in results management, evaluation, benefits management, strategy execution, programme management, causal analysis, decision science, engineering, or governance practice.
2. **It changes the executive shape of the task.** Naming it alters what is planned, prioritized, measured, accepted, or governed.
3. **It refers to realized change rather than effort alone.** The term helps distinguish resources, activities, artifacts, capabilities, outcomes, impacts, and benefits.
4. **It implies several coupled obligations.** `[target-outcome]` requires subject, direction of change, beneficiary, timeframe, baseline, target, and evidence—not merely an aspiration.
5. **It has a causal or decision role.** The term identifies where something sits in the path from intervention to value or in the authority structure governing that path.
6. **It has recognizable near-neighbors.** `[output]` is not `[outcome]`; `[attribution]` is not `[causal-contribution]`; `[benefit-owner]` is not `[outcome-owner]`.
7. **Its completeness can be inspected.** A practitioner can identify missing thresholds, baselines, dependencies, evidence, owners, or boundaries.
8. **It can be inferred from ordinary-language mechanics.** “The redesign counts only after a non-test customer pays” resolves to a `[qualifying-event]` and `[completion-proof]` without the user naming them.
9. **It remains useful across domains.** The same token can govern a website, sales motion, policy intervention, research programme, or experimental prototype.
10. **Naming it causes omitted executive work to appear.** The token expands a vague objective into a latent professional contract.

## Canonicalization Rule

- spaces and slashes become hyphens;
- common acronyms retain uppercase letters;
- aliases map to one canonical token unless their obligations differ materially;
- “benefits realization” uses the American spelling in the manual title and token IDs, while “benefits realisation” remains a recognized alias;
- logical terms retain their established names rather than being rebranded as project language.

Examples:

```text
benefits realisation plan      → [realization-plan]
key performance indicator     → [KPI] only when a named key measure is intended
post-implementation review    → [post-implementation-verification] when proof of benefit is the purpose
necessary and sufficient      → [necessary-condition] + [sufficient-condition]
```

## Excluded by Default

These phrases are too broad, subjective, or weakly causal on their own:

`goal`, `success`, `impactful`, `high impact`, `maximize`, `optimize`, `priority`, `urgent`, `ASAP`, `aggressive`, `important`, `strategic`, `deliver value`, `move the needle`, `results-driven`, `finish`, `make progress`, `KPI`, `milestone`, `metric`, `ROI-positive`

Useful upgrades:

- “achieve the goal” → `[target-outcome]` + `[outcome-criterion]` + `[completion-proof]`
- “get the site live” → `[target-state]` + `[state-transition]` + `[acceptance-condition]`
- “make sales” → `[business-result]` + `[qualifying-event]` + `[realization-threshold]` + `[attribution-boundary]`
- “prioritize ruthlessly” → `[expected-outcome-contribution]` + `[time-to-outcome]` + `[bottleneck-contribution]` + `[opportunity-cost]`
- “track progress” → `[intermediate-outcome]` + `[leading-indicator]` + `[lagging-indicator]` + `[countermetric]`
- “prove it worked” → `[counterfactual]` + `[verification-method]` + `[evidence-standard]` + `[completion-proof]`
- “adapt the plan” → `[assumption-invalidation]` + `[evidence-triggered-reallocation]` + `[outcome-preserving-replanning]`
- “realize the benefits” → `[benefit-profile]` + `[realization-plan]` + `[benefit-owner]` + `[post-implementation-verification]`

---

# III. Outcome Checklist Strength

## Level A — Formal Logical, Causal, or Evaluation Constructs

Examples: `[necessary-condition]`, `[sufficient-condition]`, `[counterfactual]`, `[confounder]`, `[attribution]`, `[evidence-standard]`, `[verification-method]`

These have the strongest constraint when variables, populations, comparison conditions, methods, and decision rules are named.

## Level B — Established Results and Benefits Management Constructs

Examples: `[results-chain]`, `[theory-of-change]`, `[benefit-profile]`, `[realization-plan]`, `[benefit-owner]`, `[post-implementation-verification]`

These have strong institutional priors but require a named programme, beneficiary, baseline, timeframe, and governance environment.

## Level C — Executive and Practitioner Constructs

Examples: `[target-state]`, `[value-at-stake]`, `[bottleneck-contribution]`, `[dominance]`, `[outcome-preserving-replanning]`, `[acceptance-authority]`

These are powerful when the decision, objective hierarchy, feasible alternatives, and evidence thresholds are explicit.

---

# IV. Class I — Outcome Specification

These tokens define the change itself: the starting condition, destination, affected subject, value consequence, and accountable parties.
---

## `[target-outcome]`

**Aliases:** `desired outcome`, `intended outcome`  
**Taxon:** Outcome Specification → Intended External Change  
**Outcome signature:** A defined change in behavior, condition, performance, or environment that execution is intended to cause.  
**Implicit checklist:** Affected subject or population, direction of change, baseline, target magnitude, beneficiary, timeframe, exclusions, and acceptance evidence.  
**Description cues:** what must actually happen; the result outside the work; the change that justifies execution  
**Decision levers:** scope, magnitude, population, horizon, and tolerance  
**Boundary:** Not `[target-state]`; an outcome expresses change or effect, while a state expresses the condition that must hold.  
**Use when:** The task must be governed by a realized change rather than by delivery of an artifact.  
**Checklist strength:** Level B
---

## `[target-state]`

**Aliases:** `desired state`, `future state`, `to-be state`  
**Taxon:** Outcome Specification → Required End Condition  
**Outcome signature:** A bounded configuration of observable conditions that must hold at the decision or acceptance point.  
**Implicit checklist:** State variables, required values or ranges, timeframe, persistence requirement, environment, owner, and acceptance authority.  
**Description cues:** what must be true at the end; the system or organization in its required condition  
**Decision levers:** state dimensions, tolerances, duration, and environment  
**Boundary:** Not `[target-outcome]`; a target state can be reached without proving that the intended causal effect or benefit occurred.  
**Use when:** Success is best represented as a condition vector rather than as a narrative objective.  
**Checklist strength:** Level B
---

## `[present-state]`

**Aliases:** `current state`, `as-is state`, `baseline state`  
**Taxon:** Outcome Specification → Observed Starting Condition  
**Outcome signature:** The evidence-backed condition from which change is measured and strategy begins.  
**Implicit checklist:** Observation date, state variables, measurement method, uncertainty, existing trajectory, constraints, active interventions, and data gaps.  
**Description cues:** where things stand now; what is already true; starting configuration  
**Decision levers:** measurement recency, granularity, and uncertainty  
**Boundary:** Not a retrospective description or complaint; it must support comparison with the target state.  
**Use when:** Planning requires a factual baseline and must avoid treating assumptions about the current condition as evidence.  
**Checklist strength:** Level B
---

## `[state-transition]`

**Aliases:** `transition`, `change transition`  
**Taxon:** Outcome Specification → Present-to-Target Change  
**Outcome signature:** The specified movement from the present state to the target state, including permitted and prohibited intermediate conditions.  
**Implicit checklist:** Source state, destination state, transition trigger, transition path, invariants, dependencies, failure states, rollback or recovery, and evidence of arrival.  
**Description cues:** move from X to Y; cross from one operating condition to another  
**Decision levers:** path, rate, reversibility, and transition risk  
**Boundary:** Not an activity list; activities are candidate causes of the transition, not the transition itself.  
**Use when:** The work must preserve a clear causal chain between current conditions and required conditions.  
**Checklist strength:** Level B
---

## `[external-effect]`

**Aliases:** `external outcome`, `real-world effect`  
**Taxon:** Outcome Specification → Effect Beyond the Producing System  
**Outcome signature:** An observable change outside the artifact, team, or execution process that results from use, adoption, deployment, or intervention.  
**Implicit checklist:** External subject, direction and magnitude, timing, exposure, measurement boundary, competing causes, and persistence.  
**Description cues:** what changes for users, customers, operators, markets, or the physical environment  
**Decision levers:** exposure, adoption, dosage, duration, and context  
**Boundary:** Not `[output]`; a deployed site is an output, while qualified inquiries caused by it are an external effect.  
**Use when:** Artifact completion is insufficient and value depends on what happens after the artifact enters its environment.  
**Checklist strength:** Level B
---

## `[business-result]`

**Aliases:** `business outcome`, `commercial result`  
**Taxon:** Outcome Specification → Organizational Performance Effect  
**Outcome signature:** A measurable change in revenue, cost, risk, capacity, speed, quality, retention, or strategic position attributable within a declared boundary.  
**Implicit checklist:** Metric definition, unit, baseline, target, recognition rule, period, attribution boundary, owner, and countermetrics.  
**Description cues:** revenue collected; cost avoided; cycle time reduced; capacity increased  
**Decision levers:** value basis, accounting rule, period, and attribution  
**Boundary:** Not `[benefit]`; a business result is the measured organizational effect, while a benefit is the advantage perceived by stakeholders and linked to objectives.  
**Use when:** The outcome must be expressed in organizational operating or economic terms.  
**Checklist strength:** Level B
---

## `[benefit]`

**Aliases:** `realized benefit`, `positive benefit`  
**Taxon:** Value Specification → Measurable Stakeholder Advantage  
**Outcome signature:** Measurable value or positive impact resulting from an outcome and perceived as advantageous by one or more stakeholders.  
**Implicit checklist:** Outcome source, beneficiary, value type, baseline, target, measurement method, realization date, owner, dependencies, and sustainability period.  
**Description cues:** why the outcome is valuable; who is better off and how  
**Decision levers:** valuation method, distribution, timing, and durability  
**Boundary:** Not an output, capability, or aspiration; the advantage must result from an outcome and be measurable or otherwise evidentially assessable.  
**Use when:** A programme, product, intervention, or prototype is justified by the value it creates after outcomes occur.  
**Checklist strength:** Level B
---

## `[disbenefit]`

**Aliases:** `negative benefit`, `adverse benefit`, `negative outcome consequence`  
**Taxon:** Value Specification → Measurable Stakeholder Disadvantage  
**Outcome signature:** A measurable negative consequence arising from an outcome or from the process of realizing benefits.  
**Implicit checklist:** Affected stakeholder, adverse effect, magnitude, timing, duration, reversibility, mitigation, owner, and acceptance status.  
**Description cues:** harm, burden, displacement, new risk, increased cost, or degraded experience created by the change  
**Decision levers:** distribution, severity, reversibility, and mitigation  
**Boundary:** Not a delivery risk; a risk is uncertain, while a disbenefit is an expected or realized negative consequence.  
**Use when:** The strategy can create value for one group while imposing costs or harms on another.  
**Checklist strength:** Level B
---

## `[outcome-owner]`

**Aliases:** `result owner`, `outcome accountable owner`  
**Taxon:** Accountability → End-State Accountability  
**Outcome signature:** The named individual accountable for achieving, evidencing, and reporting a target outcome across contributing work.  
**Implicit checklist:** Named person, authority, decision rights, reporting duty, dependencies, escalation path, continuity after project closure, and acceptance relationship.  
**Description cues:** who answers for whether the outcome happens; who can redirect contributors  
**Decision levers:** authority, tenure, escalation, and delegated execution  
**Boundary:** Not `[benefit-owner]`; the outcome owner answers for the changed condition, while the benefit owner secures and sustains the resulting value.  
**Use when:** Several teams or interventions contribute but one accountable executive must govern the result.  
**Checklist strength:** Level B
---

## `[beneficiary]`

**Aliases:** `benefit recipient`, `affected beneficiary`  
**Taxon:** Stakeholder Definition → Value Recipient  
**Outcome signature:** The person, group, organization, system, or environment intended to receive the benefit or bear a disbenefit.  
**Implicit checklist:** Identity, inclusion criteria, current condition, need, exposure, distributional effects, access conditions, and representation in acceptance.  
**Description cues:** for whom the change matters; who receives the advantage  
**Decision levers:** population definition, equity, reach, and access  
**Boundary:** Not `[buyer-persona]`, `[user]`, or `[stakeholder]`; the beneficiary is defined by receipt of value, not by purchase, use, or influence alone.  
**Use when:** Outcome quality depends on specifying whose condition must improve and who may be adversely affected.  
**Checklist strength:** Level B

# V. Class II — Outcome Acceptance

These tokens determine when a claimed outcome is admissible, how it is tested, and what evidence closes the obligation.
---

## `[outcome-criterion]`

**Aliases:** `success criterion`, `outcome success criterion`  
**Taxon:** Acceptance → Result-Specific Test  
**Outcome signature:** A measurable property that the realized outcome must satisfy to count as successful.  
**Implicit checklist:** Metric or observable condition, population, direction, threshold, timeframe, data source, exclusions, and decision rule.  
**Description cues:** what must be observed in the result; how success is judged  
**Decision levers:** threshold, confidence, coverage, persistence, and tolerance  
**Boundary:** Not `[acceptance-condition]`; a criterion is one evaluative dimension, while acceptance conditions combine all requirements for acceptance.  
**Use when:** A broad outcome must be decomposed into inspectable success tests.  
**Checklist strength:** Level B
---

## `[acceptance-condition]`

**Aliases:** `acceptance rule`, `completion condition`  
**Taxon:** Acceptance → Binding Admission Rule  
**Outcome signature:** A condition or conjunction of conditions that must be true before an authority accepts the outcome as realized.  
**Implicit checklist:** Required criteria, logical relation, timing, evidence freshness, approver, exception policy, and revocation conditions.  
**Description cues:** counts only when; do not declare complete until; all of these must hold  
**Decision levers:** AND/OR logic, tolerances, duration, and exception handling  
**Boundary:** Not `[qualifying-event]`; an event can trigger evaluation, while acceptance conditions define the complete rule.  
**Use when:** Premature completion must be prevented by an explicit decision gate.  
**Checklist strength:** Level B
---

## `[qualifying-event]`

**Aliases:** `success event`, `realization event`  
**Taxon:** Acceptance → Outcome-Counting Event  
**Outcome signature:** A specifically defined event whose occurrence establishes that a result has entered the population of countable outcomes.  
**Implicit checklist:** Actor, action, object, timestamp, validity checks, exclusions, deduplication, reversals, and evidence record.  
**Description cues:** the first real customer pays; a non-test unit passes; a regulator accepts the filing  
**Decision levers:** event definition, legitimacy, uniqueness, and reversibility  
**Boundary:** Not a milestone or internal action; it must represent the external occurrence that causes the result to count.  
**Use when:** The outcome depends on a discrete occurrence that can be logged and verified.  
**Checklist strength:** Level B
---

## `[evidence-standard]`

**Aliases:** `standard of evidence`, `evidentiary standard`  
**Taxon:** Acceptance → Required Evidentiary Strength  
**Outcome signature:** The minimum quality, provenance, independence, completeness, and uncertainty treatment required for evidence to support a conclusion.  
**Implicit checklist:** Permitted evidence types, source authority, measurement quality, independence, confidence, corroboration, retention, and rejection rules.  
**Description cues:** what quality of proof is acceptable; what sources count  
**Decision levers:** rigor, independence, confidence, corroboration, and timeliness  
**Boundary:** Not `[evidence-strength]`; the evidence standard is the requirement, while evidence strength characterizes the evidence obtained.  
**Use when:** Different decisions require different levels of evidentiary confidence.  
**Checklist strength:** Level A
---

## `[verification-method]`

**Aliases:** `verification procedure`, `test method`  
**Taxon:** Acceptance → Evidence-Producing Procedure  
**Outcome signature:** The defined procedure used to determine whether a criterion or acceptance condition is satisfied.  
**Implicit checklist:** Object tested, protocol, instrumentation or data source, sampling, controls, calculations, uncertainty, operator, reproducibility, and pass/fail rule.  
**Description cues:** how the result will be checked; test, inspection, audit, measurement, or analysis  
**Decision levers:** method validity, sensitivity, specificity, repeatability, and cost  
**Boundary:** Not `[completion-proof]`; the method produces evidence, while completion proof is the assembled evidence package.  
**Use when:** A criterion requires an operational procedure rather than a verbal assertion.  
**Checklist strength:** Level A
---

## `[realization-threshold]`

**Aliases:** `benefit threshold`, `outcome threshold`  
**Taxon:** Acceptance → Minimum Realized Magnitude  
**Outcome signature:** The minimum magnitude, rate, duration, or coverage at which an outcome or benefit is treated as realized.  
**Implicit checklist:** Measure, baseline, threshold value, direction, period, population, confidence or tolerance, and consequences of falling below it.  
**Description cues:** at least X; no more than Y; sustained for Z; reaches N beneficiaries  
**Decision levers:** magnitude, duration, population coverage, and confidence  
**Boundary:** Not a target forecast; the threshold is the acceptance boundary, which can be lower than the aspirational target.  
**Use when:** Binary realized/not-realized governance requires an explicit quantitative or categorical boundary.  
**Checklist strength:** Level B
---

## `[attribution-boundary]`

**Aliases:** `claim boundary`, `causal claim boundary`  
**Taxon:** Acceptance → Scope of Causal Credit  
**Outcome signature:** The declared limit within which an intervention or accountable party can claim credit or responsibility for an observed result.  
**Implicit checklist:** Included effects, excluded effects, time window, population, geography, channels, co-interventions, accounting rules, and double-counting controls.  
**Description cues:** what this work can legitimately claim; where credit stops  
**Decision levers:** scope, period, shared contribution, and exclusion rules  
**Boundary:** Not `[attribution]`; the boundary defines the permissible claim space before analysis assigns causal credit within it.  
**Use when:** Multiple interventions or actors can influence the same observed outcome.  
**Checklist strength:** Level B
---

## `[completion-proof]`

**Aliases:** `proof of completion`, `outcome evidence package`  
**Taxon:** Acceptance → Closure Evidence Artifact  
**Outcome signature:** The traceable evidence package demonstrating that every acceptance condition has been met and accepted by the proper authority.  
**Implicit checklist:** Outcome statement, criteria, evidence references, verification results, thresholds, exceptions, attribution limits, owner attestations, acceptance decision, and timestamp.  
**Description cues:** show the receipts; prove the state exists; close with evidence rather than a report of effort  
**Decision levers:** evidence packaging, traceability, authority, and retention  
**Boundary:** Not a progress summary, checklist, or self-certification; every conclusion must map to evidence and an acceptance rule.  
**Use when:** The task must terminate in a defensible demonstration that the intended outcome exists.  
**Checklist strength:** Level C

# VI. Class III — Constraint Specification

These tokens convert limitations and protected conditions into binding strategy boundaries. A constraint is not a preference; violating it makes an option infeasible, unauthorized, unlawful, or unacceptable.
---

## `[time-constraint]`

**Aliases:** `schedule constraint`, `deadline constraint`  
**Taxon:** Constraint → Temporal Feasibility Boundary  
**Outcome signature:** A binding calendar date, duration, response time, sequence window, or availability period within which the outcome path must operate.  
**Implicit checklist:** Start and end points, timezone, hard or soft status, dependencies, slack, consequence of breach, and authority to change it.  
**Description cues:** must happen by; cannot start before; available for only; response within  
**Decision levers:** deadline, duration, slack, overlap, and breach policy  
**Boundary:** Not `[time-to-outcome]`; a time constraint bounds feasibility, while time-to-outcome estimates when value will appear.  
**Use when:** The strategy is invalid if it exceeds a defined temporal boundary.  
**Checklist strength:** Level B
---

## `[budget-constraint]`

**Aliases:** `cost constraint`, `spend cap`, `funding constraint`  
**Taxon:** Constraint → Financial Feasibility Boundary  
**Outcome signature:** A binding limit on spend, commitment, cash exposure, unit economics, or resource value available to pursue the outcome.  
**Implicit checklist:** Amount, currency, accounting basis, period, included and excluded costs, contingency, approval rules, and overrun consequence.  
**Description cues:** spend no more than; fixed funding; cash available; maximum cost per result  
**Decision levers:** cap, contingency, burn timing, unit cost, and approval  
**Boundary:** Not a budget target or estimate; it defines the feasible set and must include the costs that actually consume authority or cash.  
**Use when:** Options must be eliminated or redesigned when they exceed available economic resources.  
**Checklist strength:** Level B
---

## `[capacity-constraint]`

**Aliases:** `resource capacity constraint`, `throughput constraint`  
**Taxon:** Constraint → Available Execution Capacity  
**Outcome signature:** A binding limit on labor, expertise, equipment, compute, throughput, attention, inventory, or concurrent work.  
**Implicit checklist:** Resource type, quantity, availability window, utilization, skill or capability, queue effects, replenishment, and bottleneck status.  
**Description cues:** only one operator; four machines; limited API quota; maximum ten cases per day  
**Decision levers:** allocation, utilization, batching, concurrency, and substitution  
**Boundary:** Not `[budget-constraint]`; money can be available while the required capacity remains unavailable or non-expandable in time.  
**Use when:** The plan must fit the actual ability of people or systems to perform work.  
**Checklist strength:** Level B
---

## `[authority-constraint]`

**Aliases:** `permission constraint`, `mandate boundary`  
**Taxon:** Constraint → Decision and Action Permission Boundary  
**Outcome signature:** A binding limit on which decisions, commitments, representations, or external actions an actor or agent is authorized to make.  
**Implicit checklist:** Actor, permitted actions, prohibited actions, approval thresholds, delegation, jurisdiction, escalation, and audit requirements.  
**Description cues:** cannot send without approval; no authority to change scope; only counsel can decide  
**Decision levers:** delegation, approval level, reversibility, and escalation  
**Boundary:** Not `[decision-rights]`; decision rights allocate authority, while an authority constraint specifies the boundary that cannot be crossed.  
**Use when:** Execution involves consequential actions whose legitimacy depends on explicit authority.  
**Checklist strength:** Level B
---

## `[legal-constraint]`

**Aliases:** `regulatory constraint`, `contractual constraint`, `statutory constraint`  
**Taxon:** Constraint → External Legal Obligation  
**Outcome signature:** A binding requirement or prohibition arising from law, regulation, contract, license, court order, or formal legal duty.  
**Implicit checklist:** Jurisdiction, instrument, applicable provision, regulated subject, trigger, effective period, required action, prohibition, evidence, and counsel escalation.  
**Description cues:** must comply with; prohibited by; contract requires; regulated in this jurisdiction  
**Decision levers:** jurisdiction, applicability, interpretation authority, and compliance path  
**Boundary:** Not generic risk or policy preference; the governing instrument and applicability must be identified, and the agent must not invent legal conclusions.  
**Use when:** The feasible outcome path is constrained by enforceable external obligations.  
**Checklist strength:** Level A
---

## `[quality-floor]`

**Aliases:** `minimum quality threshold`, `minimum acceptable quality`  
**Taxon:** Constraint → Non-Degradable Performance Floor  
**Outcome signature:** The minimum level of correctness, safety, fidelity, reliability, or usability below which an option is unacceptable regardless of speed, cost, or benefit.  
**Implicit checklist:** Quality dimension, measurement method, minimum value, sampling or coverage, severity rules, waivers, and failure consequence.  
**Description cues:** must be at least; no option below; speed cannot reduce; minimum acceptable performance  
**Decision levers:** threshold, coverage, defect severity, and waiver authority  
**Boundary:** Not `[outcome-criterion]`; a quality floor constrains every candidate strategy or output, while an outcome criterion tests the realized result.  
**Use when:** Tradeoffs are allowed only above a protected minimum standard.  
**Checklist strength:** Level B
---

## `[non-negotiable-condition]`

**Aliases:** `hard requirement`, `invariant condition`, `must-have condition`  
**Taxon:** Constraint → Non-Tradeable Requirement  
**Outcome signature:** A condition that must remain true and cannot be exchanged for gains on another objective without explicit reauthorization.  
**Implicit checklist:** Condition, rationale, scope, validation, owner, conflict rule, exception authority, and response to threatened violation.  
**Description cues:** under no circumstances; must preserve; cannot trade away; hard requirement  
**Decision levers:** scope, invariant, exception authority, and conflict priority  
**Boundary:** Not a high-priority preference; it removes options from consideration rather than merely lowering their rank.  
**Use when:** One condition must survive optimization and replanning intact.  
**Checklist strength:** Level C
---

## `[guardrail]`

**Aliases:** `operating guardrail`, `decision guardrail`  
**Taxon:** Constraint → Bounded Freedom Rule  
**Outcome signature:** A measurable boundary that permits autonomous choice inside a safe or strategically acceptable region and triggers stop, review, or escalation outside it.  
**Implicit checklist:** Protected variable, threshold or prohibited region, monitoring method, response, escalation authority, reset conditions, and evidence retention.  
**Description cues:** act freely unless; stop if; do not exceed; maintain within range  
**Decision levers:** threshold, monitoring cadence, response, and reset  
**Boundary:** Not `[non-negotiable-condition]`; a guardrail defines an operating envelope and response rule, while a non-negotiable condition states an invariant.  
**Use when:** Execution requires speed or autonomy without granting unbounded discretion.  
**Checklist strength:** Level C

# VII. Class IV — Outcome Decomposition

These tokens expose the causal architecture between execution and realized effects. They prevent a plan from substituting a task hierarchy for a theory of how change occurs.
---

## `[outcome-tree]`

**Aliases:** `objective tree`, `results tree`, `benefit tree`  
**Taxon:** Decomposition → Hierarchical Outcome Structure  
**Outcome signature:** A hierarchy that decomposes a parent outcome into contributing, subordinate, or component outcomes whose realization collectively explains the parent.  
**Implicit checklist:** Root outcome, child outcomes, logical relationships, ownership, indicators, dependencies, overlap controls, and roll-up rules.  
**Description cues:** break the desired result into contributing results; show what higher outcome each result supports  
**Decision levers:** branching logic, granularity, ownership, and roll-up  
**Boundary:** Not a work breakdown structure; nodes are states or effects, not tasks, deliverables, or organizational units.  
**Use when:** A broad outcome must be decomposed without losing its result orientation.  
**Checklist strength:** Level B
---

## `[results-chain]`

**Aliases:** `results chain`, `results pathway`, `logic chain`  
**Taxon:** Decomposition → Input-to-Impact Sequence  
**Outcome signature:** A causal sequence linking inputs and activities to outputs, outcomes, and longer-term impacts or benefits.  
**Implicit checklist:** Inputs, activities, outputs, intermediate and final outcomes, impact or benefit, indicators, assumptions, dependencies, and link rationale.  
**Description cues:** show how resources and actions lead to outputs and then to outcomes  
**Decision levers:** chain length, level definitions, evidence at links, and indicator placement  
**Boundary:** Not `[theory-of-change]`; a results chain shows the sequence, while a theory of change explains why the links should hold in context.  
**Use when:** The plan needs a compact causal spine separating execution from external results.  
**Checklist strength:** Level B
---

## `[impact-pathway]`

**Aliases:** `causal pathway`, `outcome pathway`, `pathway to impact`  
**Taxon:** Decomposition → Mechanistic Route to Longer-Term Effect  
**Outcome signature:** A mapped route through which intervention effects propagate across actors, behaviors, systems, or physical processes to produce downstream impact.  
**Implicit checklist:** Starting intervention, affected actors or variables, mechanisms, intermediate outcomes, contextual conditions, feedback, delays, alternative pathways, and endpoint.  
**Description cues:** trace the route from intervention to long-term effect; show each change along the way  
**Decision levers:** path selection, feedback, delays, context, and competing routes  
**Boundary:** Not merely a linear results chain; an impact pathway emphasizes causal propagation, context, and possible branching or feedback.  
**Use when:** Longer-term effects depend on multiple transitions beyond direct project control.  
**Checklist strength:** Level B
---

## `[theory-of-change]`

**Aliases:** `ToC`, `programme theory`, `change theory`  
**Taxon:** Decomposition → Explanatory Causal Model  
**Outcome signature:** An explicit explanation of how and why an intervention is expected to contribute to desired outcomes in a particular context.  
**Implicit checklist:** Problem, intervention, results chain, causal mechanisms, assumptions, contextual conditions, actors, evidence, alternative explanations, risks, indicators, and learning questions.  
**Description cues:** explain why this should work; make assumptions and causal links explicit  
**Decision levers:** mechanism, assumptions, context, evidence, and alternatives  
**Boundary:** Not a strategy narrative, logic model graphic, or activity plan; the explanatory links and assumptions are the substantive object.  
**Use when:** The causal logic must be challenged, tested, and adapted rather than merely displayed.  
**Checklist strength:** Level B
---

## `[causal-dependency]`

**Aliases:** `outcome dependency`, `causal prerequisite`  
**Taxon:** Decomposition → Outcome-to-Outcome Dependence  
**Outcome signature:** A relationship in which realization or magnitude of one outcome depends causally on another condition, event, or outcome.  
**Implicit checklist:** Dependent outcome, prerequisite variable, direction, timing, mechanism, strength, substitutability, owner, evidence, and failure consequence.  
**Description cues:** B cannot occur until A; this result depends on adoption; effect requires exposure  
**Decision levers:** dependency strength, substitutability, delay, and ownership  
**Boundary:** Not a scheduling dependency; chronological order alone does not establish causal dependence.  
**Use when:** The outcome path contains conditions whose failure blocks or attenuates downstream realization.  
**Checklist strength:** Level B
---

## `[necessary-condition]`

**Aliases:** `necessary prerequisite`, `must-have causal condition`  
**Taxon:** Logic → Required but Potentially Insufficient Condition  
**Outcome signature:** A condition without which the specified outcome cannot occur within the declared model and boundary.  
**Implicit checklist:** Outcome, condition, scope, context, rationale, evidence, test, substitutability claim, and falsification rule.  
**Description cues:** must be true for; impossible without; prerequisite in every viable path  
**Decision levers:** scope, context, substitutability, and testability  
**Boundary:** A necessary condition does not by itself guarantee the outcome; confusing necessity with sufficiency creates false plans.  
**Use when:** A missing condition invalidates every otherwise attractive intervention path.  
**Checklist strength:** Level A
---

## `[sufficient-condition]`

**Aliases:** `sufficient causal condition`, `outcome-guaranteeing condition`  
**Taxon:** Logic → Outcome-Establishing Condition  
**Outcome signature:** A condition or conjunction of conditions that is adequate to produce or establish the specified outcome under declared assumptions and context.  
**Implicit checklist:** Outcome, condition set, context, mechanism, timing, assumptions, evidence, exceptions, and verification rule.  
**Description cues:** enough to cause; once this holds the outcome follows; guarantees under these conditions  
**Decision levers:** condition set, context, robustness, and exceptions  
**Boundary:** A sufficient condition need not be necessary, and claims of sufficiency require a tightly bounded context.  
**Use when:** A strategy needs a decisive completion path rather than a collection of helpful activities.  
**Checklist strength:** Level A
---

## `[enabling-condition]`

**Aliases:** `enabler`, `facilitating condition`  
**Taxon:** Decomposition → Probability- or Efficiency-Increasing Condition  
**Outcome signature:** A condition that permits, accelerates, amplifies, or stabilizes an outcome pathway without being strictly necessary or sufficient.  
**Implicit checklist:** Enabled outcome, mechanism, affected probability or rate, timing, owner, cost, evidence, and alternatives.  
**Description cues:** makes success easier; unlocks; increases adoption; removes friction  
**Decision levers:** strength, cost, timing, substitutability, and persistence  
**Boundary:** Not automatically a prerequisite; label it necessary only when no viable pathway exists without it.  
**Use when:** A supporting condition materially changes realization probability or time but should not be mistaken for the outcome.  
**Checklist strength:** Level B
---

## `[intermediate-outcome]`

**Aliases:** `near-term outcome`, `proximal outcome`, `short-term outcome`  
**Taxon:** Decomposition → Causal Milestone in External Change  
**Outcome signature:** An external change that occurs after outputs and before the final outcome, carrying causal information about whether the pathway is working.  
**Implicit checklist:** Changed actor or condition, relation to outputs, downstream dependency, indicator, timing, threshold, owner, and competing explanation.  
**Description cues:** users adopt; operators change behavior; process time falls before revenue rises  
**Decision levers:** proximity, causal informativeness, timing, and threshold  
**Boundary:** Not an output or internal milestone; it must represent changed behavior, condition, or performance outside the producing activity.  
**Use when:** The final outcome is delayed and execution needs evidence from earlier causal transitions.  
**Checklist strength:** Level B

# VIII. Class V — Contribution and Causality

These tokens discipline statements about why an observed result occurred. They separate bounded contribution from unsupported attribution and preserve uncertainty where multiple causes operate.
---

## `[causal-contribution]`

**Aliases:** `contribution to outcome`, `causal contribution analysis`  
**Taxon:** Causality → Partial Cause in a Multi-Causal System  
**Outcome signature:** The extent and manner in which an intervention helped bring about an outcome alongside other causes and contextual conditions.  
**Implicit checklist:** Intervention, outcome, mechanism, timing, necessary or enabling role, other contributors, evidence, alternative explanations, and bounded conclusion.  
**Description cues:** helped cause; contributed alongside; one factor in; strengthened the pathway  
**Decision levers:** role, magnitude, necessity, timing, and interaction  
**Boundary:** Not `[attribution]`; contribution can be established without assigning exclusive or precisely quantified causal credit.  
**Use when:** Complex outcomes have multiple causes but decisions still require defensible statements about the intervention's role.  
**Checklist strength:** Level B
---

## `[contribution-claim]`

**Aliases:** `causal contribution claim`, `contribution statement`  
**Taxon:** Causality → Evidence-Bounded Causal Proposition  
**Outcome signature:** A specific, falsifiable statement about how an intervention contributed to an outcome within a declared scope and level of confidence.  
**Implicit checklist:** Actor or intervention, outcome, mechanism, context, timeframe, contribution type, evidence basis, alternative explanations, uncertainty, and exclusions.  
**Description cues:** state exactly what this work caused or helped cause; bounded causal claim  
**Decision levers:** scope, specificity, confidence, and falsifiability  
**Boundary:** Not promotional language or a conclusion stronger than the evidence; the claim must remain inside the attribution boundary.  
**Use when:** A report, business case, or decision requires a causal statement that can be tested rather than implied.  
**Checklist strength:** Level B
---

## `[causal-mechanism]`

**Aliases:** `mechanism of change`, `mechanism`  
**Taxon:** Causality → Process Connecting Cause and Effect  
**Outcome signature:** The process through which an intervention changes mediating variables or behavior to produce an outcome.  
**Implicit checklist:** Cause, affected entity, intermediate process, sequence, context, timing, observable implications, competing mechanisms, and failure conditions.  
**Description cues:** how X produces Y; what physically, behaviorally, or institutionally transmits the effect  
**Decision levers:** mediators, timing, context, and failure modes  
**Boundary:** Not a correlation, activity description, or restatement of the outcome; it must explain the connecting process.  
**Use when:** The theory of change requires more than an arrow between boxes.  
**Checklist strength:** Level B
---

## `[intervention]`

**Aliases:** `treatment`, `strategic intervention`, `change intervention`  
**Taxon:** Causality → Deliberate Causal Input  
**Outcome signature:** A bounded action, policy, product, allocation, treatment, or change introduced to alter an outcome pathway.  
**Implicit checklist:** Content, target, delivery agent, timing, intensity or dosage, reach, fidelity, comparison condition, costs, and theory of action.  
**Description cues:** the thing deliberately introduced to change the result  
**Decision levers:** design, dosage, targeting, fidelity, timing, and replacement  
**Boundary:** Not the outcome, programme objective, or full execution portfolio; an intervention is a candidate causal input.  
**Use when:** Several possible actions must be compared by their expected effects rather than by activity volume.  
**Checklist strength:** Level B
---

## `[counterfactual]`

**Aliases:** `counterfactual state`, `no-intervention scenario`, `comparison condition`  
**Taxon:** Causality → Outcome Without the Intervention  
**Outcome signature:** The estimated state or trajectory that would have occurred for the same subject, population, or system absent the intervention or under an alternative intervention.  
**Implicit checklist:** Unit or population, time, comparison condition, identification method, assumptions, baseline trend, spillovers, uncertainty, and validity threats.  
**Description cues:** what would have happened anyway; compared with no action or another action  
**Decision levers:** comparison design, assumptions, trend, spillovers, and validity  
**Boundary:** Not a forecast alone; it is the causal comparison needed to distinguish intervention effect from background change.  
**Use when:** The observed before-and-after difference cannot by itself establish causation.  
**Checklist strength:** Level A
---

## `[attribution]`

**Aliases:** `causal attribution`, `impact attribution`  
**Taxon:** Causality → Assignment of Causal Effect  
**Outcome signature:** The reasoned assignment of an observed outcome difference, wholly or partly, to a specified intervention rather than to alternative causes.  
**Implicit checklist:** Outcome, intervention, counterfactual, identification strategy, effect estimate or bounded conclusion, assumptions, confounders, uncertainty, and validity.  
**Description cues:** how much of the result was caused by this; causal credit  
**Decision levers:** identification strength, effect magnitude, uncertainty, and external validity  
**Boundary:** Not mere temporal sequence, correlation, stakeholder opinion, or contribution language; attribution requires a defensible causal comparison or theory-based design.  
**Use when:** A consequential decision requires a stronger causal conclusion than simple association.  
**Checklist strength:** Level A
---

## `[confounder]`

**Aliases:** `confounding variable`, `common cause`  
**Taxon:** Causality → Alternative Common Cause  
**Outcome signature:** A variable that influences both intervention exposure or selection and the outcome, creating a misleading association if uncontrolled.  
**Implicit checklist:** Variable, causal links, measurement, timing, affected comparison, control method, residual confounding, and sensitivity analysis.  
**Description cues:** another factor affects both who gets the intervention and the result  
**Decision levers:** measurement, adjustment, design control, and sensitivity  
**Boundary:** Not any external influence; it must be a common cause of treatment or exposure and outcome within the causal model.  
**Use when:** Observed association can be explained by selection or shared causes.  
**Checklist strength:** Level A
---

## `[evidence-strength]`

**Aliases:** `strength of evidence`, `causal evidence strength`  
**Taxon:** Causality → Support Quality of a Conclusion  
**Outcome signature:** The degree to which available evidence is relevant, credible, precise, consistent, direct, and resistant to plausible alternative explanations.  
**Implicit checklist:** Evidence types, design quality, provenance, sample or coverage, consistency, bias, precision, triangulation, applicability, and limitations.  
**Description cues:** how much confidence the evidence warrants; weak, moderate, strong support  
**Decision levers:** rigor, directness, consistency, precision, and relevance  
**Boundary:** Not `[evidence-standard]`; strength describes what the evidence supports, while the standard defines what the decision requires.  
**Use when:** Causal claims and prioritization decisions must scale to the actual evidentiary base.  
**Checklist strength:** Level A
---

## `[causal-uncertainty]`

**Aliases:** `uncertainty of causation`, `causal model uncertainty`  
**Taxon:** Causality → Uncertainty About Cause, Path, or Effect  
**Outcome signature:** Explicit uncertainty about whether a causal relationship exists, which mechanism operates, for whom, under what conditions, or at what magnitude.  
**Implicit checklist:** Uncertain link, source of uncertainty, plausible models, probability or confidence, decision sensitivity, evidence needed, and update rule.  
**Description cues:** not sure this action causes the outcome; mechanism or effect size uncertain  
**Decision levers:** uncertainty type, decision sensitivity, learning value, and update  
**Boundary:** Not generic project risk; it concerns the causal structure connecting intervention to outcome.  
**Use when:** The execution plan must learn which causal model is true rather than pretending one is settled.  
**Checklist strength:** Level A

# IX. Class VI — Outcome-Oriented Prioritization

These tokens rank candidate work by expected causal value, not by visibility, effort already spent, stakeholder volume, or ease of completion.
---

## `[expected-outcome-contribution]`

**Aliases:** `expected contribution`, `expected outcome impact`  
**Taxon:** Prioritization → Probability-Weighted Causal Value  
**Outcome signature:** The expected amount by which a candidate action will advance the target outcome, accounting for effect magnitude, causal role, and uncertainty.  
**Implicit checklist:** Action, target outcome, expected effect, probability, evidence, dependencies, timing, disbenefits, and confidence range.  
**Description cues:** which action most advances the result; expected causal gain  
**Decision levers:** effect size, probability, evidence, timing, and interaction  
**Boundary:** Not activity value or output volume; it estimates change in the target outcome caused by the action.  
**Use when:** Competing tasks require ranking by likely outcome movement.  
**Checklist strength:** Level C
---

## `[probability-of-realization]`

**Aliases:** `realization probability`, `success probability`  
**Taxon:** Prioritization → Likelihood of Accepted Outcome  
**Outcome signature:** The estimated probability that a specified outcome or benefit will meet its acceptance conditions within the relevant horizon.  
**Implicit checklist:** Outcome, horizon, current evidence, causal path, dependencies, constraints, base rate, scenario assumptions, and confidence interval or range.  
**Description cues:** chance this actually happens; likelihood of reaching the threshold  
**Decision levers:** base rate, dependencies, uncertainty, and horizon  
**Boundary:** Not confidence in execution completion; realization includes external adoption, causal propagation, and acceptance.  
**Use when:** Expected value or sequence decisions depend on the chance of actual outcome realization.  
**Checklist strength:** Level A
---

## `[time-to-outcome]`

**Aliases:** `time to realization`, `outcome latency`  
**Taxon:** Prioritization → Delay Until Realized Effect  
**Outcome signature:** The elapsed time from intervention commitment or start to the point the outcome meets its realization threshold.  
**Implicit checklist:** Start event, qualifying endpoint, pathway delays, dependencies, adoption or response time, uncertainty, earliest and expected dates, and persistence requirement.  
**Description cues:** how soon the result appears; latency from action to accepted effect  
**Decision levers:** critical path, parallelism, lag, and persistence  
**Boundary:** Not `[time-constraint]` or task duration; it measures delay to external realization, which can extend beyond delivery.  
**Use when:** Fast outcome feedback or a hard strategic horizon changes which interventions should be attempted first.  
**Checklist strength:** Level B
---

## `[value-at-stake]`

**Aliases:** `value exposed`, `outcome value at stake`  
**Taxon:** Prioritization → Consequence Magnitude of the Decision  
**Outcome signature:** The total positive value available or negative value exposed if the outcome is realized, missed, delayed, or degraded.  
**Implicit checklist:** Beneficiaries, value types, magnitude, probability, timeframe, distribution, irreversibility, downside, and valuation assumptions.  
**Description cues:** what is gained or lost depending on the outcome; size of the consequence  
**Decision levers:** magnitude, probability, timing, distribution, and reversibility  
**Boundary:** Not forecast revenue alone; it includes economic, operational, safety, strategic, and stakeholder consequences within a declared boundary.  
**Use when:** Resource intensity and evidence requirements should scale to the consequence of the decision.  
**Checklist strength:** Level C
---

## `[bottleneck-contribution]`

**Aliases:** `constraint relief contribution`, `critical bottleneck effect`  
**Taxon:** Prioritization → Relief of the Limiting Causal Factor  
**Outcome signature:** The extent to which an action relieves the current limiting condition that caps throughput or probability along the outcome pathway.  
**Implicit checklist:** Target outcome, identified bottleneck, evidence it is limiting, proposed relief, expected capacity or probability gain, downstream constraints, and reassessment trigger.  
**Description cues:** what is actually stopping the result; remove the limiting factor  
**Decision levers:** constraint relief, downstream shift, timing, and verification  
**Boundary:** Not general improvement; increasing a non-limiting factor produces little outcome gain while the bottleneck remains.  
**Use when:** The fastest path to realization depends on the current limiting condition rather than the largest task.  
**Checklist strength:** Level C
---

## `[marginal-contribution]`

**Aliases:** `incremental contribution`, `marginal outcome value`  
**Taxon:** Prioritization → Additional Outcome Gain From One More Unit  
**Outcome signature:** The incremental change in expected outcome produced by adding one unit of resource, effort, scope, or intervention intensity relative to the current plan.  
**Implicit checklist:** Current allocation, increment, outcome delta, interaction effects, diminishing returns, threshold effects, uncertainty, and comparison uses.  
**Description cues:** what one more hour, dollar, test, or contact adds  
**Decision levers:** increment size, diminishing returns, threshold effects, and substitution  
**Boundary:** Not total contribution; a large workstream can have high total value but near-zero marginal value at the current allocation.  
**Use when:** The decision concerns where the next scarce unit should go.  
**Checklist strength:** Level A
---

## `[opportunity-cost]`

**Aliases:** `foregone alternative value`, `cost of choice`  
**Taxon:** Prioritization → Best Foregone Outcome  
**Outcome signature:** The expected value of the best feasible alternative outcome contribution sacrificed by selecting a particular action or allocation.  
**Implicit checklist:** Chosen option, best alternative, scarce resource, expected contributions, timing, reversibility, dependencies, and uncertainty.  
**Description cues:** what this prevents us from doing; best result forgone  
**Decision levers:** alternative set, scarcity, timing, reversibility, and expected value  
**Boundary:** Not accounting cost or effort alone; it is the value of the best excluded alternative.  
**Use when:** Every allocation consumes resources that cannot simultaneously pursue another outcome path.  
**Checklist strength:** Level A
---

## `[dominance]`

**Aliases:** `dominant option`, `Pareto dominance`, `strict dominance`  
**Taxon:** Prioritization → No-Worse Decision Elimination Rule  
**Outcome signature:** A relation in which one option is at least as good as another on every relevant decision dimension and better on at least one, under the same assumptions and constraints.  
**Implicit checklist:** Options, dimensions, measurement direction, constraints, uncertainty, ties, scenario dependence, and dominated-option disposition.  
**Description cues:** one option is no worse anywhere and better somewhere; eliminate inferior alternatives  
**Decision levers:** dimensions, uncertainty, scenario robustness, and tie rules  
**Boundary:** Not a weighted preference or rhetorical superiority; dominance must be demonstrated across the declared dimensions.  
**Use when:** Inferior options should be removed before subjective tradeoff or optimization.  
**Checklist strength:** Level A
---

## `[sequencing-rule]`

**Aliases:** `priority rule`, `execution ordering rule`  
**Taxon:** Prioritization → Conditional Order of Interventions  
**Outcome signature:** An explicit rule determining which action starts next based on causal dependencies, bottlenecks, evidence, option value, and constraints.  
**Implicit checklist:** Eligible actions, prerequisites, ranking variables, tie-breakers, preemption, stop conditions, evidence updates, and authority to override.  
**Description cues:** do A before B because; next action selected by; order changes when evidence changes  
**Decision levers:** dependency, bottleneck, urgency, learning value, and reversibility  
**Boundary:** Not a static schedule; the rule explains and updates the order as state and evidence change.  
**Use when:** Execution must preserve causal priority under uncertainty rather than merely follow a dated task list.  
**Checklist strength:** Level C

# X. Class VII — Leading and Lagging Evidence

These tokens classify observations by their position in the causal chain. They prevent resources, activity, artifacts, and attractive numbers from being reported as realized outcomes.
---

## `[input]`

**Aliases:** `resource input`, `programme input`  
**Taxon:** Evidence Position → Resource Entering Execution  
**Outcome signature:** A financial, human, informational, physical, legal, or technological resource committed to an intervention.  
**Implicit checklist:** Resource type, quantity, quality, availability, cost, owner, source, timing, and constraint relation.  
**Description cues:** money, staff time, equipment, data, authority, materials, compute  
**Decision levers:** quantity, quality, timing, substitutability, and scarcity  
**Boundary:** Not evidence that work occurred or outcomes changed; inputs establish available means only.  
**Use when:** The causal chain must begin with an explicit account of resources consumed or made available.  
**Checklist strength:** Level B
---

## `[activity]`

**Aliases:** `execution activity`, `programme activity`  
**Taxon:** Evidence Position → Action Performed  
**Outcome signature:** An action carried out using inputs to produce outputs or influence an outcome pathway.  
**Implicit checklist:** Actor, action, target, timing, volume, quality or fidelity, cost, completion evidence, and intended causal link.  
**Description cues:** meetings held; messages sent; tests run; code written; training delivered  
**Decision levers:** volume, fidelity, targeting, timing, and efficiency  
**Boundary:** Not an output, outcome, or benefit; completed activity proves effort, not external change.  
**Use when:** Execution volume must be tracked without allowing it to masquerade as success.  
**Checklist strength:** Level B
---

## `[output]`

**Aliases:** `direct output`, `deliverable`, `product of activity`  
**Taxon:** Evidence Position → Direct Product Under Delivery Control  
**Outcome signature:** The immediate artifact, service, capability, decision, or unit produced by an activity and substantially controlled by the executing party.  
**Implicit checklist:** Output definition, quantity, quality, recipient, delivery date, acceptance, usage prerequisites, and downstream outcome link.  
**Description cues:** site deployed; report delivered; prototype assembled; people trained; leads generated  
**Decision levers:** quality, quantity, timing, usability, and adoption readiness  
**Boundary:** Not `[external-effect]` or `[intermediate-outcome]`; delivery can succeed while no external behavior or condition changes.  
**Use when:** The work produces something tangible, but the outcome depends on what happens after delivery.  
**Checklist strength:** Level B
---

## `[final-outcome]`

**Aliases:** `end outcome`, `ultimate outcome`, `distal outcome`  
**Taxon:** Evidence Position → Terminal Change in the Managed Results Chain  
**Outcome signature:** The furthest outcome for which the strategy claims responsibility or contribution before value is expressed as benefit or broader impact.  
**Implicit checklist:** Affected subject, baseline, realized value, threshold, timeframe, causal pathway, attribution boundary, evidence, and persistence.  
**Description cues:** the end result of this chain; final changed condition before benefits are counted  
**Decision levers:** scope, horizon, persistence, and attribution  
**Boundary:** Not `[target-outcome]`; the target outcome is prospective specification, while the final outcome is the actual terminal result observed or evaluated.  
**Use when:** The results chain needs a declared endpoint to prevent infinite expansion into societal impact.  
**Checklist strength:** Level B
---

## `[leading-indicator]`

**Aliases:** `predictive indicator`, `early indicator`  
**Taxon:** Evidence Type → Early Signal of Future Outcome  
**Outcome signature:** A measure observed before final realization that has a justified predictive or causal relationship with the target outcome.  
**Implicit checklist:** Indicator, causal rationale, lead time, historical or theoretical evidence, threshold, false-positive and false-negative behavior, owner, and update cadence.  
**Description cues:** early sign; predicts later result; moves before the outcome  
**Decision levers:** lead time, predictive validity, sensitivity, and actionability  
**Boundary:** Not an activity count by default; an early measure qualifies only when its relationship to the outcome is supported and decision-relevant.  
**Use when:** Final outcomes are delayed and execution needs timely evidence for intervention decisions.  
**Checklist strength:** Level B
---

## `[lagging-indicator]`

**Aliases:** `outcome indicator`, `retrospective indicator`  
**Taxon:** Evidence Type → Confirmation After Realization  
**Outcome signature:** A measure that records the realized outcome or benefit after the causal process has substantially occurred.  
**Implicit checklist:** Outcome construct, measurement lag, source, threshold, attribution limits, revision policy, reporting period, and persistence.  
**Description cues:** revenue collected; retained customers; measured failure rate; verified cost reduction  
**Decision levers:** accuracy, lag, completeness, revision, and durability  
**Boundary:** Not necessarily causal proof; a lagging indicator confirms the observed result but can still require attribution analysis.  
**Use when:** Governance needs definitive evidence of what ultimately happened.  
**Checklist strength:** Level B
---

## `[proxy-measure]`

**Aliases:** `proxy indicator`, `surrogate measure`  
**Taxon:** Evidence Type → Observable Substitute for a Hard-to-Measure Construct  
**Outcome signature:** A measurable variable used to approximate an outcome, benefit, or causal construct that cannot be observed directly or quickly enough.  
**Implicit checklist:** Target construct, proxy definition, rationale, validation evidence, bias, sensitivity, specificity, range of validity, and replacement plan.  
**Description cues:** use this observable as an approximation; indirect measure; surrogate  
**Decision levers:** validity, bias, timeliness, cost, and replacement  
**Boundary:** Not the underlying outcome; the proxy must never be reported without its validation limits and risk of divergence.  
**Use when:** Direct measurement is infeasible, delayed, expensive, destructive, or unavailable.  
**Checklist strength:** Level A
---

## `[vanity-metric]`

**Aliases:** `performative metric`, `surface metric`  
**Taxon:** Evidence Anti-Pattern → Attractive but Decision-Weak Measure  
**Outcome signature:** A measure that can look favorable or grow without reliably indicating progress toward the target outcome or informing a causal decision.  
**Implicit checklist:** Metric, claimed relevance, missing causal link, gaming path, denominator or context omissions, contradictory evidence, and replacement measure.  
**Description cues:** impressions, raw traffic, activity totals, follower counts, or completion percentages presented as success  
**Decision levers:** causal relevance, denominator, decision utility, and gaming resistance  
**Boundary:** Not every top-of-funnel or activity metric is vanity; it becomes vanity when its connection to the outcome is absent, weak, or ignored.  
**Use when:** A visible number is receiving executive attention despite having little bearing on realization.  
**Checklist strength:** Level C
---

## `[countermetric]`

**Aliases:** `guardrail metric`, `balancing measure`, `countervailing indicator`  
**Taxon:** Evidence Type → Adverse-Effect or Gaming Detector  
**Outcome signature:** A measure tracked alongside the primary outcome to reveal harm, displacement, degradation, gaming, or value transfer caused by optimization.  
**Implicit checklist:** Primary metric, protected dimension, adverse pathway, threshold, measurement method, owner, response, and tradeoff authority.  
**Description cues:** make sure gains do not increase defects, churn, harm, cost, or inequity  
**Decision levers:** protected variable, threshold, lag, and intervention response  
**Boundary:** Not a secondary KPI chosen for completeness; it exists to falsify the claim that improvement on the primary measure represents net success.  
**Use when:** Optimization can improve the selected metric while degrading the actual system or beneficiary outcome.  
**Checklist strength:** Level C

# XI. Class VIII — Benefits Realization

These tokens govern the conversion of outcomes into measurable, owned, time-bound, and sustained stakeholder value after the primary delivery work is complete.
---

## `[benefit-profile]`

**Aliases:** `benefits profile`, `benefit definition record`  
**Taxon:** Benefits Realization → Single-Benefit Control Record  
**Outcome signature:** A structured record defining one benefit, its source outcome, beneficiary, measure, baseline, target, owner, realization path, dependencies, timing, risks, and evidence.  
**Implicit checklist:** Benefit description, type, objective link, outcome source, beneficiary, baseline, target, measurement, owner, dates, dependencies, disbenefits, assumptions, and reporting.  
**Description cues:** define this benefit completely; one record per benefit; benefit card  
**Decision levers:** value, target, timing, ownership, dependencies, and measurement  
**Boundary:** Not a benefit register row when the benefit requires enough detail to be actively managed and verified.  
**Use when:** Each claimed benefit needs an independently governable specification.  
**Checklist strength:** Level B
---

## `[realization-plan]`

**Aliases:** `benefits realization plan`, `benefits realisation plan`, `BRP`  
**Taxon:** Benefits Realization → Coordinated Value-Delivery Plan  
**Outcome signature:** The integrated plan for the actions, ownership, dependencies, milestones, measurements, governance, and post-delivery work required to realize a portfolio of benefits.  
**Implicit checklist:** Benefit profiles, change and adoption actions, owners, dates, dependencies, measurement points, disbenefits, reporting, review, handover, and corrective actions.  
**Description cues:** how the expected benefits will actually be secured after delivery  
**Decision levers:** timing, dependency coordination, ownership, measurement, and handover  
**Boundary:** Not a project schedule or benefit list; it is organized around realization of value, including work after outputs are delivered.  
**Use when:** A programme or product can complete while benefits remain unrealized unless follow-through is explicitly planned.  
**Checklist strength:** Level B
---

## `[benefit-owner]`

**Aliases:** `operational benefit owner`, `benefits owner`  
**Taxon:** Benefits Realization → Accountable Value Realizer  
**Outcome signature:** The named individual responsible for ensuring that a specific benefit is realized, measured, reported, and sustained in operation.  
**Implicit checklist:** Named person, authority, operational control, measurement duty, realization actions, dependencies, reporting, escalation, handover, and continuity.  
**Description cues:** who makes sure the value appears and continues after the project ends  
**Decision levers:** authority, operational control, tenure, and escalation  
**Boundary:** Not `[outcome-owner]`, project manager, or benefits manager; the benefit owner owns one benefit in the receiving operation, while others coordinate the framework or produce contributing outcomes.  
**Use when:** Value realization depends on operational action outside the delivery team's direct control.  
**Checklist strength:** Level B
---

## `[realization-date]`

**Aliases:** `benefit realization date`, `benefit due date`  
**Taxon:** Benefits Realization → Expected or Confirmed Value Date  
**Outcome signature:** The date or period by which a benefit is expected to meet its realization threshold, or the date on which realization is verified.  
**Implicit checklist:** Benefit, planned date, earliest and latest bounds, threshold, dependencies, measurement date, confidence, actual date, and delay consequence.  
**Description cues:** when the benefit should become real; date value crosses the threshold  
**Decision levers:** dependency timing, lag, confidence, and slippage response  
**Boundary:** Not an output delivery date; benefits commonly arise after implementation and can require a sustained measurement period.  
**Use when:** Governance needs to distinguish delivery completion from delayed value realization.  
**Checklist strength:** Level B
---

## `[benefit-dependency]`

**Aliases:** `benefits dependency`, `value dependency`  
**Taxon:** Benefits Realization → Condition Required for Value  
**Outcome signature:** A condition, outcome, capability, behavior, decision, or external factor on which realization or sustainability of a benefit depends.  
**Implicit checklist:** Benefit, dependency, owner, timing, causal role, current status, substitutability, evidence, risk, and recovery path.  
**Description cues:** the benefit only appears if adoption, policy, training, capacity, or another outcome occurs  
**Decision levers:** criticality, timing, ownership, substitutability, and recovery  
**Boundary:** Not a generic project dependency; it is defined specifically by its effect on benefit magnitude, timing, or persistence.  
**Use when:** The delivered output is insufficient to create value without complementary conditions.  
**Checklist strength:** Level B
---

## `[sustained-benefit]`

**Aliases:** `durable benefit`, `persistent benefit`  
**Taxon:** Benefits Realization → Value Maintained Through Time  
**Outcome signature:** A realized benefit that remains above its threshold for a defined period without unacceptable hidden support, degradation, or displacement.  
**Implicit checklist:** Benefit measure, threshold, sustainment period, operating conditions, recurring costs, owner, countermetrics, decay model, and re-verification.  
**Description cues:** benefit persists; value is maintained after launch or intervention  
**Decision levers:** duration, operating support, decay, maintenance cost, and resilience  
**Boundary:** Not a one-time gain or transient spike; persistence and the resources required to maintain it must be explicit.  
**Use when:** The value case depends on continued performance rather than a single measurement event.  
**Checklist strength:** Level B
---

## `[benefit-leakage]`

**Aliases:** `value leakage`, `benefits erosion`, `benefit loss`  
**Taxon:** Benefits Realization → Lost or Diverted Expected Value  
**Outcome signature:** The portion of expected benefit that fails to reach beneficiaries or is eroded by friction, non-adoption, cost, delay, displacement, degradation, or capture elsewhere.  
**Implicit checklist:** Expected benefit, realized benefit, leakage magnitude, pathway, affected beneficiary, timing, cause, owner, mitigation, and residual loss.  
**Description cues:** value disappears between outcome and beneficiary; gains are offset or diverted  
**Decision levers:** adoption, friction, delay, recurring cost, displacement, and distribution  
**Boundary:** Not simply a missed target; leakage identifies where and why expected value is lost after or during causal propagation.  
**Use when:** The outcome occurs but less stakeholder value is realized than the business case predicts.  
**Checklist strength:** Level B
---

## `[post-implementation-verification]`

**Aliases:** `post-implementation review`, `PIV`, `benefits verification`  
**Taxon:** Benefits Realization → Operational Evidence Review  
**Outcome signature:** A structured verification after implementation that tests whether outcomes and benefits were realized, sustained, causally credible, and consistent with the approved value case.  
**Implicit checklist:** Implementation baseline, actual operation period, outcome and benefit measures, countermetrics, attribution analysis, costs, disbenefits, owner evidence, lessons, corrective actions, and closure decision.  
**Description cues:** check after launch whether it actually worked; verify benefits in operation  
**Decision levers:** timing, operational data, causal rigor, sustainment, and corrective authority  
**Boundary:** Not a lessons-learned meeting or deployment sign-off; the object is realized value in actual use.  
**Use when:** Acceptance at delivery cannot establish whether promised benefits emerged later.  
**Checklist strength:** Level B

# XII. Class IX — Adaptive Execution

These tokens govern how plans change when evidence alters the causal model. Adaptation is constrained by the target outcome, acceptance conditions, and non-negotiable boundaries rather than by attachment to the original intervention.
---

## `[evidence-triggered-reallocation]`

**Aliases:** `adaptive resource reallocation`, `evidence-based reallocation`  
**Taxon:** Adaptive Execution → Resource Shift Triggered by Outcome Evidence  
**Outcome signature:** The transfer of budget, capacity, time, or authority between interventions when predefined evidence shows materially different expected outcome contributions.  
**Implicit checklist:** Evidence trigger, current allocations, candidate reallocations, expected contribution update, constraints, decision authority, transition cost, timing, and audit record.  
**Description cues:** move resources when the evidence says another path has higher expected value  
**Decision levers:** trigger threshold, transfer amount, switching cost, and authority  
**Boundary:** Not reactive reprioritization based on attention or anecdote; the reallocation rule and evidence basis must be declared.  
**Use when:** Scarce resources should follow updated causal value rather than sunk cost or original plans.  
**Checklist strength:** Level C
---

## `[causal-learning]`

**Aliases:** `adaptive learning`, `causal model learning`  
**Taxon:** Adaptive Execution → Updating the Theory of What Produces the Outcome  
**Outcome signature:** The systematic updating of causal beliefs, mechanisms, dependencies, and intervention choices from observed evidence during execution.  
**Implicit checklist:** Current causal model, uncertain links, learning questions, evidence collection, update method, decision consequences, version history, and next tests.  
**Description cues:** learn what is actually causing the result; update the pathway as evidence arrives  
**Decision levers:** test design, information value, update cadence, and decision coupling  
**Boundary:** Not generic retrospection or performance reporting; learning must alter causal beliefs or action selection.  
**Use when:** Execution occurs under causal uncertainty and must improve the model while pursuing the outcome.  
**Checklist strength:** Level C
---

## `[assumption-invalidation]`

**Aliases:** `assumption failure`, `hypothesis invalidation`  
**Taxon:** Adaptive Execution → Declared Causal Premise Falsified  
**Outcome signature:** The formal determination that an assumption supporting the outcome path is no longer credible enough to govern execution.  
**Implicit checklist:** Assumption, role in causal path, expected evidence, invalidating observation, confidence, affected decisions, owner, immediate controls, and replacement hypothesis.  
**Description cues:** the plan depended on X and evidence now shows X is false  
**Decision levers:** falsification threshold, blast radius, response urgency, and replacement  
**Boundary:** Not mere surprise or disagreement; the assumption, evidence rule, and affected causal links must be explicit.  
**Use when:** Continuing the current intervention would preserve activity while breaking the causal chain to the outcome.  
**Checklist strength:** Level C
---

## `[recovery-action]`

**Aliases:** `corrective action`, `outcome recovery action`  
**Taxon:** Adaptive Execution → Action to Restore a Threatened Outcome Path  
**Outcome signature:** A bounded intervention taken to restore realization probability, recover a missed condition, or return performance above an outcome threshold.  
**Implicit checklist:** Deviation, root or proximate cause, target condition, action, owner, timing, evidence, side effects, stop rule, and escalation.  
**Description cues:** restore the path; correct the shortfall; recover after threshold breach  
**Decision levers:** speed, reversibility, root-cause fit, and evidence  
**Boundary:** Not automatic continuation, generic mitigation, or schedule recovery; the action must repair the causal path to the outcome.  
**Use when:** Evidence shows the current trajectory will miss acceptance but the outcome remains achievable.  
**Checklist strength:** Level C
---

## `[intervention-replacement]`

**Aliases:** `strategy replacement`, `treatment replacement`, `pivot`  
**Taxon:** Adaptive Execution → Substitute Causal Action  
**Outcome signature:** The deliberate retirement of an underperforming or invalid intervention and substitution of another intervention aimed at the same target outcome.  
**Implicit checklist:** Target outcome preserved, incumbent intervention, failure evidence, replacement options, comparative contribution, transition cost, constraints, rollback, owner, and acceptance.  
**Description cues:** stop doing the current thing and use a different causal path to the same result  
**Decision levers:** switch threshold, replacement readiness, sunk cost, and transition risk  
**Boundary:** Not scope abandonment or goal drift; the outcome remains fixed unless acceptance authority changes it.  
**Use when:** The current mechanism or action is disproven, dominated, blocked, or too slow.  
**Checklist strength:** Level C
---

## `[outcome-preserving-replanning]`

**Aliases:** `outcome-led replanning`, `benefit-preserving replanning`  
**Taxon:** Adaptive Execution → Plan Change With Fixed Result Contract  
**Outcome signature:** The reconstruction of activities, outputs, sequencing, and interventions while holding the target outcome, acceptance conditions, and protected constraints constant.  
**Implicit checklist:** Locked outcome contract, invalidated assumptions, current state, remaining constraints, feasible interventions, updated causal path, owners, evidence plan, and decision record.  
**Description cues:** change the plan, not the intended result; rebuild the route around new facts  
**Decision levers:** intervention set, sequence, resource allocation, and learning plan  
**Boundary:** Not plan maintenance, rescheduling, or silent target reduction; any change to the outcome contract requires separate authority.  
**Use when:** Execution has changed enough that the original plan is no longer causal, feasible, or dominant.  
**Checklist strength:** Level C

# XIII. Class X — Outcome Governance

These tokens establish how strategic intent, evidence, authority, and acceptance remain coherent across contributors and through changes in context.
---

## `[objective-hierarchy]`

**Aliases:** `goal hierarchy`, `strategic objective hierarchy`  
**Taxon:** Governance → Ordered Strategic Intent  
**Outcome signature:** A structured hierarchy linking enterprise or mission objectives to subordinate outcomes, benefits, programmes, and operating decisions.  
**Implicit checklist:** Top-level objectives, subordinate objectives and outcomes, contribution links, priorities, conflicts, owners, measures, decision horizons, and change authority.  
**Description cues:** show which outcomes serve which higher objective; keep local goals subordinate  
**Decision levers:** levels, precedence, conflict rules, ownership, and traceability  
**Boundary:** Not an organization chart, task tree, or flat list of goals; the hierarchy governs tradeoffs and contribution upward.  
**Use when:** Several outcomes compete and decisions require an explicit statement of which objective outranks which.  
**Checklist strength:** Level C
---

## `[outcome-accountability]`

**Aliases:** `results accountability`, `accountability for outcomes`  
**Taxon:** Governance → Answerability for Realized Change  
**Outcome signature:** The governance arrangement that makes named parties answerable for target outcomes, evidence, interventions, corrective action, and transparent status.  
**Implicit checklist:** Outcome, accountable owner, contributors, authority, reporting, evidence duties, exception handling, continuity, consequences, and acceptance relationship.  
**Description cues:** who answers for the result, not merely task completion  
**Decision levers:** authority, reporting, consequences, continuity, and contributor alignment  
**Boundary:** Not responsibility for activities or deliverables; accountability remains attached to external realization even when execution is delegated.  
**Use when:** Cross-functional work otherwise allows every contributor to complete tasks while no one owns the result.  
**Checklist strength:** Level C
---

## `[decision-rights]`

**Aliases:** `decision authority matrix`, `governance rights`  
**Taxon:** Governance → Allocation of Decision Authority  
**Outcome signature:** The explicit allocation of who can propose, decide, approve, veto, execute, review, and reverse outcome-relevant decisions.  
**Implicit checklist:** Decision classes, roles, thresholds, consultation, approval, veto, delegation, emergency authority, records, and conflict resolution.  
**Description cues:** who decides what; who can change target, spend, intervention, threshold, or acceptance  
**Decision levers:** decision class, threshold, delegation, veto, and reversibility  
**Boundary:** Not `[authority-constraint]`; decision rights allocate powers across roles, while authority constraints bound what any role or agent may do.  
**Use when:** Execution spans multiple actors and requires deterministic authority rather than consensus theater.  
**Checklist strength:** Level C
---

## `[exception-threshold]`

**Aliases:** `variance threshold`, `tolerance threshold`, `management-by-exception threshold`  
**Taxon:** Governance → Trigger for Governance Intervention  
**Outcome signature:** A predefined deviation in outcome, benefit, constraint, risk, evidence quality, or forecast that requires escalation, review, or authority-level action.  
**Implicit checklist:** Variable, baseline or target, threshold, direction, duration, detection method, response, escalation recipient, and reset rule.  
**Description cues:** escalate only when variance exceeds; intervene when the path leaves tolerance  
**Decision levers:** magnitude, duration, sensitivity, and response level  
**Boundary:** Not the realization threshold; realization decides whether the outcome counts, while exception thresholds decide when governance must intervene during execution.  
**Use when:** Senior attention should be triggered by material exceptions rather than routine activity.  
**Checklist strength:** Level C
---

## `[escalation-authority]`

**Aliases:** `escalation owner`, `higher decision authority`  
**Taxon:** Governance → Authority Receiving Material Exceptions  
**Outcome signature:** The named role empowered to resolve outcome-threatening conflicts, authorize exceptions, change resources, or amend the outcome contract.  
**Implicit checklist:** Triggering issue, authority role, powers, information package, response time, delegation, unresolved path, and decision record.  
**Description cues:** who can break the deadlock; who can authorize deviation or change the contract  
**Decision levers:** scope, response time, powers, and unresolved escalation  
**Boundary:** Not an escalation path alone; the authority must possess sufficient decision power to resolve the class of exception.  
**Use when:** A contributor or outcome owner lacks authority to remove a blocker or reconcile conflicting objectives.  
**Checklist strength:** Level C
---

## `[evidence-review]`

**Aliases:** `outcome evidence review`, `benefits review`, `results review`  
**Taxon:** Governance → Structured Examination of Realization Evidence  
**Outcome signature:** A recurring or event-triggered governance process that tests outcome status, causal assumptions, benefit realization, evidence quality, and required decisions.  
**Implicit checklist:** Review cadence or trigger, decision questions, evidence package, attendees, standards, challenge role, decisions, actions, and record.  
**Description cues:** review what the evidence says about whether the outcome path is working  
**Decision levers:** cadence, challenge rigor, decision coupling, and action closure  
**Boundary:** Not a status meeting or presentation of selected metrics; the review must test claims and produce governance decisions.  
**Use when:** Outcome execution requires periodic adjudication of evidence, assumptions, and resource allocation.  
**Checklist strength:** Level C
---

## `[outcome-status]`

**Aliases:** `result status`, `realization status`  
**Taxon:** Governance → Evidence-Backed State of the Outcome  
**Outcome signature:** A controlled classification of the current outcome trajectory or realization state based on defined evidence and thresholds.  
**Implicit checklist:** Status vocabulary, criteria, evidence timestamp, current value, forecast, confidence, blockers, assumptions, owner, and next decision.  
**Description cues:** on track, at risk, off track, realized, sustained, invalidated—with reasons  
**Decision levers:** status states, thresholds, forecast confidence, and freshness  
**Boundary:** Not a subjective red-amber-green label or percent complete; status must refer to outcome evidence and forecast, not activity completion.  
**Use when:** Governance needs a compact but non-deceptive representation of realization state.  
**Checklist strength:** Level C
---

## `[acceptance-authority]`

**Aliases:** `outcome approver`, `benefit acceptance authority`, `accepting authority`  
**Taxon:** Governance → Authorized Outcome Acceptance  
**Outcome signature:** The named person or body empowered to determine that acceptance conditions are satisfied, approve exceptions, and close or reopen the outcome obligation.  
**Implicit checklist:** Authority identity, scope, evidence standard, independence, quorum or sign-off rule, exceptions, revocation, record, and conflicts of interest.  
**Description cues:** who is allowed to say the result counts; who signs off the outcome  
**Decision levers:** independence, scope, quorum, exception power, and revocation  
**Boundary:** Not the outcome owner or producer by default; self-acceptance weakens assurance unless explicitly authorized and appropriate.  
**Use when:** Completion requires an authoritative decision rather than unilateral declaration by the executing agent or team.  
**Checklist strength:** Level C

## Evidence-Chain Placement

The principal evidence classes align as follows:

```text
[INPUT] → enables [ACTIVITY] → produces [OUTPUT]
    → contributes to [INTERMEDIATE OUTCOME]
    → culminates in [FINAL OUTCOME]
    → creates [BENEFIT] or [DISBENEFIT]

[LEADING INDICATOR] observes an earlier causal signal.
[LAGGING INDICATOR] confirms the realized result after the fact.
[PROXY MEASURE] substitutes for a construct that is not directly observable.
[COUNTERMETRIC] detects harm, displacement, or gaming.
[VANITY METRIC] appears favorable without sufficient causal or decision value.
```


---

# XIV. Outcome Composition Patterns

The highest leverage comes from combining tokens that constrain different executive dimensions. Do not stack synonyms. Use the smallest set that fixes the outcome, acceptance, causal path, constraints, prioritization, adaptation, and authority.

## 1. Commercial revenue realization

```text
[target-outcome]
+ [business-result]
+ [qualifying-event]
+ [realization-threshold]
+ [attribution-boundary]
+ [time-constraint]
+ [budget-constraint]
+ [results-chain]
+ [expected-outcome-contribution]
+ [bottleneck-contribution]
+ [countermetric]
+ [acceptance-authority]
```

Prompt shape:

> Establish the present commercial state. Define the target outcome as collected revenue from qualifying non-test customers, not leads, proposals, verbal commitments, or invoiced amounts. Specify the qualifying event, realization threshold, attribution boundary, time and budget constraints, causal path from market contact to payment, current bottleneck, and countermetrics for refunds, unprofitable fulfillment, and invalid customer fit. Prioritize interventions by expected outcome contribution and time-to-outcome. Return completion proof accepted by the named commercial authority.

## 2. Website redesign tied to actual conversion

```text
[target-state]
+ [external-effect]
+ [benefit]
+ [acceptance-condition]
+ [leading-indicator]
+ [lagging-indicator]
+ [countermetric]
+ [post-implementation-verification]
```

Prompt shape:

> Treat deployment of the approved site as a target state, not the final outcome. Define the external effect as qualifying visitors reaching and completing the intended conversion path. Define the resulting business benefit, acceptance conditions, leading evidence from path progression, lagging evidence from verified inquiries or purchases, and countermetrics for low-quality conversion, abandonment, and operational failure. Verify the benefit after implementation rather than closing at launch.

## 3. Experimental engineering prototype

```text
[present-state]
+ [target-outcome]
+ [state-transition]
+ [causal-mechanism]
+ [intervention]
+ [counterfactual]
+ [quality-floor]
+ [verification-method]
+ [evidence-standard]
+ [confounder]
+ [completion-proof]
```

Prompt shape:

> Define the present physical baseline and the target measurable effect. State the proposed causal mechanism and the prototype intervention. Specify the counterfactual or control condition, confounders, instrumentation, verification method, uncertainty, minimum quality floor, realization threshold, and evidence standard. The prototype artifact does not count as success; completion requires a reproducible evidence package showing the target effect under the declared conditions.

## 4. Operational transformation and benefits realization

```text
[objective-hierarchy]
+ [target-outcome]
+ [outcome-tree]
+ [benefit-profile]
+ [realization-plan]
+ [benefit-owner]
+ [benefit-dependency]
+ [benefit-leakage]
+ [sustained-benefit]
+ [post-implementation-verification]
```

Prompt shape:

> Trace the transformation from the governing objective through contributing outcomes and operational benefits. Create one benefit profile per distinct stakeholder advantage. Assign an operational benefit owner, realization date, dependencies, leakage risks, sustainment period, and verification method. Delivery closure must transfer active benefits governance rather than terminate it.

## 5. Adaptive portfolio execution

```text
[objective-hierarchy]
+ [expected-outcome-contribution]
+ [probability-of-realization]
+ [value-at-stake]
+ [opportunity-cost]
+ [dominance]
+ [sequencing-rule]
+ [evidence-triggered-reallocation]
+ [causal-learning]
+ [exception-threshold]
+ [decision-rights]
```

Prompt shape:

> Rank candidate work by expected contribution to the governing outcomes, probability of realization, time-to-outcome, value-at-stake, and opportunity cost. Eliminate dominated options before weighted tradeoff. Define sequencing rules from causal dependencies and bottlenecks. Reallocate resources when evidence crosses declared thresholds. Preserve decision rights and record every change to the causal model.

## 6. Outcome-preserving recovery

```text
[outcome-status]
+ [assumption-invalidation]
+ [recovery-action]
+ [intervention-replacement]
+ [outcome-preserving-replanning]
+ [non-negotiable-condition]
+ [guardrail]
+ [escalation-authority]
```

Prompt shape:

> Determine which causal assumption failed and how it changes the outcome forecast. Preserve the target outcome, acceptance conditions, non-negotiable conditions, and guardrails. Compare recovery and replacement interventions by expected contribution, switching cost, and time-to-outcome. Escalate only decisions outside delegated authority. Rebuild the plan around the surviving causal path.

---

# XV. Outcome Prompt Grammar

Use this compact structure:

```text
OUTCOME CONTRACT
Define the [PRESENT STATE].
Specify the [TARGET OUTCOME], [TARGET STATE], [STATE TRANSITION], and [EXTERNAL EFFECT].
Name the [BENEFICIARY], [OUTCOME OWNER], expected [BENEFIT], and material [DISBENEFITS].

ACCEPTANCE CONTRACT
Express [OUTCOME CRITERIA] and [ACCEPTANCE CONDITIONS].
Name the [QUALIFYING EVENT], [REALIZATION THRESHOLD], [EVIDENCE STANDARD],
[VERIFICATION METHOD], [ATTRIBUTION BOUNDARY], and required [COMPLETION PROOF].

CONSTRAINT CONTRACT
Bind the strategy to [TIME], [BUDGET], [CAPACITY], [AUTHORITY], and [LEGAL CONSTRAINTS].
Protect the [QUALITY FLOOR], [NON-NEGOTIABLE CONDITIONS], and [GUARDRAILS].

CAUSAL CONTRACT
Build an [OUTCOME TREE] and [RESULTS CHAIN].
Explain the [THEORY OF CHANGE], [CAUSAL MECHANISMS], and [IMPACT PATHWAYS].
Mark [NECESSARY], [SUFFICIENT], [ENABLING], and [INTERMEDIATE] conditions.
State [COUNTERFACTUAL], [CONFOUNDERS], [CAUSAL UNCERTAINTY], and bounded [CONTRIBUTION CLAIMS].

PRIORITIZATION CONTRACT
Rank interventions by [EXPECTED OUTCOME CONTRIBUTION], [PROBABILITY OF REALIZATION],
[TIME TO OUTCOME], [VALUE AT STAKE], [BOTTLENECK CONTRIBUTION],
[MARGINAL CONTRIBUTION], and [OPPORTUNITY COST].
Eliminate [DOMINATED] options and apply an explicit [SEQUENCING RULE].

EVIDENCE CONTRACT
Separate [INPUTS], [ACTIVITIES], [OUTPUTS], [INTERMEDIATE OUTCOMES], and [FINAL OUTCOMES].
Name [LEADING INDICATORS], [LAGGING INDICATORS], validated [PROXY MEASURES],
and [COUNTERMETRICS]. Reject [VANITY METRICS].

REALIZATION CONTRACT
Create [BENEFIT PROFILES] and a [REALIZATION PLAN].
Assign [BENEFIT OWNERS], [REALIZATION DATES], [BENEFIT DEPENDENCIES],
[LEAKAGE CONTROLS], and [SUSTAINMENT] requirements.

ADAPTIVE GOVERNANCE
Define [EVIDENCE-TRIGGERED REALLOCATION], [ASSUMPTION INVALIDATION],
[RECOVERY ACTION], [INTERVENTION REPLACEMENT], and [OUTCOME-PRESERVING REPLANNING].
Set [DECISION RIGHTS], [EXCEPTION THRESHOLDS], [ESCALATION AUTHORITY],
[EVIDENCE REVIEW], [OUTCOME STATUS], and [ACCEPTANCE AUTHORITY].

EVIDENCE ARTIFACT
Return an [OUTCOME EXECUTION MANIFEST] and [COMPLETION PROOF].
```

## Refined Prompt Example: Revenue Outcome Under an Executive Deadline

```text
The governing target outcome is more than $30,000 in collected, non-refunded revenue
from qualifying customers by the named realization date.

PRESENT STATE
Establish current deployed assets, working offers, active channels, reachable accounts,
existing pipeline, fulfillment capacity, and cash or authority constraints from evidence.

ACCEPTANCE
A qualifying event is successful settlement of customer funds for an accepted offer.
Leads, meetings, verbal intent, signed proposals without payment, invoices, test transactions,
and transfers from related parties do not count.
Completion proof must reconcile payment records to qualifying customers and accepted offers.

CAUSAL PATH
Construct the results chain from reachable demand through relevant contact, response,
qualification, offer, commitment, payment, and deliverable acceptance.
Identify the current bottleneck and every necessary condition to payment.

PRIORITIZATION
At each decision point, select work by expected collected-revenue contribution,
probability of realization before the deadline, time-to-outcome, bottleneck relief,
capacity fit, and opportunity cost.
Do not prioritize by visual polish, task age, effort already spent, or activity volume.

EXECUTION LAYERS
Translate the executive deadline into local constraints only where timing changes the task.
Do not transmit urgency as a substitute for acceptance criteria, quality floors, or causal logic.

ADAPTATION
Invalidate an intervention when evidence crosses its failure threshold.
Reallocate immediately to a non-dominated alternative while preserving the revenue outcome,
qualifying-event definition, budget constraint, fulfillment quality floor, and legal guardrails.

GOVERNANCE
Return an outcome execution manifest showing the active causal model, evidence,
allocation decisions, outcome forecast, exceptions, and residual gaps.
```

---

# XVI. Outcome Execution Manifest

`[outcome-execution-manifest]` is the recommended companion artifact for every outcome-governed task.

## Definition

A machine-readable and human-auditable record of the outcome contract, causal model, current evidence, intervention decisions, benefits realization, and acceptance status.

## Required Fields

```yaml
outcome_execution_manifest:
  original_request: string
  interpretation:
    target_outcome: string
    present_state: object
    target_state: object
    state_transition: string
    external_effect: string
    business_result: string | null
    beneficiary: [string]
    outcome_owner: string

  acceptance:
    outcome_criteria: [object]
    acceptance_conditions: [object]
    qualifying_events: [object]
    realization_thresholds: [object]
    evidence_standard: string
    verification_methods: [object]
    attribution_boundary: object
    acceptance_authority: string
    completion_proof_location: string | null

  constraints:
    time: [object]
    budget: [object]
    capacity: [object]
    authority: [object]
    legal: [object]
    quality_floor: [object]
    non_negotiable_conditions: [object]
    guardrails: [object]

  causal_model:
    outcome_tree: object
    results_chain: object
    theory_of_change: object
    causal_mechanisms: [object]
    dependencies: [object]
    necessary_conditions: [object]
    sufficient_conditions: [object]
    enabling_conditions: [object]
    intermediate_outcomes: [object]
    counterfactual: object | null
    confounders: [object]
    causal_uncertainties: [object]
    contribution_claims: [object]

  prioritization:
    candidate_interventions: [object]
    expected_outcome_contribution: [object]
    probability_of_realization: [object]
    time_to_outcome: [object]
    value_at_stake: [object]
    bottleneck_contribution: [object]
    marginal_contribution: [object]
    opportunity_cost: [object]
    dominated_options: [object]
    sequencing_rule: object
    selected_interventions: [object]

  evidence:
    inputs: [object]
    activities: [object]
    outputs: [object]
    leading_indicators: [object]
    lagging_indicators: [object]
    proxy_measures: [object]
    vanity_metrics_rejected: [object]
    countermetrics: [object]
    evidence_strength: [object]

  benefits_realization:
    benefit_profiles: [object]
    disbenefits: [object]
    realization_plan: object
    benefit_owners: [object]
    realization_dates: [object]
    benefit_dependencies: [object]
    sustained_benefit_requirements: [object]
    benefit_leakage: [object]
    post_implementation_verification: object

  adaptation:
    assumptions: [object]
    invalidation_rules: [object]
    reallocation_triggers: [object]
    recovery_actions: [object]
    replacement_interventions: [object]
    outcome_preserving_replans: [object]

  governance:
    objective_hierarchy: object
    outcome_accountability: [object]
    decision_rights: [object]
    exception_thresholds: [object]
    escalation_authority: [object]
    evidence_reviews: [object]
    outcome_status: object
    decisions: [object]

  unresolved:
    assumptions: [string]
    evidence_gaps: [string]
    external_dependencies: [string]
    authority_gaps: [string]
    residual_risks: [string]
```

## Why It Matters

Outcome terms compress extensive executive obligations. That compression can hide assumptions, false causal links, metric substitution, and silent target changes. The manifest exposes the complete inferred contract while preserving the leverage of high-gravity terminology.

## Prompt Shape

> Infer the smallest sufficient outcome-token stack from the request. Preserve the user's target outcome and constraints. Expand every token into explicit obligations. Return an outcome execution manifest before planning, update it from evidence during execution, and close only with completion proof accepted by the named authority.

---

# XVII. Semantic Compiler Inference Rules

1. **Resolve the external change before choosing work.** Do not begin with tasks, artifacts, channels, or methods.
2. **Preserve the user's outcome; infer means separately.** Methods are replaceable unless explicitly locked as non-negotiable.
3. **Separate state, outcome, result, benefit, and impact.** Do not collapse them into “success.”
4. **Promote external effects above outputs.** When the user names an artifact, ask what change the artifact must cause.
5. **Bind numbers to recognition rules.** Revenue, users, defects, time, and savings require units, periods, inclusion rules, and reversals.
6. **Establish present state from evidence.** Unknown baselines remain unknown; do not manufacture them for apparent completeness.
7. **Convert hard language into typed constraints.** Determine whether the restriction concerns time, budget, capacity, authority, law, quality, invariants, or guardrails.
8. **Do not propagate executive urgency as generic pressure.** Translate it into local deadlines, sequence rules, and exception thresholds only where it changes the causal path.
9. **Create an acceptance contract before execution.** Define what counts, what does not count, how it is verified, and who accepts it.
10. **Distinguish necessary, sufficient, and enabling conditions.** Do not label every dependency “critical.”
11. **Expose the causal mechanism.** An arrow between activity and outcome is not an explanation.
12. **State the counterfactual for causal claims.** If a counterfactual cannot be estimated, downgrade attribution to a bounded contribution claim.
13. **Preserve causal uncertainty.** Propose tests or learning actions instead of laundering uncertainty into certainty.
14. **Prioritize by expected outcome contribution.** Do not rank by effort, visibility, ease, stakeholder volume, or chronological arrival unless they affect realization.
15. **Identify the active bottleneck.** Additional work outside the limiting condition requires an explicit reason.
16. **Eliminate dominated alternatives.** Do not spend analysis or execution capacity on options that are no better on any declared dimension.
17. **Separate indicators by causal position.** Inputs, activities, outputs, intermediate outcomes, and final outcomes remain distinct.
18. **Require validation for proxies.** A proxy cannot inherit the authority of the underlying outcome by naming convention.
19. **Add a countermetric whenever optimization can transfer harm.** Primary metric improvement is not net benefit by default.
20. **Assign owners with authority.** A role without sufficient control, tenure, or escalation power is not an accountable owner.
21. **Carry benefits past project closure.** Transfer benefit profiles, measurement, and ownership into operations.
22. **Replan around evidence, not sunk cost.** The target outcome remains fixed unless the acceptance authority changes it.
23. **Keep the interpretation trace.** Record inferred tokens, rejected near-neighbors, assumptions, source terms, and changes to the outcome contract.
24. **Close with proof, not prose.** Status narratives cannot substitute for accepted evidence.

---

# XVIII. Diagnostic Questions

Before executing an outcome-governed task, answer:

1. What is observably true now?
2. What specifically must become true?
3. What changed subject, population, system, market, or environment defines the outcome?
4. Which part is a target state, which part is an external effect, and which part is a benefit?
5. Who receives the benefit and who bears disbenefits?
6. Who owns the outcome, and do they possess enough authority to redirect contributing work?
7. What event or measurement causes the outcome to count?
8. What threshold, duration, population, and evidence standard apply?
9. Who has authority to accept completion?
10. Which constraints remove strategies from the feasible set?
11. Which condition is necessary? Which condition or set is sufficient? Which conditions merely enable?
12. What causal mechanism connects the selected intervention to the outcome?
13. What would have happened without the intervention?
14. Which alternative causes or confounders can explain the same observation?
15. What is the current bottleneck in the results chain?
16. Which intervention has the greatest expected outcome contribution per scarce unit?
17. What is the time-to-outcome, not merely the task duration?
18. Which leading indicator genuinely predicts or transmits the outcome?
19. Which lagging indicator confirms realization?
20. Which metric can improve while the outcome worsens?
21. What evidence invalidates the current assumption or intervention?
22. What resources move when that evidence appears?
23. Who owns each benefit after implementation?
24. When and how will sustained benefit be verified?
25. What exact evidence package closes the obligation?

If an answer is unavailable:

> State the missing information as an explicit assumption or evidence gap. Select the least assumptive viable action that increases outcome realization or causal knowledge without violating a constraint.

---

# XIX. Failure Modes

## 1. Goal laundering

Aspirational language is restated as a target outcome without specifying changed subject, baseline, magnitude, timeframe, beneficiary, or evidence.

Fix:

> Convert the aspiration into a measurable external state change and list unresolved fields.

## 2. Activity substitution

Meetings, messages, coding time, tests, or outreach volume are reported as progress toward the outcome without a causal link.

Fix:

> Classify each measure as input, activity, output, intermediate outcome, or final outcome.

## 3. Output substitution

The artifact is delivered and treated as the result even though adoption, use, or external effect has not occurred.

Fix:

> Define the external effect and post-implementation verification separately from artifact acceptance.

## 4. Target without baseline

A target value exists but the current state, trend, population, or measurement method is unknown.

Fix:

> Establish the present state or mark the first intervention as baseline acquisition.

## 5. State without transition

Present and desired states are listed with no causal path, transition risks, or intermediate conditions.

Fix:

> Specify the state transition and causal dependencies.

## 6. Deadline used as motivation

Urgency is transmitted as pressure rather than converted into time constraints, sequence rules, and exception thresholds.

Fix:

> Keep executive urgency at the governance layer; pass only causally relevant local timing obligations downward.

## 7. Benefit without beneficiary

Value is asserted without identifying who receives it, when, and under which conditions.

Fix:

> Define the beneficiary and distribution of benefits and disbenefits.

## 8. Owner without authority

An outcome or benefit owner is named but lacks operational control, budget, decision rights, or escalation power.

Fix:

> Align accountability with sufficient authority or define enforceable escalation.

## 9. Threshold without verification

A numerical target is named without data source, recognition rule, uncertainty, timing, or method.

Fix:

> Pair every realization threshold with an evidence standard and verification method.

## 10. Qualifying-event ambiguity

Test events, duplicates, reversals, refunds, internal transfers, or invalid cases can be counted as success.

Fix:

> Define actor, event, validity checks, exclusions, deduplication, and reversal handling.

## 11. Proxy promoted to outcome

A convenient surrogate is reported as realized benefit without validation.

Fix:

> Preserve the target construct, state proxy validity limits, and schedule direct verification.

## 12. Leading indicator promoted to proof

An early causal signal is treated as final evidence because the actual outcome is delayed.

Fix:

> Use the signal for adaptive decisions while reserving acceptance for lagging evidence.

## 13. Attribution without counterfactual

An observed change after intervention is credited to the intervention without estimating what would have happened otherwise.

Fix:

> Add a comparison strategy or downgrade to a bounded contribution claim.

## 14. Theory-of-change theater

A diagram links boxes with arrows but omits mechanisms, assumptions, context, alternatives, and evidence.

Fix:

> Require an explanation and test for every material causal link.

## 15. Necessary and sufficient conditions conflated

A required condition is treated as if it guarantees success, or a helpful enabler is treated as mandatory.

Fix:

> Classify each condition logically and state the evidence supporting that classification.

## 16. Constraint laundering

A preference is called non-negotiable, or a hard legal, authority, quality, or capacity boundary is treated as a tradeoff.

Fix:

> Type each constraint and name the authority that can amend it.

## 17. Vanity metric governance

Executives receive attractive numbers that neither predict nor confirm the target outcome.

Fix:

> Replace them with causal leading indicators, realized lagging indicators, and countermetrics.

## 18. Prioritization by motion

Work is ranked by urgency, visibility, ease, stakeholder insistence, or apparent busyness.

Fix:

> Score expected contribution, realization probability, time-to-outcome, bottleneck relief, and opportunity cost.

## 19. Sunk-cost sequencing

The current intervention retains resources because it is already underway despite being dominated or causally invalidated.

Fix:

> Apply evidence-triggered reallocation and compare only future costs and outcome contributions.

## 20. Silent target reduction

A replanning exercise changes the outcome, threshold, beneficiary, or evidence standard to make completion easier.

Fix:

> Lock the outcome contract; require acceptance authority for amendments.

## 21. Benefits orphaned at delivery

The project closes without operational benefit owners, measurement, realization actions, or sustained-value review.

Fix:

> Transfer benefit profiles and the realization plan before closure.

## 22. Benefit double counting

Several projects or interventions claim the same realized value without an attribution boundary.

Fix:

> Define shared contribution, allocation rules, and portfolio-level reconciliation.

## 23. Self-acceptance

The producing agent or team declares success without independent or authorized acceptance.

Fix:

> Name the acceptance authority and required evidence package.

## 24. Evidence-review theater

A recurring meeting consumes status reports but does not test causal claims, decide reallocations, or close exceptions.

Fix:

> Bind every review to explicit decision questions and authorities.

## 25. False precision

Probability, effect size, time-to-outcome, or value-at-stake is expressed as an exact number unsupported by evidence.

Fix:

> Use ranges, scenarios, confidence levels, and sensitivity analysis appropriate to evidence strength.

## 26. Over-stacking

Too many outcome tokens create duplicated controls, conflicting owners, and an unusable manifest.

Fix:

> Select one primary token per required semantic function and add secondary tokens only when they alter a decision or acceptance condition.

---

# XX. Upgrade Map

```text
finish the website
→ reach the [target-state] of a deployed site and verify the intended [external-effect]

get customers
→ define the [target-outcome], [qualifying-event], [realization-threshold], and [attribution-boundary]

make $30,000
→ define the [business-result], recognition rule, timeframe, exclusions, and [completion-proof]

work faster
→ reduce [time-to-outcome] without violating the [quality-floor] or [guardrails]

prioritize the important work
→ rank by [expected-outcome-contribution], [bottleneck-contribution], and [opportunity-cost]

make a plan
→ build a [results-chain], [theory-of-change], and [sequencing-rule]

show progress
→ separate [activity], [output], [intermediate-outcome], and [final-outcome]

find an early metric
→ define a causally justified [leading-indicator]

use a convenient metric
→ define and validate a [proxy-measure] and add a [countermetric]

prove it worked
→ specify [counterfactual], [verification-method], [evidence-standard], and [completion-proof]

this action caused the result
→ make a bounded [contribution-claim] or perform defensible [attribution]

adapt based on evidence
→ use [assumption-invalidation], [evidence-triggered-reallocation], and [causal-learning]

pivot
→ perform [intervention-replacement] while preserving the outcome contract

recover the project
→ perform a [recovery-action] against the broken causal dependency

protect the essentials
→ specify [non-negotiable-condition], [quality-floor], and [guardrail]

realize the benefits
→ create [benefit-profile], [realization-plan], [benefit-owner], and [post-implementation-verification]

keep benefits from fading
→ define [sustained-benefit], [benefit-dependency], and [benefit-leakage]

hold someone accountable
→ assign [outcome-accountability], [decision-rights], and [escalation-authority]

report status
→ return evidence-backed [outcome-status] against thresholds and forecast

accept completion
→ require [acceptance-authority] and [completion-proof]
```

---

# XXI. Cross-Manual Composition

## Outcome-governed commercial website

```text
OUTCOME
[target-outcome] + [external-effect] + [benefit] + [outcome-criterion]

COMMERCIAL
[ideal-customer-profile] + [positioning] + [conversion-path]

CODING
[company-homepage] + [intake-flow] + [case-study]

RUNTIME
[event-driven-runtime] + [lead-routing] + [audit-journal]

AUTHORITY / BOUNDARY
[canonical-visual-contract] + [production-ready] + [sales-ready]

EVIDENCE
[leading-indicator] + [lagging-indicator] + [countermetric]
+ [outcome-execution-manifest] + [acceptance-manifest]
```

## Outcome-governed sales execution

```text
OUTCOME
[business-result] + [qualifying-event] + [realization-threshold]
+ [expected-outcome-contribution] + [time-to-outcome]

COMMERCIAL
[target-account-list] + [buying-center] + [sales-trigger]
+ [sales-cadence] + [opportunity-qualification]

RUNTIME
[workflow-runtime] + [approval-gate] + [callback-correlator]
+ [reconciliation-loop]

BOUNDARY
[operationally-ready] + [auditable]
```

## Outcome-governed engineering experiment

```text
OUTCOME
[target-outcome] + [causal-mechanism] + [counterfactual]
+ [verification-method] + [evidence-standard]

CODING / ARTIFACT
[simulation-lab] + [data-explorer] + [test-report]

RUNTIME
[sensor-ingestion] + [hard-real-time-loop] or [batch-runtime]
+ [provenance-trace] + [deterministic-replay]

BOUNDARY
[test-ready] + [calibration-ready] + [reproducible]
+ [replication-ready]
```

## Outcome-governed organizational change

```text
OUTCOME
[objective-hierarchy] + [outcome-tree] + [benefit-profile]
+ [realization-plan] + [benefit-owner] + [sustained-benefit]

CODING
[benefits-dashboard] + [decision-table] + [review-queue]

RUNTIME
[workflow-runtime] + [exception-queue] + [escalation-path]
+ [audit-journal]

BOUNDARY
[operationally-ready] + [handoff-ready] + [audit-ready]
```

## Outcome semantic compiler

```text
CODING
[ontology-editor] + [decision-table] + [prompt-workbench]

RUNTIME
[semantic-prompt-compiler] + [intent-resolver] + [ontology-mapper]
+ [token-stack-resolver] + [obligation-expander] + [ambiguity-gate]
+ [interpretation-trace] + [output-validator]

OUTCOME
[target-outcome] + [acceptance-condition] + [causal-dependency]
+ [expected-outcome-contribution] + [outcome-preserving-replanning]

BOUNDARY
[contract-faithful] + [traceable] + [prompt-regression-tested]
```

---

# XXII. Compact Secondary Outcome Registry

These terms are valuable companions but are not expanded as primary entries in this edition.

## Strategic intent and results structure

`[objective]` `[strategic-objective]` `[result]` `[impact]` `[logic-model]` `[results-framework]` `[benefits-map]` `[benefits-register]` `[critical-success-factor]`

## Measurement and target control

`[baseline]` `[target-value]` `[tolerance]` `[measurement-model]` `[indicator-protocol]` `[data-quality-rule]` `[confidence-interval]` `[minimum-detectable-effect]`

## Causal design and evaluation

`[assumption]` `[mediator]` `[moderator]` `[spillover]` `[contamination]` `[selection-bias]` `[process-evaluation]` `[impact-evaluation]` `[value-for-money-evaluation]` `[sensitivity-analysis]`

## Benefits economics and distribution

`[deadweight]` `[displacement]` `[substitution-effect]` `[distributional-effect]` `[social-value]` `[benefit-cost-ratio]` `[net-present-value]` `[recurring-benefit]` `[one-time-benefit]`

## Adaptive decision analysis

`[scenario-analysis]` `[value-of-information]` `[real-option]` `[reversibility]` `[switching-cost]` `[kill-criterion]` `[stop-rule]` `[pivot-trigger]` `[stage-gate]`

## Governance and assurance

`[decision-log]` `[outcome-register]` `[benefits-realization-review]` `[independent-assurance]` `[challenge-function]` `[change-control]` `[waiver]` `[exception-register]`

---

# XXIII. Highest-Value Outcome Token Set

## Outcome specification

`[target-outcome]`  
`[target-state]`  
`[present-state]`  
`[state-transition]`  
`[external-effect]`  
`[business-result]`  
`[benefit]`  
`[outcome-owner]`

## Acceptance

`[outcome-criterion]`  
`[acceptance-condition]`  
`[qualifying-event]`  
`[realization-threshold]`  
`[verification-method]`  
`[attribution-boundary]`  
`[completion-proof]`

## Constraints

`[time-constraint]`  
`[budget-constraint]`  
`[capacity-constraint]`  
`[authority-constraint]`  
`[quality-floor]`  
`[non-negotiable-condition]`  
`[guardrail]`

## Causal decomposition

`[results-chain]`  
`[theory-of-change]`  
`[causal-mechanism]`  
`[causal-dependency]`  
`[necessary-condition]`  
`[sufficient-condition]`  
`[intermediate-outcome]`

## Causal evidence

`[intervention]`  
`[counterfactual]`  
`[causal-contribution]`  
`[contribution-claim]`  
`[attribution]`  
`[confounder]`  
`[evidence-strength]`  
`[causal-uncertainty]`

## Prioritization

`[expected-outcome-contribution]`  
`[probability-of-realization]`  
`[time-to-outcome]`  
`[value-at-stake]`  
`[bottleneck-contribution]`  
`[marginal-contribution]`  
`[opportunity-cost]`  
`[dominance]`  
`[sequencing-rule]`

## Evidence and realization

`[leading-indicator]`  
`[lagging-indicator]`  
`[proxy-measure]`  
`[vanity-metric]`  
`[countermetric]`  
`[benefit-profile]`  
`[realization-plan]`  
`[benefit-owner]`  
`[benefit-leakage]`  
`[post-implementation-verification]`

## Adaptation and governance

`[evidence-triggered-reallocation]`  
`[assumption-invalidation]`  
`[intervention-replacement]`  
`[outcome-preserving-replanning]`  
`[objective-hierarchy]`  
`[decision-rights]`  
`[exception-threshold]`  
`[outcome-status]`  
`[acceptance-authority]`

---

# XXIV. Source Discipline and Provenance

This manual normalizes terminology across several mature professional traditions. It does not imply that every institution uses every term identically.

Primary source families include:

- OECD results-based management and evaluation terminology for inputs, activities, outputs, outcomes, impacts, results chains, and causal evaluation;
- HM Treasury evaluation guidance, including theory-based and counterfactual approaches;
- UK Government Project Delivery guidance for benefits, benefit ownership, benefits mapping, benefits profiles, realization planning, lifecycle review, and continuing accountability;
- programme, portfolio, and project benefits-management practice;
- formal logic for necessary and sufficient conditions;
- causal inference and evaluation for mechanisms, counterfactuals, confounding, attribution, and uncertainty;
- decision analysis and operations research for dominance, opportunity cost, marginal value, bottlenecks, sequencing, and resource allocation.

## Source Rules

1. Preserve a named institution's own definitions when operating inside its governance environment.
2. Record aliases rather than silently merging terms whose obligations differ.
3. Distinguish prospective constructs from realized evidence: target outcome versus final outcome, planned benefit versus realized benefit.
4. Do not claim attribution, compliance, verification, or realization beyond the available evidence and authority.
5. Name the source, edition, jurisdiction, and date when a token inherits a formal external definition.
6. Treat organization-specific thresholds, owners, and decision rights as missing inputs until supplied or explicitly assumed.
7. Keep inferred terms traceable to the user's language and reject near-neighbors explicitly.

---

# XXV. Discovery Rule

When the user describes a desired result without professional terminology:

```text
1. Extract the changed subject, direction, magnitude, timeframe, and beneficiary.
2. Separate artifact, activity, output, external effect, business result, and benefit.
3. Resolve present state, target outcome, target state, and state transition.
4. Infer acceptance criteria, qualifying events, thresholds, evidence, and authority.
5. Classify every limitation as a typed constraint or preference.
6. Construct the smallest defensible causal path.
7. Identify necessary, sufficient, enabling, and intermediate conditions.
8. Bound causal claims by counterfactual evidence and uncertainty.
9. Rank interventions by expected contribution and time-to-outcome.
10. Define leading, lagging, proxy, vanity, and countermetric treatment.
11. Assign outcome and benefit ownership.
12. Define adaptive triggers and outcome-preserving response.
13. Return the normalized token stack and outcome execution manifest.
```

If terminology from the domain is absent, categorize the missing language into the most exhaustive overarching taxonomy and request or construct the corresponding field guide. Do not replace missing professional vocabulary with invented high-sounding tokens.

---

# XXVI. Final Rule

A task is not outcome-based because it contains a goal, deadline, metric, or executive tone.

It is outcome-based only when:

```text
the present state is evidenced;
the target change is explicit;
the beneficiary and value are named;
the acceptance rule is binding;
the causal path is inspectable;
the constraints define the feasible set;
resources follow expected contribution;
evidence can invalidate the plan;
benefits remain owned after delivery;
and completion is proven by the authorized acceptance of realized external change.
```

The governing upgrade is:

```text
complete the work
→ produce the output
→ cause the outcome
→ realize the benefit
→ sustain the value
→ prove it under the agreed causal and acceptance boundary
```
