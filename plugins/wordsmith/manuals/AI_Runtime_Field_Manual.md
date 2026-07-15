# AI Runtime Field Manual

## Semantic Macros for Systems in Motion

### Purpose

The *AI Coding Field Manual* names high-density artifacts and system behaviors. The *AI Boundary State Field Manual* names the accepted states those artifacts must reach before responsibility transfers.

This manual fills the missing middle:

> **Runtime tokens tell an AI what must happen after execution begins and before the artifact reaches its terminal state.**

A runtime token does not primarily name a screen, document, component, or completion condition. It names an execution mechanism: how work starts, receives context, moves, waits, branches, remembers, coordinates, changes the outside world, survives failure, exposes evidence, and stops.

Examples:

- “Whenever a file changes, recompute the preview.” → `[watcher]` + `[debouncer]`
- “Process jobs in parallel without overwhelming the provider.” → `[worker-pool]` + `[concurrency-limiter]` + `[backpressure-controller]`
- “Update the database and reliably publish the event.” → `[transactional-outbox]`
- “Pause before sending money and require two independent approvals.” → `[four-eyes-control]` + `[actuation-gate]`
- “Keep making actual infrastructure match the declared configuration.” → `[reconciliation-loop]`
- “Infer the exact tokenized specification from the user’s description before Codex executes.” → `[semantic-prompt-compiler]`

These phrases are compressed execution schemas. Each invokes a known set of state transitions, timing rules, failure semantics, ownership boundaries, evidence requirements, and recovery behavior.

---

# I. Core Model

## The Complete Prompt Stack

A high-control implementation prompt has six semantic layers.

### 1. Artifact token — what exists

Examples: `[wizard]`, `[dashboard]`, `[prompt-workbench]`, `[technical-report]`

### 2. Behavior token — what capability exists inside it

Examples: `[constraint-solver]`, `[semantic-search]`, `[evaluation-harness]`, `[lineage-explorer]`

### 3. Runtime token — how work proceeds while the system is active

Examples: `[event-driven-runtime]`, `[context-assembler]`, `[orchestrator]`, `[transactional-outbox]`, `[circuit-breaker]`, `[interpretation-trace]`

### 4. Authority token — what governs interpretation and conflicts

Examples: `[contract]`, `[canonical-reference]`, `[normative-specification]`, `[single-source-of-truth]`

### 5. Boundary-state token — what must be true at completion

Examples: `[production-ready]`, `[audit-ready]`, `[manufacturing-ready]`, `[handoff-ready]`

### 6. Gate and evidence token — how execution and completion are judged

Examples: `[approval-gate]`, `[preflight-check]`, `[acceptance-manifest]`, `[prompt-provenance-manifest]`

The compact grammar is:

```text
Build [ARTIFACT] with [BEHAVIOR].

Run it as [RUNTIME TOPOLOGY].
Activate it through [TRIGGER / ADMISSION].
Assemble [CONTEXT].
Coordinate work with [ROUTING / ORCHESTRATION].
Maintain [STATE / CONSISTENCY].
Mediate [SIDE EFFECTS].
Bound it with [TIME / RESOURCE / POLICY CONTROLS].
Recover through [FAILURE SEMANTICS].
Expose [TRACE / EVIDENCE].

Treat [SOURCE] as [AUTHORITY].
Deliver [BOUNDARY STATE].
Prove completion with [EVIDENCE ARTIFACT].
```

## Runtime Layer Stack

```text
TOPOLOGY       — overall execution shape
ACTIVATION     — what starts or admits work
CONTEXT        — what the execution knows
ROUTING        — where work goes
COORDINATION   — how participants advance together
STATE          — what persists and what consistency means
TIME/RESOURCE  — deadlines, concurrency, capacity, fairness
SIDE EFFECTS   — how external action is mediated
RESILIENCE     — how failure is contained and recovered
EVIDENCE       — how execution is observed, reconstructed, and governed
```

A prompt does not need one token from every layer. Select only layers that materially alter architecture or acceptance.

---

# II. Qualification Rule

A phrase qualifies as a runtime token when it has all or most of these properties:

1. **It names an execution mechanism, not merely a static component.**
2. **It implies several coupled obligations.** `[circuit-breaker]` implies thresholds, states, probes, fallback, and telemetry—not one conditional.
3. **It materially changes behavior under timing, concurrency, failure, uncertainty, or external interaction.**
4. **It has recognizable failure modes.** Lost messages, duplicate effects, stale commands, deadlock, overload, drift, leakage, or irrecoverable partial work.
5. **Its behavior can be tested independently of the user interface.**
6. **It can be inferred from mechanics described in ordinary language.** “Keep checking actual state and repair drift” identifies a `[reconciliation-loop]` without naming it.
7. **Naming it causes an AI agent to infer missing execution work.**

## Excluded by default

These are too primitive or too vague unless they participate in a larger runtime contract:

`function`, `method`, `handler`, `helper`, `utility`, `middleware`, `backend`, `async`, `thread`, `process`, `queue`, `database`, `API call`, `robust`, `scalable`, `real-time`

Useful upgrades:

- “async” → `[work-queue]`, `[event-driven-runtime]`, or `[callback-correlator]`
- “run in parallel” → `[worker-pool]`, `[fan-out]`, and `[fan-in]`
- “don’t overload it” → `[concurrency-limiter]`, `[rate-limiter]`, or `[backpressure-controller]`
- “retry failures” → `[retry-policy]` with idempotency, budget, and terminal disposition
- “keep it in sync” → `[reconciliation-loop]`, `[offline-first-runtime]`, or `[event-sourced-state]`
- “make it safe” → `[authorization-gate]`, `[execution-sandbox]`, `[safety-interlock]`, or `[actuation-gate]`
- “real-time” → `[deadline-budget]`, `[soft-real-time-loop]`, or `[hard-real-time-loop]` with a named deadline
- “remember context” → `[session-state]`, `[durable-state]`, or `[context-assembler]`

---

# III. Runtime Checklist Strength

## Level A — Formally Defined Runtime Semantics

Examples: `[ACID-transaction]`, `[four-eyes-control]`, `[emergency-stop]`, `[hard-real-time-loop]`, `[transactional-outbox]`, `[event-sourced-state]`

These are strongest when the implementation environment or governing standard is named.

## Level B — Established Architectural Patterns

Examples: `[circuit-breaker]`, `[bulkhead]`, `[saga]`, `[reconciliation-loop]`, `[supervisor-tree]`, `[offline-first-runtime]`

These should be qualified by failure model, scale, and state authority.

## Level C — Project-Specific Runtime Roles

Examples: `[orchestrator]`, `[supervisor]`, `[gateway]`, `[arbiter]`, `[context-assembler]`, `[agent-supervisor]`

Name what the role owns, what it can command, and what happens when it fails.

---

# IV. Class I — Runtime Topologies and Execution Models

These tokens name the overall shape of execution: how work enters, advances, branches, repeats, and terminates.

---

## `[request-response-runtime]`

**Taxon:** Runtime Topology → Synchronous Exchange  
**Runtime signature:** One bounded request enters, one bounded response returns, and the caller remains coupled to completion.  
**Implicit checklist:** Request identity, input validation, deadline propagation, cancellation, bounded response, and explicit error semantics.  
**Description cues:** “Send something and wait for the answer”; “the caller needs the result immediately”; “one call in, one result out.”  
**Design levers:** Timeouts, cancellation, streaming, partial results, and error contracts.  
**Boundary:** Not `[event-driven-runtime]`; the initiating caller remains part of the active execution path.  
**Use when:** Completion belongs to the same interaction that initiated the work.

---

## `[event-driven-runtime]`

**Taxon:** Runtime Topology → Event-Reactive Execution  
**Runtime signature:** State changes or emitted facts trigger independent reactions without requiring the emitter to wait.  
**Implicit checklist:** Event identity, schema/version, subscriber isolation, delivery semantics, ordering assumptions, and replay behavior.  
**Description cues:** “Whenever X happens, do Y”; “respond to changes”; “other parts should react automatically.”  
**Design levers:** Delivery guarantees, ordering, fan-out, replay, deduplication, and subscriber failure.  
**Boundary:** Not `[request-response-runtime]`; the emitter announces a fact rather than waiting for a direct result.  
**Use when:** Producers and consumers should remain temporally or organizationally decoupled.

---

## `[stream-processing-runtime]`

**Taxon:** Runtime Topology → Continuous Dataflow  
**Runtime signature:** An unbounded sequence of records is transformed continuously as it arrives.  
**Implicit checklist:** Partitioning, ordering, windowing, watermarking, checkpointing, backpressure, and late-data handling.  
**Description cues:** “Process continuously”; “live feed”; “rolling aggregates”; “never-ending sequence of events.”  
**Design levers:** Event time, processing time, windows, state stores, replay, and throughput.  
**Boundary:** Not `[batch-runtime]`; the dataset has no natural complete boundary during normal operation.  
**Use when:** Low-latency transformation of ongoing data is the product.

---

## `[batch-runtime]`

**Taxon:** Runtime Topology → Finite Set Execution  
**Runtime signature:** A bounded collection is processed as a scheduled or explicitly launched unit of work.  
**Implicit checklist:** Input snapshot, manifest, chunking, partial-failure policy, restartability, and output reconciliation.  
**Description cues:** “Process everything overnight”; “run this over the folder”; “generate all outputs at once.”  
**Design levers:** Batch size, parallelism, checkpoints, reruns, and deterministic output.  
**Boundary:** Not `[stream-processing-runtime]`; the run has a defined beginning, input set, and completion condition.  
**Use when:** Throughput, repeatability, and finite-run accounting dominate latency.

---

## `[pipeline-runtime]`

**Taxon:** Runtime Topology → Ordered Stage Flow  
**Runtime signature:** Work passes through a fixed or mostly fixed sequence of transformations.  
**Implicit checklist:** Stage contracts, intermediate representations, stage isolation, failure propagation, resumability, and lineage.  
**Description cues:** “First do this, then that, then pass it to the next step”; “multi-stage processing chain.”  
**Design levers:** Stage boundaries, intermediate persistence, retries, parallel stages, and validation.  
**Boundary:** Not `[workflow-runtime]`; pipelines emphasize transformation stages rather than long-lived business state and human handoffs.  
**Use when:** Outputs of one processing stage become inputs to the next.

---

## `[DAG-runtime]`

**Taxon:** Runtime Topology → Dependency-Directed Execution  
**Runtime signature:** Tasks run according to an acyclic dependency graph, allowing branches and parallel work.  
**Implicit checklist:** Dependency graph, topological scheduling, cacheability, fan-out/fan-in, failure domains, and resumable nodes.  
**Description cues:** “These can run in parallel after the first step”; “only run a task when its prerequisites finish.”  
**Design levers:** Node granularity, dependency inference, caching, retries, and critical path.  
**Boundary:** Not `[pipeline-runtime]`; execution is a graph rather than one principal sequence.  
**Use when:** Work has explicit dependencies and exploitable parallelism.

---

## `[state-machine-runtime]`

**Taxon:** Runtime Topology → Explicit State Transition Execution  
**Runtime signature:** The system advances through named states using guarded, inspectable transitions.  
**Implicit checklist:** State inventory, transition table, guards, entry/exit actions, illegal-transition handling, and terminal states.  
**Description cues:** “It can only move from draft to review to approved”; “different behavior depending on current status.”  
**Design levers:** Hierarchical states, persistence, timers, retries, and compensating transitions.  
**Boundary:** Not `[rules-engine]`; state history and legal transitions are the organizing structure.  
**Use when:** Lifecycle correctness depends on knowing exactly what state the subject occupies.

---

## `[actor-runtime]`

**Taxon:** Runtime Topology → Isolated Stateful Actors  
**Runtime signature:** Independent actors own state and communicate through messages rather than shared mutation.  
**Implicit checklist:** Actor identity, mailbox, supervision, message ordering, location transparency, and restart semantics.  
**Description cues:** “Each entity handles its own messages”; “isolated workers with private state”; “no shared writable state.”  
**Design levers:** Mailbox policy, actor placement, persistence, supervision, and passivation.  
**Boundary:** Not `[worker-pool]`; actors have identity and owned state, not merely interchangeable execution capacity.  
**Use when:** Many concurrent stateful entities must operate independently.

---

## `[supervisor-tree]`

**Taxon:** Runtime Topology → Hierarchical Failure Supervision  
**Runtime signature:** Parent processes start, observe, restart, stop, or escalate failures from child processes.  
**Implicit checklist:** Ownership tree, restart strategy, escalation, restart intensity, child lifecycle, and shutdown order.  
**Description cues:** “A manager watches the workers and restarts them”; “failures should be contained by branch.”  
**Design levers:** One-for-one vs one-for-all restart, escalation, backoff, and state restoration.  
**Boundary:** Not `[orchestrator]`; supervision governs process health rather than domain-step sequencing.  
**Use when:** Long-running components need explicit ownership and restart policy.

---

## `[reactive-control-loop]`

**Taxon:** Runtime Topology → Observe-Decide-Act Cycle  
**Runtime signature:** The runtime repeatedly samples current conditions, computes a response, acts, and observes the result.  
**Implicit checklist:** Sampling cadence, state estimate, decision rule, actuation, feedback, stability, and stop conditions.  
**Description cues:** “Keep checking and adjusting”; “maintain a target”; “observe the result and correct course.”  
**Design levers:** Loop frequency, gain, hysteresis, damping, convergence, and degraded mode.  
**Boundary:** Not `[runtime-scheduler]`; repetition exists to close feedback, not merely to run periodically.  
**Use when:** Behavior must continuously adapt to measured state.

---

## `[offline-first-runtime]`

**Taxon:** Runtime Topology → Disconnected-Capable Execution  
**Runtime signature:** Local operation remains functional without connectivity and later reconciles with shared state.  
**Implicit checklist:** Local authority, operation log, sync protocol, conflict policy, tombstones, retry, and visible sync state.  
**Description cues:** “Must work without internet”; “sync later”; “field use with intermittent connection.”  
**Design levers:** Conflict resolution, local storage, sync cadence, identity, and partial replication.  
**Boundary:** Not `[cache]`; offline state is writable and authoritative for a period, not merely a disposable copy.  
**Use when:** Disconnection is a normal operating condition rather than an exceptional outage.

---

# V. Class II — Activation, Admission, and Intake

These tokens define what starts execution and what must be true before work is admitted.

---

## `[entrypoint]`

**Taxon:** Activation → Named Runtime Boundary  
**Runtime signature:** A documented boundary receives control and establishes the initial execution contract.  
**Implicit checklist:** Accepted inputs, caller identity, validation, context creation, error surface, and ownership.  
**Description cues:** “Where execution starts”; “the command/API/function everything enters through.”  
**Design levers:** Interface shape, versioning, authentication, and synchronous vs asynchronous handoff.  
**Boundary:** Not a random exported function; an entrypoint owns admission into a runtime.  
**Use when:** Callers need one stable, governed way to initiate work.

---

## `[event-trigger]`

**Taxon:** Activation → Fact-Driven Start  
**Runtime signature:** A named event causes a new execution instance or transition.  
**Implicit checklist:** Event schema, filter, deduplication, delivery semantics, correlation, and replay policy.  
**Description cues:** “When a file appears”; “when payment succeeds”; “after the sensor crosses a threshold.”  
**Design levers:** Trigger filtering, edge vs level triggering, replay, and idempotency.  
**Boundary:** Not `[runtime-scheduler]`; activation depends on a condition or fact, not the clock alone.  
**Use when:** External state change should initiate work.

---

## `[runtime-scheduler]`

**Taxon:** Activation → Time-Directed Start  
**Runtime signature:** The runtime launches work according to dates, intervals, deadlines, or calendars.  
**Implicit checklist:** Time zone, recurrence, missed-run policy, overlap policy, clock drift, and ownership.  
**Description cues:** “Every night”; “at 9 AM”; “run after 30 minutes”; “calendar-driven.”  
**Design levers:** Cron semantics, jitter, catch-up, exclusivity, and daylight-saving behavior.  
**Boundary:** Not `[priority-scheduler]`; this token decides when work starts, not which waiting work runs first.  
**Use when:** Time itself is the initiating condition.

---

## `[poller]`

**Taxon:** Activation → Repeated State Inspection  
**Runtime signature:** The runtime periodically asks an external source whether relevant work or change exists.  
**Implicit checklist:** Poll interval, cursor, rate limits, duplicate detection, empty response, backoff, and checkpoint.  
**Description cues:** “Check every few minutes”; “the service cannot push events”; “look for new records.”  
**Design levers:** Adaptive cadence, pagination, cursors, long polling, and error backoff.  
**Boundary:** Not `[watcher]`; a poller actively queries rather than receiving native change notifications.  
**Use when:** No reliable push or event interface exists.

---

## `[watcher]`

**Taxon:** Activation → Change Observation  
**Runtime signature:** The runtime subscribes to changes in a resource and reacts when they occur.  
**Implicit checklist:** Watch scope, event coalescing, missed-event recovery, rename/delete semantics, and restart cursor.  
**Description cues:** “Watch this directory”; “react to config changes”; “listen for resource updates.”  
**Design levers:** Debounce, recursive scope, overflow recovery, and reconciliation.  
**Boundary:** Not `[poller]`; change notifications are the primary signal.  
**Use when:** The platform exposes a native change stream.

---

## `[webhook-ingress]`

**Taxon:** Activation → External Callback Admission  
**Runtime signature:** An HTTP callback is authenticated, validated, acknowledged, deduplicated, and converted into internal work.  
**Implicit checklist:** Signature verification, replay protection, schema validation, fast acknowledgement, idempotency, and dead-letter handling.  
**Description cues:** “The provider calls us”; “receive Stripe/GitHub callbacks”; “external POST starts work.”  
**Design levers:** Acknowledgement timing, retry semantics, secret rotation, and payload storage.  
**Boundary:** Not a bare endpoint; webhook ingress includes hostile-input and duplicate-delivery handling.  
**Use when:** A third party pushes events into the system.

---

## `[command-ingress]`

**Taxon:** Activation → Intent Admission  
**Runtime signature:** An explicit request to change state is validated and admitted as a command.  
**Implicit checklist:** Actor authority, command schema, preconditions, idempotency, correlation, and rejection reasons.  
**Description cues:** “Tell the system to do X”; “submit an operation”; “request a state change.”  
**Design levers:** Command naming, validation, queueing, authorization, and optimistic concurrency.  
**Boundary:** Not `[event-trigger]`; commands express requested action, while events express facts that occurred.  
**Use when:** The initiator expects the system to attempt a specific change.

---

## `[admission-controller]`

**Taxon:** Activation → Work Eligibility Gate  
**Runtime signature:** A policy decision accepts, rejects, delays, or modifies work before execution consumes resources or creates effects.  
**Implicit checklist:** Eligibility rules, quotas, required context, conflict checks, decision evidence, and rejection path.  
**Description cues:** “Don’t start unless…”; “reject jobs that exceed…”; “only admit safe or valid requests.”  
**Design levers:** Policy order, fail-open/closed behavior, queueing, exceptions, and human override.  
**Boundary:** Not `[input-validator]`; admission considers runtime capacity, policy, and system state as well as shape.  
**Use when:** Accepting work itself has operational or safety consequences.

---

## `[preflight-check]`

**Taxon:** Activation → Immediate Execution Readiness Test  
**Runtime signature:** A bounded set of checks verifies that dependencies, permissions, resources, and invariants are ready before work begins.  
**Implicit checklist:** Dependency availability, credentials, configuration, capacity, version compatibility, and safety conditions.  
**Description cues:** “Check everything needed before starting”; “fail before doing half the job.”  
**Design levers:** Check scope, timeout, remediation hints, and hard vs soft failures.  
**Boundary:** Not `[readiness-review]`; preflight is an execution-time gate, not a project-level assessment.  
**Use when:** Early rejection is cheaper and safer than mid-run failure.

---
# VI. Class III — Context, Configuration, and Dependency Resolution

These tokens determine what the runtime knows, which configuration applies, and which capabilities are available for a specific execution.

---

## `[context-assembler]`

**Taxon:** Runtime Context → Execution-Specific Information Package  
**Runtime signature:** The runtime gathers only the facts, references, identity, history, and constraints needed for the current execution.  
**Implicit checklist:** Source priority, scope, freshness, provenance, size budget, missing-context policy, and redaction.  
**Description cues:** “Collect everything relevant before acting”; “build the package the next step needs.”  
**Design levers:** Retrieval depth, recency, token/size budget, ordering, and provenance.  
**Boundary:** Not `[data-loader]`; context is selected for a decision or execution, not merely fetched.  
**Use when:** Downstream behavior depends on assembling distributed situational information.

---

## `[configuration-resolver]`

**Taxon:** Runtime Context → Effective Configuration Computation  
**Runtime signature:** Layered defaults, environment values, tenant settings, flags, and overrides resolve into one explicit effective configuration.  
**Implicit checklist:** Precedence, validation, immutable snapshot, unknown-key handling, provenance, and secret separation.  
**Description cues:** “Figure out which settings apply here”; “defaults plus environment plus user overrides.”  
**Design levers:** Override order, schema, hot reload, drift detection, and explanation.  
**Boundary:** Not a config file; the resolver defines how competing configuration sources become one runtime truth.  
**Use when:** Configuration exists at multiple scopes.

---

## `[environment-overlay]`

**Taxon:** Runtime Context → Environment-Specific Delta  
**Runtime signature:** A bounded environment layer modifies a common baseline without duplicating the entire configuration.  
**Implicit checklist:** Base inheritance, allowed overrides, secret references, diff visibility, and drift prevention.  
**Description cues:** “Same system, different dev/staging/prod values”; “apply only the environment differences.”  
**Design levers:** Overlay granularity, merge semantics, validation, and promotion.  
**Boundary:** Not `[configuration-resolver]`; an overlay is one input layer, while the resolver computes final state.  
**Use when:** Environments must differ without becoming separate snowflakes.

---

## `[secret-broker]`

**Taxon:** Runtime Context → Controlled Credential Supply  
**Runtime signature:** Secrets are fetched or minted just in time, scoped to the operation, withheld from ordinary logs, and rotated independently.  
**Implicit checklist:** Identity verification, least privilege, short lifetime, redaction, rotation, failure handling, and audit.  
**Description cues:** “Give the job credentials without hard-coding them”; “temporary access token.”  
**Design levers:** Lease duration, caching, renewal, revocation, and provider fallback.  
**Boundary:** Not `[configuration-resolver]`; secrets require stronger custody and lifecycle controls than ordinary settings.  
**Use when:** Runtime access depends on sensitive credentials.

---

## `[dependency-resolver]`

**Taxon:** Runtime Context → Compatible Capability Selection  
**Runtime signature:** The runtime identifies and supplies concrete implementations satisfying declared dependencies.  
**Implicit checklist:** Interface contract, version compatibility, lifecycle, optional-dependency policy, and failure diagnostics.  
**Description cues:** “Wire the right implementation in”; “choose the available provider”; “resolve plugins.”  
**Design levers:** Static vs dynamic binding, version ranges, scope, and fallback.  
**Boundary:** Not a package installer; runtime dependency resolution selects usable capabilities for this execution.  
**Use when:** Components depend on interfaces rather than fixed implementations.

---

## `[capability-discovery]`

**Taxon:** Runtime Context → Available Action Inventory  
**Runtime signature:** The runtime discovers which services, tools, devices, plugins, or permissions are currently available.  
**Implicit checklist:** Registry, health, version, permissions, locality, capability metadata, and stale-entry handling.  
**Description cues:** “Find what tools exist”; “discover devices/services at runtime”; “use whatever provider is available.”  
**Design levers:** Discovery source, cache TTL, health integration, and selection criteria.  
**Boundary:** Not `[service-discovery]` alone; capability discovery includes what an endpoint can do, not only where it is.  
**Use when:** Runtime options vary by environment or installation.

---

## `[tenant-context]`

**Taxon:** Runtime Context → Tenant Isolation Scope  
**Runtime signature:** Identity, configuration, data access, quotas, and audit attribution are bound to one tenant for the execution.  
**Implicit checklist:** Tenant resolution, isolation, cross-tenant denial, scoped caches, quotas, and logging attribution.  
**Description cues:** “Same system for many customers”; “everything must stay inside the current account.”  
**Design levers:** Resolution source, impersonation, shared resources, and tenant migrations.  
**Boundary:** Not `[session-context]`; tenant scope governs organizational isolation, not merely one user interaction.  
**Use when:** Accidental cross-tenant context leakage is a primary defect.

---

## `[session-hydrator]`

**Taxon:** Runtime Context → Interaction State Restoration  
**Runtime signature:** A returning interaction restores identity, preferences, progress, and bounded history into active runtime state.  
**Implicit checklist:** Session identity, expiry, schema migration, partial restoration, invalidation, and fixation protection.  
**Description cues:** “Continue where the user left off”; “restore the current conversation or workflow state.”  
**Design levers:** Storage, TTL, migration, device sharing, and anonymous-to-authenticated merge.  
**Boundary:** Not `[durable-state]`; session state is scoped to an interaction and has explicit expiry semantics.  
**Use when:** Continuity across requests matters.

---

## `[context-firewall]`

**Taxon:** Runtime Context → Information Boundary Enforcement  
**Runtime signature:** The runtime prevents disallowed, irrelevant, stale, or cross-scope information from entering an execution context.  
**Implicit checklist:** Allowlist/denylist, provenance, tenant boundary, sensitivity, freshness, injection resistance, and audit.  
**Description cues:** “Only use these documents”; “don’t let one customer’s data leak”; “keep untrusted text separate.”  
**Design levers:** Policy granularity, taint labels, redaction, and override authority.  
**Boundary:** Not `[output-filter]`; this token controls what the system may know before acting.  
**Use when:** Context itself can create security, privacy, or semantic contamination.

---

# VII. Class IV — Routing, Dispatch, and Distribution

These tokens decide where work goes, how it is divided, and how results rejoin.

---

## `[runtime-router]`

**Taxon:** Routing → Destination Selection  
**Runtime signature:** A request, event, or work item is mapped to one destination according to explicit routing keys and fallback rules.  
**Implicit checklist:** Routing key, route table, default route, versioning, unavailable-destination policy, and trace.  
**Description cues:** “Send this kind of thing to the right handler”; “different destinations by type.”  
**Design levers:** Static vs dynamic routes, affinity, failover, and route explanation.  
**Boundary:** Not `[dispatcher]`; a router selects destination, while a dispatcher performs delivery or invocation.  
**Use when:** Work types have distinct execution paths.

---

## `[content-based-router]`

**Taxon:** Routing → Payload-Derived Destination  
**Runtime signature:** Routing is selected from the semantic or structural content of the work item rather than a fixed address alone.  
**Implicit checklist:** Classification fields, rule order, ambiguity, schema evolution, fallback, and audit.  
**Description cues:** “Inspect the contents and send it to the right workflow”; “route invoices differently from contracts.”  
**Design levers:** Rules vs model classification, confidence, and multi-route behavior.  
**Boundary:** Not `[policy-router]`; content determines destination, not primarily actor permissions or governance policy.  
**Use when:** The work item’s meaning determines the next system.

---

## `[policy-router]`

**Taxon:** Routing → Governed Destination Selection  
**Runtime signature:** Policy, risk, jurisdiction, cost, entitlement, or approval state determines which execution path is permitted.  
**Implicit checklist:** Policy source, priority, explainability, fail-closed behavior, exceptions, and evidence.  
**Description cues:** “EU data must stay in-region”; “high-risk cases go to human review”; “premium users use model X.”  
**Design levers:** Policy hierarchy, geography, cost, risk, and override.  
**Boundary:** Not `[content-based-router]`; policy can route identical content differently for different contexts.  
**Use when:** Destination choice is a governance decision.

---

## `[dispatcher]`

**Taxon:** Routing → Work Delivery  
**Runtime signature:** The runtime accepts routed work and invokes, enqueues, or transmits it to the selected executor.  
**Implicit checklist:** Delivery acknowledgement, correlation, backpressure, retry, executor health, and failure reporting.  
**Description cues:** “Hand the job to a worker”; “invoke the chosen handler”; “send it onward.”  
**Design levers:** Synchronous vs asynchronous delivery, batching, retries, and local vs remote execution.  
**Boundary:** Not `[runtime-router]`; dispatch executes a routing decision.  
**Use when:** Selection and reliable delivery should be separate responsibilities.

---

## `[event-bus]`

**Taxon:** Distribution → Publish/Subscribe Backbone  
**Runtime signature:** Publishers emit events to named channels and multiple subscribers consume them independently.  
**Implicit checklist:** Topic ownership, schema registry, delivery semantics, retention, subscriber isolation, and replay.  
**Description cues:** “Broadcast this to anything interested”; “multiple systems react to the same event.”  
**Design levers:** Topics, partitions, retention, replay, and consumer groups.  
**Boundary:** Not `[command-bus]`; events announce facts and can have zero or many consumers.  
**Use when:** Many independent reactions must remain decoupled.

---

## `[command-bus]`

**Taxon:** Distribution → Command Delivery Backbone  
**Runtime signature:** Commands are delivered to the one logical handler responsible for attempting the requested action.  
**Implicit checklist:** Command identity, single-handler rule, authorization, idempotency, and result/error contract.  
**Description cues:** “Send each requested action to its owner”; “one handler per command type.”  
**Design levers:** Synchronous/asynchronous handling, retries, command result, and versioning.  
**Boundary:** Not `[event-bus]`; commands carry intent and normally have one responsible handler.  
**Use when:** Explicit actions need uniform middleware and delivery semantics.

---

## `[message-broker]`

**Taxon:** Distribution → Durable Message Intermediary  
**Runtime signature:** A broker buffers, routes, persists, and acknowledges messages between producers and consumers.  
**Implicit checklist:** Queue/topic topology, acknowledgement, retention, dead-lettering, ordering, capacity, and security.  
**Description cues:** “Put work in the middle so producers and workers need not be online together.”  
**Design levers:** Delivery guarantee, persistence, partitions, consumer groups, and flow control.  
**Boundary:** Not `[event-bus]` as a semantic pattern; a broker is the runtime intermediary that can implement buses and queues.  
**Use when:** Temporal decoupling and durable delivery matter.

---

## `[work-queue]`

**Taxon:** Distribution → Pending Work Buffer  
**Runtime signature:** Discrete jobs wait until an eligible worker claims and completes them.  
**Implicit checklist:** Job identity, visibility timeout, acknowledgement, retry count, poison handling, priority, and lease.  
**Description cues:** “Workers pull jobs when free”; “buffer tasks until capacity exists.”  
**Design levers:** Push vs pull, fairness, leases, priorities, and retries.  
**Boundary:** Not `[event-bus]`; queued work normally expects one successful consumer.  
**Use when:** Producers can outpace executors or work must survive process restarts.

---

## `[priority-queue]`

**Taxon:** Distribution → Urgency-Ordered Work Buffer  
**Runtime signature:** Pending work is ordered by explicit priority while preserving starvation controls and capacity policy.  
**Implicit checklist:** Priority scale, tie-breaking, aging, quotas, preemption policy, and audit.  
**Description cues:** “Urgent jobs first”; “customer incidents ahead of reports”; “different service classes.”  
**Design levers:** Aging, weighted fairness, reserved capacity, and escalation.  
**Boundary:** Not a sorted list; priority affects runtime scheduling and starvation risk.  
**Use when:** Not all waiting work has equal urgency.

---

## `[fan-out]`

**Taxon:** Distribution → Parallel Replication  
**Runtime signature:** One input is duplicated or partitioned into multiple independent downstream executions.  
**Implicit checklist:** Branch inventory, correlation, isolation, branch-specific retries, and completion accounting.  
**Description cues:** “Send this to several processors”; “run all analyses in parallel”; “notify every subscriber.”  
**Design levers:** Broadcast vs partition, branch limits, partial failure, and result collection.  
**Boundary:** Not `[load-balancer]`; fan-out intentionally creates multiple executions rather than choosing one.  
**Use when:** One fact or task must drive multiple independent outcomes.

---

## `[fan-in]`

**Taxon:** Distribution → Multi-Result Convergence  
**Runtime signature:** Results from parallel branches are correlated, awaited according to policy, and merged into one continuation.  
**Implicit checklist:** Correlation key, expected branches, timeout, quorum, merge rule, and partial-result policy.  
**Description cues:** “Wait for all of them and combine”; “continue after any three respond”; “merge parallel outputs.”  
**Design levers:** All/any/quorum semantics, ordering, deduplication, and timeout.  
**Boundary:** Not an `[aggregator]` artifact; fan-in is the runtime convergence mechanism.  
**Use when:** Downstream work needs a combined state after parallel execution.

---

## `[load-balancer]`

**Taxon:** Distribution → Capacity-Aware Instance Selection  
**Runtime signature:** Equivalent service instances receive work according to health, capacity, locality, and affinity rules.  
**Implicit checklist:** Health checks, algorithm, connection draining, stickiness, failure retry, and observability.  
**Description cues:** “Spread requests across servers”; “send work to a healthy replica.”  
**Design levers:** Round-robin, least-connections, weighted routing, locality, and session affinity.  
**Boundary:** Not `[runtime-router]`; instances are functionally equivalent destinations.  
**Use when:** One logical service has multiple interchangeable runtime instances.

---

# VIII. Class V — Orchestration, Coordination, and Human Handoffs

These tokens coordinate multi-step work, distributed participants, and decisions that cannot be reduced to one function call.

---

## `[orchestrator]`

**Taxon:** Coordination → Central Execution Director  
**Runtime signature:** A central controller decides which step runs next, passes state, handles branches, and records progress.  
**Implicit checklist:** Plan/state, step contracts, retries, cancellation, compensation, visibility, and terminal outcomes.  
**Description cues:** “One thing coordinates the whole process”; “manage several services as one operation.”  
**Design levers:** Central authority, persistence, parallelism, human steps, and recovery.  
**Boundary:** Not `[event-choreography]`; the sequence is explicitly directed from one control point.  
**Use when:** Global progress and deterministic coordination matter.

---

## `[event-choreography]`

**Taxon:** Coordination → Decentralized Reaction Chain  
**Runtime signature:** Participants advance a process by reacting to events without one component owning the entire sequence.  
**Implicit checklist:** Event contracts, ownership boundaries, loop prevention, observability, eventual completion, and compensation.  
**Description cues:** “Each service reacts and emits the next fact”; “no central workflow controller.”  
**Design levers:** Event naming, ownership, convergence, and failure visibility.  
**Boundary:** Not `[orchestrator]`; control is distributed among participants.  
**Use when:** Bounded autonomy and loose coupling matter more than centralized visibility.

---

## `[workflow-runtime]`

**Taxon:** Coordination → Durable Process Instance  
**Runtime signature:** A long-lived process persists state across steps, waits, timers, retries, human decisions, and restarts.  
**Implicit checklist:** Process identity, durable state, timers, signals, versioning, retries, human tasks, and history.  
**Description cues:** “The process can take days”; “pause for approval and resume”; “survive deployments.”  
**Design levers:** Workflow versioning, timers, compensation, child workflows, and visibility.  
**Boundary:** Not `[pipeline-runtime]`; workflow state can wait on people or external conditions for long periods.  
**Use when:** Business or operational processes outlive one request.

---

## `[saga]`

**Taxon:** Coordination → Distributed Transaction with Compensation  
**Runtime signature:** A multi-system operation commits local steps and uses compensating actions when later steps fail.  
**Implicit checklist:** Step order, local commit, compensations, idempotency, irreversible-step policy, and recovery ownership.  
**Description cues:** “Several services must change, but there is no global transaction”; “undo prior steps on failure.”  
**Design levers:** Orchestrated vs choreographed saga, compensation order, and retries.  
**Boundary:** Not `[ACID-transaction]`; consistency is achieved through coordinated local actions, not one atomic commit.  
**Use when:** Distributed side effects must reach a coherent outcome.

---

## `[process-manager]`

**Taxon:** Coordination → Correlated Multi-Event Coordinator  
**Runtime signature:** A stateful coordinator listens for related events and issues commands until one domain process completes.  
**Implicit checklist:** Correlation, state, expected events, timeout, commands, duplicate handling, and terminal state.  
**Description cues:** “Track this order across several messages”; “remember what has happened and decide the next command.”  
**Design levers:** Correlation keys, persistence, timeout, retries, and compensation.  
**Boundary:** Not a generic `[orchestrator]`; a process manager coordinates one domain lifecycle.  
**Use when:** A process emerges from multiple asynchronous events.

---

## `[supervisor]`

**Taxon:** Coordination → Runtime Ownership and Recovery  
**Runtime signature:** A supervising component owns child lifecycles, detects failure, restarts or replaces them, and escalates when policy is exceeded.  
**Implicit checklist:** Child inventory, health, restart policy, escalation, shutdown, and state restoration.  
**Description cues:** “Watch these workers”; “restart failed components”; “one manager owns their lifecycle.”  
**Design levers:** Restart limits, backoff, replacement, and escalation.  
**Boundary:** Not `[workflow-runtime]`; supervision maintains executing components rather than domain progress.  
**Use when:** Long-running workers, agents, device processes, or services need explicit ownership.

---

## `[resource-arbiter]`

**Taxon:** Coordination → Contested Resource Decision  
**Runtime signature:** Competing requests are granted, queued, preempted, or rejected according to explicit policy.  
**Implicit checklist:** Resource model, request priority, fairness, preemption, lease, deadlock avoidance, and audit.  
**Description cues:** “Several things want the same device, GPU, or operator”; “decide who gets access.”  
**Design levers:** Fairness, reservations, quotas, preemption, and priority inversion.  
**Boundary:** Not `[lock]`; an arbiter applies policy across competing claimants.  
**Use when:** Allocation is a decision, not merely mutual exclusion.

---

## `[command-arbiter]`

**Taxon:** Coordination → Conflicting Instruction Resolution  
**Runtime signature:** Commands from multiple sources are ranked, merged, rejected, or overridden before affecting a shared target.  
**Implicit checklist:** Authority hierarchy, freshness, conflict rule, safety precedence, acknowledgement, and trace.  
**Description cues:** “Manual control overrides automation”; “several controllers can issue commands.”  
**Design levers:** Priority, veto, blending, stale-command expiry, and emergency authority.  
**Boundary:** Not `[resource-arbiter]`; the contested object is control authority rather than capacity.  
**Use when:** Several actors can issue instructions to one shared target.

---

## `[approval-gate]`

**Taxon:** Human Coordination → Required Decision Point  
**Runtime signature:** Execution pauses until an authorized person approves, rejects, edits, or escalates the pending action with sufficient context.  
**Implicit checklist:** Reviewer identity, decision packet, timeout, delegation, edit path, audit, and fallback.  
**Description cues:** “Ask before sending, deleting, or spending”; “a person must sign off.”  
**Design levers:** Risk threshold, quorum, SLA, delegation, and override.  
**Boundary:** Not a confirmation dialog; an approval gate carries authority, evidence, and accountable disposition.  
**Use when:** Automation must not cross a consequential boundary alone.

---

## `[exception-queue]`

**Taxon:** Human Coordination → Nonstandard Case Worklist  
**Runtime signature:** Cases the normal runtime cannot safely or confidently resolve are preserved with context for human handling.  
**Implicit checklist:** Exception reason, evidence, priority, ownership, resolution actions, reinsertion, and audit.  
**Description cues:** “Send uncertain cases to review”; “don’t fail or guess—queue them for a person.”  
**Design levers:** Triage, SLA, batching, resolution taxonomy, and feedback loop.  
**Boundary:** Not `[dead-letter-queue]`; exceptions are expected to receive semantic human judgment.  
**Use when:** Bounded automation needs an accountable escape hatch.

---

## `[escalation-path]`

**Taxon:** Human Coordination → Authority and Urgency Transfer  
**Runtime signature:** Unresolved, overdue, high-risk, or out-of-policy work moves to a higher authority with preserved context.  
**Implicit checklist:** Trigger, recipient chain, context package, acknowledgement, timing, stop conditions, and audit.  
**Description cues:** “If no response, escalate”; “high severity goes to the senior operator.”  
**Design levers:** Time thresholds, severity, paging, and fallback contacts.  
**Boundary:** Not `[fan-out]`; escalation changes authority and urgency rather than merely notifying more recipients.  
**Use when:** Inaction or unresolved exceptions become progressively more consequential.

---

## `[operator-override]`

**Taxon:** Human Coordination → Controlled Runtime Intervention  
**Runtime signature:** An authorized operator can replace, pause, resume, or cancel automated behavior without corrupting state.  
**Implicit checklist:** Authority, scope, reason, preview, state reconciliation, audit, and return-to-auto procedure.  
**Description cues:** “Let a person take control”; “manually correct the automation”; “pause and resume safely.”  
**Design levers:** Override scope, expiry, conflict handling, rollback, and dual control.  
**Boundary:** Not `[break-glass]`; routine override is expected operating capability, not emergency privilege expansion.  
**Use when:** Automation must remain governable during abnormal or ambiguous conditions.

---
# IX. Class VI — State, Memory, Transactions, and Consistency

These tokens specify what the runtime remembers and what consistency guarantees survive concurrency, failure, and restart.

---

## `[ephemeral-state]`

**Taxon:** Runtime State → Process-Lifetime Memory  
**Runtime signature:** State exists only for the active execution and is intentionally discarded on completion or restart.  
**Implicit checklist:** Ownership, lifetime, initialization, cleanup, no recovery assumption, and memory bounds.  
**Description cues:** “Temporary working state”; “only needed during this run”; “safe to lose on restart.”  
**Design levers:** Scope, cleanup, serialization avoidance, and resource bounds.  
**Boundary:** Not `[session-state]`; ephemeral state need not survive separate requests.  
**Use when:** Persistence would add cost without semantic value.

---

## `[session-state]`

**Taxon:** Runtime State → Interaction-Lifetime Memory  
**Runtime signature:** State persists across related interactions for one user, device, conversation, or workflow session.  
**Implicit checklist:** Session identity, expiry, concurrency, migration, invalidation, and privacy.  
**Description cues:** “Remember progress while they continue”; “keep conversation state”; “return to the same flow.”  
**Design levers:** TTL, storage, device binding, merge, and invalidation.  
**Boundary:** Not `[durable-state]`; session state has bounded interaction scope and expiry.  
**Use when:** Continuity matters but permanent record does not.

---

## `[durable-state]`

**Taxon:** Runtime State → Restart-Surviving Record  
**Runtime signature:** State is committed to storage with defined durability and recovery guarantees.  
**Implicit checklist:** Commit semantics, schema, recovery, backup, concurrency, migration, and retention.  
**Description cues:** “Must survive crashes”; “resume after restart”; “cannot lose completed progress.”  
**Design levers:** Storage engine, replication, transactions, migration, and retention.  
**Boundary:** Not a cache; durable state is authoritative.  
**Use when:** Loss would violate the domain contract.

---

## `[event-sourced-state]`

**Taxon:** Runtime State → State Derived from Immutable Events  
**Runtime signature:** Current state is reconstructed from an append-only sequence of domain events.  
**Implicit checklist:** Event schema, ordering, aggregate boundary, replay, snapshots, versioning, and correction policy.  
**Description cues:** “Keep every change and rebuild state”; “history is the source of truth.”  
**Design levers:** Snapshot cadence, event evolution, projections, and retroactive correction.  
**Boundary:** Not `[audit-journal]`; events are authoritative inputs to state, not merely a record of actions.  
**Use when:** History, temporal queries, or alternate projections are first-class requirements.

---

## `[append-only-log]`

**Taxon:** Runtime State → Ordered Immutable Record  
**Runtime signature:** Records are appended in order and never silently edited in place.  
**Implicit checklist:** Ordering, identity, retention, compaction, integrity, consumer offsets, and replay.  
**Description cues:** “Never overwrite, only append”; “keep an ordered source stream.”  
**Design levers:** Partitioning, retention, compaction, and integrity checks.  
**Boundary:** Not `[event-sourced-state]`; a log is storage semantics and need not define domain state.  
**Use when:** Replay, auditability, or sequential consumption matters.

---

## `[snapshot]`

**Taxon:** Runtime State → Point-in-Time Materialization  
**Runtime signature:** A complete state image is captured at a known version so restoration or comparison need not replay all prior changes.  
**Implicit checklist:** Version, consistency point, provenance, storage, validation, retention, and restore test.  
**Description cues:** “Save the whole current state”; “restore from a known point”; “avoid replaying everything.”  
**Design levers:** Frequency, atomicity, compression, and compatibility.  
**Boundary:** Not `[checkpoint]`; snapshots emphasize captured state, while checkpoints also encode resumable execution position.  
**Use when:** Recovery, cloning, testing, or accelerated replay matters.

---

## `[checkpoint]`

**Taxon:** Runtime State → Resumable Execution Position  
**Runtime signature:** The runtime records enough state and progress to continue without repeating all prior work.  
**Implicit checklist:** Position, state, atomicity, compatibility, cadence, restart procedure, and invalidation.  
**Description cues:** “Resume where it stopped”; “save progress every N items”; “restart long jobs safely.”  
**Design levers:** Checkpoint granularity, overhead, exactly-once implications, and schema changes.  
**Boundary:** Not `[snapshot]`; a checkpoint is tied to execution progress.  
**Use when:** Long-running, streaming, or failure-prone work must resume.

---

## `[materialized-view]`

**Taxon:** Runtime State → Precomputed Read Projection  
**Runtime signature:** A query-oriented representation is maintained from authoritative changes for fast or specialized reads.  
**Implicit checklist:** Source linkage, update method, lag, rebuild, consistency, schema, and invalidation.  
**Description cues:** “Keep a precomputed view for fast reads”; “derive a query table from events.”  
**Design levers:** Synchronous vs asynchronous updates, freshness, rebuild, and indexing.  
**Boundary:** Not `[cache]`; a materialized view has an explicit derivation and rebuild contract.  
**Use when:** Read shape differs materially from write shape.

---

## `[cache]`

**Taxon:** Runtime State → Disposable Performance Copy  
**Runtime signature:** A non-authoritative copy reduces latency or load and can be invalidated or rebuilt.  
**Implicit checklist:** Key, TTL, invalidation, stampede control, size, consistency, and fallback.  
**Description cues:** “Avoid recomputing or fetching every time”; “temporary fast copy.”  
**Design levers:** Read-through, write-through, eviction, prewarming, and stale-while-revalidate.  
**Boundary:** Not `[durable-state]`; correctness cannot depend on the cache being present.  
**Use when:** Repeated access is expensive and bounded staleness is acceptable.

---

## `[ACID-transaction]`

**Taxon:** Consistency → Atomic Durable State Change  
**Runtime signature:** A group of state changes commits as one isolated unit or has no visible effect.  
**Implicit checklist:** Transaction boundary, isolation level, constraints, rollback, timeout, and deadlock handling.  
**Description cues:** “All changes succeed together or none do”; “no partial update.”  
**Design levers:** Isolation, lock scope, retries, and distributed limits.  
**Boundary:** Not `[saga]`; an ACID transaction assumes one transactional authority.  
**Use when:** Partial visibility would violate invariants.

---

## `[unit-of-work]`

**Taxon:** Consistency → Collected Change Set  
**Runtime signature:** Related in-memory changes are tracked and committed through one explicit transaction boundary.  
**Implicit checklist:** Identity map, change tracking, commit, rollback, repository coordination, and lifecycle.  
**Description cues:** “Collect changes and save them together”; “one business operation, one commit.”  
**Design levers:** Scope, lazy loading, concurrency, and transaction ownership.  
**Boundary:** Not `[ACID-transaction]`; unit of work is the application coordination pattern around a transaction.  
**Use when:** Several repositories or entities participate in one logical operation.

---

## `[transactional-outbox]`

**Taxon:** Consistency → Atomic State-and-Message Publication  
**Runtime signature:** Domain state and an outbound message are committed in one local transaction, then the message is delivered asynchronously.  
**Implicit checklist:** Outbox record, atomic commit, relay, deduplication, ordering, cleanup, and monitoring.  
**Description cues:** “Update the database and reliably publish an event”; “avoid lost messages after commit.”  
**Design levers:** Polling vs log tailing, ordering, retries, and retention.  
**Boundary:** Not a plain queue write; the outbox closes the database/message dual-write gap.  
**Use when:** State changes must reliably produce external messages.

---

## `[inbox-deduplicator]`

**Taxon:** Consistency → Duplicate Message Suppression  
**Runtime signature:** Consumed message identities are recorded so retried delivery does not repeat the domain effect.  
**Implicit checklist:** Message identity, atomic receipt/effect, retention, replay policy, and collision handling.  
**Description cues:** “The broker may deliver twice, but the action must happen once.”  
**Design levers:** Deduplication window, storage, idempotency keys, and transaction scope.  
**Boundary:** Not `[debouncer]`; duplicate suppression is identity-based, not merely time-based.  
**Use when:** Delivery is at least once.

---

## `[reconciliation-loop]`

**Taxon:** Consistency → Desired-vs-Actual Convergence  
**Runtime signature:** The runtime repeatedly compares intended state with observed state and applies corrections until they agree.  
**Implicit checklist:** Desired source, observation, diff, corrective action, idempotency, backoff, and convergence evidence.  
**Description cues:** “Keep making reality match the spec”; “repair drift automatically.”  
**Design levers:** Cadence, ownership, conflict policy, rate limits, and terminal error.  
**Boundary:** Not `[reactive-control-loop]` in the continuous-control sense; reconciliation is normally discrete and declarative.  
**Use when:** Infrastructure, inventory, synchronization, or eventually consistent state can drift.

---

# X. Class VII — Time, Concurrency, and Resource Control

These tokens govern when work must finish, how much can run, and how contention is bounded.

---

## `[deadline-budget]`

**Taxon:** Temporal Control → End-to-End Completion Budget  
**Runtime signature:** A total completion deadline is propagated and divided across downstream work.  
**Implicit checklist:** Deadline origin, propagation, per-step allocation, cancellation, fallback, and exceeded-deadline semantics.  
**Description cues:** “The whole operation must finish within X”; “downstream calls share one time budget.”  
**Design levers:** Static vs adaptive allocation, tail latency, and partial results.  
**Boundary:** Not `[timeout-policy]`; a deadline is an end-to-end obligation, not one operation’s maximum wait.  
**Use when:** Lateness is itself failure.

---

## `[timeout-policy]`

**Taxon:** Temporal Control → Bounded Wait  
**Runtime signature:** Each external or blocking operation has an explicit maximum wait and a defined timeout response.  
**Implicit checklist:** Timeout value, cancellation, retry eligibility, cleanup, user-visible error, and metrics.  
**Description cues:** “Don’t hang forever”; “give up after X”; “bound every external call.”  
**Design levers:** Connect/read/overall timeout, dynamic timeouts, and fallback.  
**Boundary:** Not `[deadline-budget]`; timeouts bound individual waits.  
**Use when:** The runtime crosses an uncertain dependency boundary.

---

## `[lease]`

**Taxon:** Concurrency Control → Expiring Ownership Grant  
**Runtime signature:** A holder receives temporary ownership that expires unless renewed, allowing recovery after holder failure.  
**Implicit checklist:** Resource identity, holder, expiry, renewal, fencing token, release, and clock assumptions.  
**Description cues:** “Lock it, but don’t leave it stuck forever”; “temporary ownership with heartbeat.”  
**Design levers:** Lease duration, renewal cadence, fencing, and failover.  
**Boundary:** Not `[distributed-lock]`; a lease explicitly expires and requires fencing for safety.  
**Use when:** Workers, leaders, devices, or partitions can lose their owner.

---

## `[distributed-lock]`

**Taxon:** Concurrency Control → Cross-Process Mutual Exclusion  
**Runtime signature:** At most one participant enters a critical section for a named resource under defined failure assumptions.  
**Implicit checklist:** Lock identity, acquisition, timeout, release, fencing, reentrancy, and failure model.  
**Description cues:** “Only one server can do this at a time”; “prevent concurrent modification.”  
**Design levers:** Coordination backend, lease semantics, fairness, and fencing.  
**Boundary:** Not a local mutex; distributed locks must address process failure and stale owners.  
**Use when:** Ownership cannot be modeled more safely through partitioning or idempotency.

---

## `[semaphore]`

**Taxon:** Concurrency Control → Bounded Parallel Access  
**Runtime signature:** A fixed number of permits limits how many executions can use a resource concurrently.  
**Implicit checklist:** Permit count, acquisition, release, timeout, fairness, and leak recovery.  
**Description cues:** “Allow up to N at once”; “protect a scarce pool without forcing one-at-a-time.”  
**Design levers:** Dynamic capacity, weighted permits, and fairness.  
**Boundary:** Not `[concurrency-limiter]` as a broader policy; a semaphore is permit-based access control.  
**Use when:** Connections, devices, GPUs, or other finite resources have known capacity.

---

## `[worker-pool]`

**Taxon:** Resource Control → Interchangeable Executor Capacity  
**Runtime signature:** A bounded set of workers claims independent tasks and returns results.  
**Implicit checklist:** Pool size, queue, worker lifecycle, task isolation, retries, shutdown, and autoscaling.  
**Description cues:** “Use several workers”; “process jobs in parallel”; “reuse execution processes.”  
**Design levers:** Fixed vs elastic capacity, task affinity, warm state, and failure replacement.  
**Boundary:** Not `[actor-runtime]`; workers are interchangeable and normally do not own durable identity.  
**Use when:** Independent tasks require bounded parallel throughput.

---

## `[concurrency-limiter]`

**Taxon:** Resource Control → Maximum In-Flight Work  
**Runtime signature:** The runtime prevents more than a configured amount of work from being active at once.  
**Implicit checklist:** Scope, limit, queue/reject policy, fairness, metrics, and dynamic adjustment.  
**Description cues:** “Only run ten at a time”; “avoid overwhelming the database or API.”  
**Design levers:** Global vs per-tenant limits, adaptive limits, and priority.  
**Boundary:** Not `[rate-limiter]`; concurrency limits active work, not starts per unit time.  
**Use when:** Service capacity is constrained by simultaneous operations.

---

## `[rate-limiter]`

**Taxon:** Resource Control → Starts-Per-Time Budget  
**Runtime signature:** Requests or actions are admitted according to a defined rate and burst allowance.  
**Implicit checklist:** Identity, rate, burst, algorithm, distributed consistency, and rejection metadata.  
**Description cues:** “No more than 100 per minute”; “respect provider limits”; “cap user activity.”  
**Design levers:** Token bucket, leaky bucket, sliding window, and quotas.  
**Boundary:** Not `[concurrency-limiter]`; rate limits arrival frequency.  
**Use when:** Services, budgets, or fair use require frequency control.

---

## `[backpressure-controller]`

**Taxon:** Flow Control → Downstream Capacity Signaling  
**Runtime signature:** When consumers cannot keep up, upstream production slows, buffers, sheds, or reshapes work.  
**Implicit checklist:** Capacity signal, buffer limit, propagation, shed policy, recovery, and observability.  
**Description cues:** “Don’t let producers overwhelm consumers”; “slow intake when the queue grows.”  
**Design levers:** Pull vs push, bounded buffers, adaptive throttling, and load shedding.  
**Boundary:** Not `[rate-limiter]`; backpressure responds to current downstream capacity.  
**Use when:** Streams, queues, pipelines, or services can accumulate unbounded work.

---

## `[batcher]`

**Taxon:** Workload Control → Multi-Item Execution Grouping  
**Runtime signature:** Multiple compatible items are collected and processed in one operation to improve throughput or cost.  
**Implicit checklist:** Batch key, maximum size, maximum wait, partial failure, ordering, and response correlation.  
**Description cues:** “Group requests together”; “send one bulk call”; “process chunks.”  
**Design levers:** Size/time thresholds, adaptive batching, and per-item errors.  
**Boundary:** Not `[batch-runtime]`; batching is a local optimization inside any runtime topology.  
**Use when:** Per-call overhead dominates and bounded extra latency is acceptable.

---

## `[debouncer]`

**Taxon:** Temporal Control → Quiet-Period Coalescing  
**Runtime signature:** Repeated triggers collapse into one execution after activity has remained quiet for a defined interval.  
**Implicit checklist:** Key, quiet interval, leading/trailing behavior, cancellation, and maximum wait.  
**Description cues:** “Wait until changes stop”; “don’t run on every keystroke or file event.”  
**Design levers:** Leading vs trailing edge, maximum wait, and per-key state.  
**Boundary:** Not `[throttler]`; debouncing delays until a quiet period rather than allowing periodic execution.  
**Use when:** Bursts represent one evolving intent.

---

## `[throttler]`

**Taxon:** Temporal Control → Maximum Execution Frequency  
**Runtime signature:** Repeated triggers are allowed at no more than a defined frequency while activity continues.  
**Implicit checklist:** Key, interval, leading/trailing behavior, dropped/coalesced policy, and metrics.  
**Description cues:** “At most once per second”; “keep updating, but not on every event.”  
**Design levers:** Fixed vs adaptive interval and per-key scope.  
**Boundary:** Not `[debouncer]`; throttling permits continued periodic execution during sustained activity.  
**Use when:** Continued updates are required but every event is too expensive.

---

## `[quiescence-gate]`

**Taxon:** Lifecycle Control → Safe Inactivity Boundary  
**Runtime signature:** New work is stopped and in-flight work drains to a known quiet point before maintenance, migration, snapshot, or shutdown.  
**Implicit checklist:** Admission stop, in-flight inventory, drain timeout, force policy, state flush, and evidence.  
**Description cues:** “Stop taking new work and wait until current work finishes”; “reach a safe quiet point.”  
**Design levers:** Drain scope, timeout, cancellation, and rolling operation.  
**Boundary:** Not `[shutdown-hook]`; quiescence is a coordinated runtime state, not one cleanup callback.  
**Use when:** Changes require a stable execution boundary.

---

# XI. Class VIII — Integration and Side-Effect Mediation

These tokens control how the runtime crosses into external systems, tools, networks, devices, money, files, or irreversible actions.

---

## `[gateway]`

**Taxon:** Integration → Governed External Boundary  
**Runtime signature:** One boundary centralizes protocol translation, authentication, policy, retries, and observability for an external capability.  
**Implicit checklist:** Interface, protocol, credentials, validation, timeout, retry, rate limit, and audit.  
**Description cues:** “All access to this provider or device goes through one place”; “hide external complexity.”  
**Design levers:** Synchronous/asynchronous behavior, caching, failover, and version adaptation.  
**Boundary:** Not `[adapter]`; a gateway governs an external boundary and operational policy.  
**Use when:** External access must be consistent and controllable.

---

## `[adapter]`

**Taxon:** Integration → Interface Translation  
**Runtime signature:** A concrete external or legacy interface is translated into the interface expected by the core system.  
**Implicit checklist:** Source contract, target contract, mapping, error translation, versioning, and tests.  
**Description cues:** “Make this provider look like our interface”; “translate one API shape into another.”  
**Design levers:** Lossy fields, capability differences, and error normalization.  
**Boundary:** Not `[gateway]`; an adapter primarily changes shape rather than owning boundary policy.  
**Use when:** Core semantics must survive replaceable implementations.

---

## `[anti-corruption-layer]`

**Taxon:** Integration → Domain Semantic Isolation  
**Runtime signature:** A translation layer prevents an external system’s concepts, names, and constraints from contaminating the internal domain model.  
**Implicit checklist:** Semantic mapping, invariants, translation ownership, unsupported concepts, and version drift.  
**Description cues:** “Don’t let the vendor’s model leak through the whole codebase”; “translate into our domain language.”  
**Design levers:** Mapping depth, canonical model, exceptions, and bidirectional translation.  
**Boundary:** Not a thin adapter; this layer protects meaning, not only method signatures.  
**Use when:** An external domain has powerful but incompatible semantics.

---

## `[tool-broker]`

**Taxon:** Integration → Controlled Capability Invocation  
**Runtime signature:** Tools are registered, selected, authorized, invoked, normalized, and audited through one runtime broker.  
**Implicit checklist:** Tool schema, discovery, permission, argument validation, timeout, side-effect class, and result normalization.  
**Description cues:** “Let the system use tools safely”; “choose and call available actions through one layer.”  
**Design levers:** Tool registry, retries, simulation, approvals, and sandboxing.  
**Boundary:** Not `[capability-discovery]`; the broker governs invocation after capabilities are known.  
**Use when:** Agents, automation platforms, plugin systems, or operators invoke heterogeneous capabilities.

---

## `[side-effect-boundary]`

**Taxon:** Integration → Effectful Action Isolation  
**Runtime signature:** Operations that change external state are explicitly separated from pure computation and receive stronger controls.  
**Implicit checklist:** Effect classification, validation, idempotency, authorization, preview, audit, and rollback or compensation.  
**Description cues:** “Separate deciding from actually doing”; “all writes, sends, and deletes go through one boundary.”  
**Design levers:** Effect types, dry-run, approval, batching, and transactional coupling.  
**Boundary:** Not a repository abstraction; the defining property is external consequence.  
**Use when:** Correctness depends on knowing exactly where irreversible action occurs.

---

## `[command-validator]`

**Taxon:** Integration → Pre-Effect Semantic Validation  
**Runtime signature:** A proposed external action is checked against schema, invariants, current state, authority, and safety policy before dispatch.  
**Implicit checklist:** Argument schema, preconditions, authority, state freshness, forbidden combinations, and explanation.  
**Description cues:** “Check the action before sending it”; “reject impossible or unsafe commands.”  
**Design levers:** Static vs live checks, repair suggestions, and fail-closed behavior.  
**Boundary:** Not `[input-validator]`; command validation is tied to consequential action and current runtime state.  
**Use when:** Tools, payments, deployments, devices, or destructive changes are involved.

---

## `[dry-run]`

**Taxon:** Integration → Non-Effectful Execution Preview  
**Runtime signature:** The runtime executes planning, validation, selection, and diff generation while suppressing external side effects.  
**Implicit checklist:** Effect interception, deterministic inputs, preview output, unsupported-effect warning, and parity test.  
**Description cues:** “Show what it would do without doing it”; “simulate the deployment, delete, or send.”  
**Design levers:** Fidelity, external reads, generated diff, and approval handoff.  
**Boundary:** Not `[simulation]`; dry-run mirrors a real operation while withholding effects.  
**Use when:** High-impact or bulk actions need inspection first.

---

## `[actuation-gate]`

**Taxon:** Integration → Physical or Irreversible Action Authorization  
**Runtime signature:** A final gate verifies command validity, system state, interlocks, authority, and timing immediately before actuation.  
**Implicit checklist:** Fresh state, command expiry, safety interlocks, authority, sequence, acknowledgement, and abort path.  
**Description cues:** “Check one last time before moving, firing, or transferring”; “decision is not action until this gate.”  
**Design levers:** Latency, dual control, hardware interlocks, and command signing.  
**Boundary:** Not `[approval-gate]`; actuation gates can be automatic and operate at machine timescales.  
**Use when:** Stale or malformed commands can cause physical, financial, or irreversible harm.

---

## `[egress-controller]`

**Taxon:** Integration → Outbound Data and Action Boundary  
**Runtime signature:** All outbound network calls, data transfers, messages, and tool invocations are filtered and attributed.  
**Implicit checklist:** Destination allowlist, data classification, credentials, rate/cost limits, logging, and block reason.  
**Description cues:** “Control what can leave the system”; “only approved destinations”; “track every outbound action.”  
**Design levers:** Domain/IP policy, payload inspection, tenant scope, and break-glass.  
**Boundary:** Not `[output-validator]`; egress control governs transmission, not only content quality.  
**Use when:** The environment is high-trust, regulated, agentic, or isolated.

---

## `[callback-correlator]`

**Taxon:** Integration → Asynchronous Response Reattachment  
**Runtime signature:** A later callback is authenticated and matched to the correct pending operation before progress resumes.  
**Implicit checklist:** Correlation identifier, authenticity, expiry, duplicate handling, pending-state lookup, and timeout race.  
**Description cues:** “The provider responds later”; “resume the original job when the callback arrives.”  
**Design levers:** Callback token, idempotency, late response, and cancellation.  
**Boundary:** Not `[webhook-ingress]`; correlation reconnects a callback to an existing execution.  
**Use when:** Providers, payments, scans, jobs, or signatures complete asynchronously.

---
# XII. Class IX — Failure Containment, Recovery, and Continuity

These tokens specify how the runtime behaves when dependencies, data, processes, or assumptions fail.

---

## `[fail-fast]`

**Taxon:** Failure Policy → Immediate Defect Exposure  
**Runtime signature:** Execution stops at the first violated invariant rather than continuing with contaminated state.  
**Implicit checklist:** Invariant, detection point, cleanup, error context, no partial effects, and caller contract.  
**Description cues:** “Stop immediately if this is wrong”; “don’t continue after invalid state.”  
**Design levers:** Assertion scope, production behavior, cleanup, and diagnostics.  
**Boundary:** Not `[fail-closed]`; fail-fast concerns defect propagation, not permission default.  
**Use when:** Continued execution would hide the original fault or amplify damage.

---

## `[fail-closed]`

**Taxon:** Failure Policy → Deny on Uncertainty  
**Runtime signature:** When policy, identity, validation, or safety checks cannot complete, the protected action is denied.  
**Implicit checklist:** Protected action, uncertainty states, denial response, operator path, and audit.  
**Description cues:** “If the check fails, do not allow it”; “default to safe denial.”  
**Design levers:** Availability tradeoff, fallback authority, and user explanation.  
**Boundary:** Not `[fail-fast]`; the runtime can continue while the guarded action remains blocked.  
**Use when:** Security, privacy, safety, or high-consequence authorization dominates availability.

---

## `[fail-open]`

**Taxon:** Failure Policy → Permit on Control Failure  
**Runtime signature:** When a noncritical control cannot respond, the primary service continues under an explicit risk acceptance.  
**Implicit checklist:** Eligible failures, duration, alerting, degraded marking, recovery, and audit.  
**Description cues:** “Keep serving even if this optional check is down”; “availability over enforcement here.”  
**Design levers:** Scope, time limit, monitoring, and compensating controls.  
**Boundary:** Not a generic resilience tactic; fail-open is a conscious policy decision with risk.  
**Use when:** Denial would cause greater harm than temporary loss of the control.

---

## `[retry-policy]`

**Taxon:** Recovery → Controlled Reattempt  
**Runtime signature:** Transient failures are retried under bounded, classified, observable rules.  
**Implicit checklist:** Retryable errors, maximum attempts, backoff, jitter, idempotency, deadline, and final disposition.  
**Description cues:** “Try again on temporary failure”; “retry with backoff, not blindly.”  
**Design levers:** Exponential backoff, retry budget, server hints, and hedging.  
**Boundary:** Not a loop around every exception; retries require transient classification and safe repetition.  
**Use when:** Repetition can succeed without duplicating effects.

---

## `[circuit-breaker]`

**Taxon:** Failure Containment → Dependency Isolation  
**Runtime signature:** Repeated dependency failures open a circuit that rejects or redirects calls until a recovery probe succeeds.  
**Implicit checklist:** Failure threshold, rolling window, open duration, half-open probes, fallback, and metrics.  
**Description cues:** “Stop hammering a failing service”; “temporarily cut it off after repeated failures.”  
**Design levers:** Threshold, probe count, per-route scope, and fallback.  
**Boundary:** Not `[rate-limiter]`; the circuit responds to failure, not volume alone.  
**Use when:** A failing dependency can cause cascading failure.

---

## `[bulkhead]`

**Taxon:** Failure Containment → Resource Partition Isolation  
**Runtime signature:** Separate capacity pools prevent one dependency, tenant, workload, or failure class from exhausting all resources.  
**Implicit checklist:** Partition key, reserved capacity, overflow policy, fairness, metrics, and rebalancing.  
**Description cues:** “One customer or job type must not take down everything”; “separate pools.”  
**Design levers:** Thread/connection pools, tenant quotas, and priority classes.  
**Boundary:** Not `[concurrency-limiter]`; bulkheads isolate categories rather than setting one global maximum.  
**Use when:** Shared capacity creates correlated failure.

---

## `[fallback]`

**Taxon:** Recovery → Alternate Service or Result  
**Runtime signature:** When the preferred path fails or exceeds budget, a defined lower-fidelity alternative produces a bounded result.  
**Implicit checklist:** Trigger, alternate source, quality label, stale-data policy, user disclosure, and recovery.  
**Description cues:** “Use cached, default, or secondary data if primary fails”; “degrade to simpler behavior.”  
**Design levers:** Fallback chain, staleness, feature loss, and confidence.  
**Boundary:** Not `[fail-open]`; fallback supplies an alternate result rather than bypassing a control.  
**Use when:** Partial service is preferable to total failure.

---

## `[graceful-degradation]`

**Taxon:** Continuity → Prioritized Feature Reduction  
**Runtime signature:** The runtime preserves essential functions by shedding optional work or quality under stress.  
**Implicit checklist:** Essential function, degradation levels, trigger, user visibility, recovery order, and tests.  
**Description cues:** “Keep the core working”; “turn off expensive extras when overloaded.”  
**Design levers:** Feature priority, quality levels, load shedding, and operator controls.  
**Boundary:** Not `[fallback]`; degradation is a coordinated service mode, not one alternate call.  
**Use when:** Resources or dependencies can become constrained.

---

## `[dead-letter-queue]`

**Taxon:** Recovery → Undeliverable Message Preservation  
**Runtime signature:** Messages exceeding retry or validation policy are isolated with failure context for inspection or controlled replay.  
**Implicit checklist:** Original payload, reason, attempts, timestamps, source, replay controls, and retention.  
**Description cues:** “Don’t drop failed messages”; “put poison jobs somewhere inspectable.”  
**Design levers:** Redrive, retention, alerting, and sensitive-data controls.  
**Boundary:** Not `[exception-queue]`; dead letters represent delivery or processing failure, not necessarily semantic ambiguity.  
**Use when:** Silent loss is unacceptable.

---

## `[quarantine]`

**Taxon:** Failure Containment → Suspect Item Isolation  
**Runtime signature:** Potentially unsafe, corrupt, malicious, or inconsistent items are removed from normal processing without being destroyed.  
**Implicit checklist:** Quarantine reason, evidence, access control, review path, release/disposal, and retention.  
**Description cues:** “Isolate suspicious files, records, or devices”; “don’t let it contaminate the rest.”  
**Design levers:** Automatic vs manual release, sandbox analysis, and chain of custody.  
**Boundary:** Not `[dead-letter-queue]`; quarantine is a safety boundary, not merely exhausted retries.  
**Use when:** Continued contact can spread harm or corrupt state.

---

## `[compensating-action]`

**Taxon:** Recovery → Semantic Undo  
**Runtime signature:** A new action counteracts a prior committed side effect when literal rollback is unavailable.  
**Implicit checklist:** Original effect, compensation, idempotency, ordering, partial compensation, and audit.  
**Description cues:** “Refund after capture”; “send cancellation after booking”; “undo via another action.”  
**Design levers:** Compensation completeness, irreversible steps, and operator review.  
**Boundary:** Not database rollback; compensation creates another domain event.  
**Use when:** External or long-lived effects have already committed.

---

## `[rollback-controller]`

**Taxon:** Recovery → Version or Configuration Reversal  
**Runtime signature:** The runtime returns a deployment, model, configuration, or artifact to a known prior state under explicit triggers.  
**Implicit checklist:** Previous state, trigger, compatibility, data implications, authority, verification, and audit.  
**Description cues:** “Automatically revert if health drops”; “return to last known good.”  
**Design levers:** Automatic vs manual rollback, rollback window, state migration, and canary signals.  
**Boundary:** Not `[compensating-action]`; rollback restores a prior controlled version or configuration.  
**Use when:** Releases or configuration changes have measurable health criteria.

---

## `[failover]`

**Taxon:** Continuity → Alternate Runtime Ownership  
**Runtime signature:** Traffic or responsibility transfers from an unhealthy primary to a prepared secondary.  
**Implicit checklist:** Failure detection, secondary readiness, state replication, promotion, split-brain prevention, and failback.  
**Description cues:** “Switch to backup”; “promote the standby”; “continue in another region.”  
**Design levers:** Active-passive vs active-active, RPO/RTO, routing, and fencing.  
**Boundary:** Not `[fallback]`; failover preserves the same service role on alternate infrastructure.  
**Use when:** Service continuity justifies duplicate capacity.

---

## `[watchdog]`

**Taxon:** Recovery → Liveness Enforcement  
**Runtime signature:** An independent monitor expects progress or heartbeat and restarts, resets, isolates, or escalates stalled execution.  
**Implicit checklist:** Heartbeat/progress signal, timeout, corrective action, false-positive control, escalation, and audit.  
**Description cues:** “Restart it if it hangs”; “independent timer watches the process or device.”  
**Design levers:** Heartbeat interval, reset scope, escalation, and hardware vs software implementation.  
**Boundary:** Not `[health-check]`; a watchdog acts when liveness fails.  
**Use when:** Stalled execution must not persist indefinitely.

---

## `[kill-switch]`

**Taxon:** Continuity and Safety → Immediate Global Stop  
**Runtime signature:** An authorized control rapidly prevents new actions and halts or isolates ongoing execution across a defined scope.  
**Implicit checklist:** Authority, scope, propagation, safe-stop behavior, state preservation, verification, and restart procedure.  
**Description cues:** “Stop everything now”; “disable all automated actions”; “emergency shutdown.”  
**Design levers:** Local/global scope, hardware path, offline operation, and dual control.  
**Boundary:** Not `[operator-override]`; a kill switch prioritizes immediate cessation over graceful intervention.  
**Use when:** Continued execution can create unacceptable harm.

---

# XIII. Class X — Observation, Evidence, and Replay

These tokens expose what happened during execution and make failures, causality, and changes reconstructable.

---

## `[structured-logging]`

**Taxon:** Runtime Evidence → Machine-Queryable Event Records  
**Runtime signature:** Runtime events are emitted with stable fields, severity, timestamps, identities, and controlled sensitive data.  
**Implicit checklist:** Schema, timestamp, severity, actor, correlation, redaction, retention, and sampling.  
**Description cues:** “Logs we can search and aggregate”; “not free-form print statements.”  
**Design levers:** Event taxonomy, JSON/schema, sampling, retention, and privacy.  
**Boundary:** Not `[audit-journal]`; operational logs need not be immutable or legally attributable.  
**Use when:** Diagnosis and operations cross components.

---

## `[correlation-context]`

**Taxon:** Runtime Evidence → End-to-End Execution Identity  
**Runtime signature:** A trace, request, job, session, or business identifier propagates through every relevant step and record.  
**Implicit checklist:** Identifier creation, propagation, child spans, cross-protocol mapping, log inclusion, and privacy.  
**Description cues:** “Tie all these calls together”; “follow one job across services.”  
**Design levers:** Trace IDs, baggage, business keys, and sampling.  
**Boundary:** Not `[distributed-tracing]`; correlation context is the identity substrate tracing uses.  
**Use when:** One operation crosses process or system boundaries.

---

## `[distributed-tracing]`

**Taxon:** Runtime Evidence → Cross-Service Causal Timeline  
**Runtime signature:** Spans record nested operations, timing, dependencies, errors, and attributes across a distributed execution.  
**Implicit checklist:** Trace/span identity, propagation, parentage, timing, status, sampling, and sensitive-data policy.  
**Description cues:** “See where time went across services”; “follow the request through every hop.”  
**Design levers:** Sampling, span granularity, baggage, and tail-based retention.  
**Boundary:** Not `[structured-logging]`; traces preserve causal structure and timing.  
**Use when:** Latency and failure diagnosis require a cross-service timeline.

---

## `[metrics-emitter]`

**Taxon:** Runtime Evidence → Numeric Behavior Measurement  
**Runtime signature:** The runtime emits counters, gauges, histograms, and distributions tied to meaningful dimensions.  
**Implicit checklist:** Metric definition, units, cardinality, aggregation, labels, collection interval, and ownership.  
**Description cues:** “Measure rate, errors, latency, and queue depth”; “alert from numeric signals.”  
**Design levers:** Histograms, exemplars, cardinality, and SLI mapping.  
**Boundary:** Not `[structured-logging]`; metrics summarize behavior rather than record each event.  
**Use when:** Health, capacity, trends, or automated gates need numerical evidence.

---

## `[health-check]`

**Taxon:** Runtime Evidence → Current Service Viability Probe  
**Runtime signature:** A bounded probe reports whether a component is alive, ready, and capable of serving its intended role.  
**Implicit checklist:** Liveness, readiness, dependency policy, timeout, cheapness, and false-positive control.  
**Description cues:** “Can this instance accept work?”; “is it alive and ready?”  
**Design levers:** Startup/readiness/liveness distinction and dependency depth.  
**Boundary:** Not `[watchdog]`; a health check reports state but does not necessarily take corrective action.  
**Use when:** Load balancers, orchestrators, operators, or failover need current viability.

---

## `[heartbeat]`

**Taxon:** Runtime Evidence → Periodic Liveness Signal  
**Runtime signature:** A component periodically proves continued presence or progress to another component.  
**Implicit checklist:** Identity, cadence, expiry, sequence, clock assumptions, and missed-heartbeat policy.  
**Description cues:** “Send a signal every few seconds so we know it’s alive.”  
**Design levers:** Push/pull, progress payload, jitter, and timeout.  
**Boundary:** Not `[health-check]`; heartbeats are continuous liveness evidence rather than on-demand inspection.  
**Use when:** Leases, workers, devices, or distributed membership need liveness evidence.

---

## `[audit-journal]`

**Taxon:** Runtime Evidence → Attributable Decision and Action Record  
**Runtime signature:** Security-, financial-, policy-, or governance-relevant actions are recorded with actor, authority, before/after state, and reason.  
**Implicit checklist:** Actor, action, target, time, authority, before/after, reason, integrity, and retention.  
**Description cues:** “Who changed what and why”; “record every consequential action.”  
**Design levers:** Immutability, tamper evidence, privacy, export, and retention.  
**Boundary:** Not `[structured-logging]`; audit records support accountability and dispute resolution.  
**Use when:** Actions need durable attribution.

---

## `[provenance-trace]`

**Taxon:** Runtime Evidence → Input-to-Output Lineage  
**Runtime signature:** Outputs retain links to the inputs, transformations, versions, decisions, and tools that produced them.  
**Implicit checklist:** Source identities, versions, transformation steps, parameters, actor/model, timestamps, and hashes.  
**Description cues:** “Show exactly where this result came from”; “trace every output back to sources.”  
**Design levers:** Granularity, storage, privacy, and reproducibility.  
**Boundary:** Not `[correlation-context]`; provenance explains derivation, not merely one execution path.  
**Use when:** Research, data, documents, AI outputs, or regulated decisions must be traceable.

---

## `[runtime-inspector]`

**Taxon:** Runtime Evidence → Live Execution Introspection  
**Runtime signature:** Operators can inspect active instances, state, queues, locks, timers, branches, and recent decisions without modifying them.  
**Implicit checklist:** Read-only view, identity, state redaction, freshness, performance impact, and access control.  
**Description cues:** “See what it is doing right now”; “inspect stuck workflows or jobs.”  
**Design levers:** Live vs sampled state, safe queries, snapshots, and filtering.  
**Boundary:** Not `[observability-console]` as a UI artifact; this token names the introspection capability underneath.  
**Use when:** Long-lived or distributed execution must be diagnosable.

---

## `[replay-log]`

**Taxon:** Runtime Evidence → Re-executable Input History  
**Runtime signature:** The runtime preserves ordered inputs and sufficient metadata to reprocess or investigate prior execution.  
**Implicit checklist:** Input capture, ordering, versions, redaction, retention, replay isolation, and side-effect suppression.  
**Description cues:** “Run the same events again”; “reproduce what happened from recorded inputs.”  
**Design levers:** Full vs sampled capture, version pinning, privacy, and replay speed.  
**Boundary:** Not `[audit-journal]`; replay logs optimize re-execution rather than accountability.  
**Use when:** Debugging, migration, recovery, or new projections require historical inputs.

---

## `[deterministic-replay]`

**Taxon:** Runtime Evidence → Repeatable Execution Reconstruction  
**Runtime signature:** Recorded inputs, timing decisions, randomness, versions, and external responses reproduce the same execution state.  
**Implicit checklist:** Input log, clock control, random seeds, version pinning, external-response capture, and effect isolation.  
**Description cues:** “Make the bug happen exactly again”; “re-run the execution deterministically.”  
**Design levers:** Virtual time, nondeterminism capture, and compatibility.  
**Boundary:** Not `[replay-log]`; deterministic replay additionally controls nondeterministic influences.  
**Use when:** Concurrency, workflows, simulations, or agents fail in hard-to-reproduce ways.

---

## `[shadow-mode]`

**Taxon:** Runtime Evidence → Non-Authoritative Parallel Execution  
**Runtime signature:** A candidate implementation receives production-equivalent inputs and produces results without controlling real outcomes.  
**Implicit checklist:** Input mirroring, side-effect suppression, result comparison, privacy, capacity, and divergence reporting.  
**Description cues:** “Run the new logic beside the old without affecting users”; “compare silently.”  
**Design levers:** Traffic sampling, state sync, cost, and comparison metrics.  
**Boundary:** Not `[dry-run]`; shadow mode continuously evaluates a candidate against real traffic.  
**Use when:** High-risk routing, models, policies, or processors need production evidence before authority.

---

## `[canary-execution]`

**Taxon:** Runtime Evidence → Limited Authoritative Exposure  
**Runtime signature:** A new version controls a small, bounded share of real execution while health signals govern expansion or rollback.  
**Implicit checklist:** Cohort, traffic percentage, success metrics, guardrails, rollback, duration, and comparability.  
**Description cues:** “Send one percent to the new version”; “expand only if metrics stay healthy.”  
**Design levers:** Cohort selection, ramp schedule, statistical confidence, and rollback.  
**Boundary:** Not `[shadow-mode]`; canary output is authoritative for its cohort.  
**Use when:** Release risk can be reduced through bounded real exposure.

---

# XIV. Class XI — Policy, Security, Privacy, and Human Authority

These tokens enforce who may act, what information may cross a boundary, and when human authority supersedes automation.

---

## `[policy-enforcement-point]`

**Taxon:** Runtime Governance → Decision Enforcement Boundary  
**Runtime signature:** A runtime boundary obtains or computes a policy decision and enforces allow, deny, modify, or obligation outcomes.  
**Implicit checklist:** Subject, action, resource, context, policy version, decision, obligations, and audit.  
**Description cues:** “Enforce policy before every action”; “central place where allow or deny becomes real.”  
**Design levers:** Local vs remote decision, caching, fail-open/closed behavior, and obligations.  
**Boundary:** Not `[policy-engine]` as a decision service; the enforcement point controls the actual runtime action.  
**Use when:** Policy must be impossible to bypass accidentally.

---

## `[authentication-boundary]`

**Taxon:** Runtime Security → Identity Establishment  
**Runtime signature:** Untrusted identity evidence is verified and converted into an authenticated principal with explicit assurance level.  
**Implicit checklist:** Credential type, verification, freshness, replay defense, session binding, failure, and audit.  
**Description cues:** “Verify who this is before creating a session”; “turn credentials into identity.”  
**Design levers:** MFA, device binding, federation, and step-up authentication.  
**Boundary:** Not `[authorization-gate]`; authentication establishes identity, not permission.  
**Use when:** Anonymous or external actors cross into a trusted session.

---

## `[authorization-gate]`

**Taxon:** Runtime Security → Permission Decision  
**Runtime signature:** A principal’s permission to perform one action on one resource is checked using current context before execution.  
**Implicit checklist:** Principal, action, resource, policy, tenant, current state, and decision evidence.  
**Description cues:** “Can this user or service do this specific thing?”; “check permission at the point of action.”  
**Design levers:** RBAC, ABAC, relationship-based access, and caching.  
**Boundary:** Not a hidden UI state; authorization must guard the server, tool, or action boundary.  
**Use when:** Any protected side effect is possible.

---

## `[least-privilege-session]`

**Taxon:** Runtime Security → Minimum Scoped Authority  
**Runtime signature:** An execution receives only the permissions, tools, data scopes, and duration necessary for its current task.  
**Implicit checklist:** Task scope, capabilities, expiry, elevation path, revocation, and audit.  
**Description cues:** “Give it only what it needs for this job”; “temporary scoped access.”  
**Design levers:** Capability tokens, short-lived credentials, and per-step elevation.  
**Boundary:** Not a static low-privilege account; authority is tailored to the execution.  
**Use when:** Agents, jobs, operators, services, or integrations act with delegated authority.

---

## `[execution-sandbox]`

**Taxon:** Runtime Security → Effect and Resource Isolation  
**Runtime signature:** Untrusted or experimental execution is confined by filesystem, network, process, time, and resource boundaries.  
**Implicit checklist:** Allowed resources, network policy, mounts, CPU/memory/time limits, syscall/tool policy, and teardown.  
**Description cues:** “Run this safely without touching the real system”; “isolated code or tool execution.”  
**Design levers:** Container, VM, or process isolation, disposable state, and egress policy.  
**Boundary:** Not `[playground]` or `[sandbox]` as a UI artifact; this is the runtime containment mechanism.  
**Use when:** Code, plugins, models, transforms, or tests are untrusted.

---

## `[quota-enforcer]`

**Taxon:** Runtime Governance → Cumulative Resource Entitlement  
**Runtime signature:** Consumption is measured against per-actor or per-tenant allowances and further work is delayed, reduced, or denied.  
**Implicit checklist:** Quota unit, period, identity, reservation, accounting, overage, reset, and audit.  
**Description cues:** “Each tenant gets X per month”; “stop when budget is exhausted.”  
**Design levers:** Hard/soft quota, preauthorization, burst credits, and billing integration.  
**Boundary:** Not `[rate-limiter]`; quotas govern cumulative entitlement over a period.  
**Use when:** Cost, fairness, licensing, or capacity requires cumulative accounting.

---

## `[consent-gate]`

**Taxon:** Runtime Privacy → Purpose-Bound Permission  
**Runtime signature:** Data collection, processing, or transmission proceeds only under valid consent for the specific purpose and context.  
**Implicit checklist:** Subject, purpose, scope, notice, proof, expiry or withdrawal, and downstream propagation.  
**Description cues:** “Only process or share this after consent”; “respect withdrawn permission.”  
**Design levers:** Granularity, jurisdiction, re-consent, and proof storage.  
**Boundary:** Not a checkbox; consent must bind actual runtime behavior and revocation.  
**Use when:** User permission is the governing basis for processing.

---

## `[redaction-filter]`

**Taxon:** Runtime Privacy → Sensitive Content Removal  
**Runtime signature:** Sensitive fields or spans are detected and removed or transformed before storage, logging, display, or egress.  
**Implicit checklist:** Data classes, detection, replacement, confidence, false-negative policy, audit, and reversibility.  
**Description cues:** “Strip secrets or PII before logging or sending”; “mask sensitive values.”  
**Design levers:** Tokenization, irreversible redaction, allowlists, and manual review.  
**Boundary:** Not `[redaction-studio]`; this is automatic runtime enforcement.  
**Use when:** Logs, prompts, exports, analytics, or external boundaries can carry sensitive data.

---

## `[retention-enforcer]`

**Taxon:** Runtime Governance → Time-Bound Data Lifecycle  
**Runtime signature:** Records are retained, archived, anonymized, or destroyed according to applicable policy and holds.  
**Implicit checklist:** Record class, retention clock, legal hold, deletion proof, exceptions, and audit.  
**Description cues:** “Delete after 30 days”; “retain financial records seven years”; “don’t delete held data.”  
**Design levers:** Event-based clocks, backup treatment, and cascading deletion.  
**Boundary:** Not a periodic cleanup script; retention is policy-driven and evidence-bearing.  
**Use when:** Keeping data too long or too briefly creates risk.

---

## `[four-eyes-control]`

**Taxon:** Human Authority → Independent Dual Approval  
**Runtime signature:** A consequential action requires two distinct authorized people, with self-approval and collusion paths constrained.  
**Implicit checklist:** Separate identities, independence, decision context, order or quorum, expiry, and audit.  
**Description cues:** “Two people must approve”; “maker-checker”; “no one person can execute alone.”  
**Design levers:** Sequential vs parallel approval, role separation, and emergency path.  
**Boundary:** Not `[approval-gate]`; four-eyes explicitly requires independent dual authority.  
**Use when:** Payments, security changes, releases, or high-risk operations need divided authority.

---

## `[break-glass]`

**Taxon:** Human Authority → Emergency Privilege Elevation  
**Runtime signature:** Exceptional access bypasses normal restrictions under strong identity, reason, time limit, alerting, and after-the-fact review.  
**Implicit checklist:** Emergency condition, strong authentication, scope, expiry, notification, immutable audit, and review.  
**Description cues:** “Emergency admin access”; “override normal controls during an incident.”  
**Design levers:** Dual approval, sealed credentials, automatic revocation, and retrospective review.  
**Boundary:** Not `[operator-override]`; break-glass expands authority that is normally unavailable.  
**Use when:** Ordinary controls can block necessary emergency recovery.

---

## `[manual-fallback]`

**Taxon:** Human Authority → Human Replacement of Automation  
**Runtime signature:** A documented human procedure preserves the essential outcome when automation is unavailable or untrusted.  
**Implicit checklist:** Trigger, operator role, required inputs, procedure, evidence capture, reintegration, and capacity limit.  
**Description cues:** “People can do it manually if the system is down”; “fallback to operator processing.”  
**Design levers:** Training, throughput, data entry, reconciliation, and exit criteria.  
**Boundary:** Not `[operator-override]`; manual fallback replaces a failed automation path rather than steering it live.  
**Use when:** Continuity matters more than full automation.

---
# XV. Class XII — Physical, Embedded, and Real-Time Runtime

These tokens cover runtime semantics where software observes and changes the physical world under timing, stability, and safety constraints.

---

## `[sensor-ingestion]`

**Taxon:** Physical Runtime → Measurement Admission  
**Runtime signature:** Raw sensor readings are timestamped, calibrated, validated, normalized, and admitted with quality metadata.  
**Implicit checklist:** Clock, calibration, units, range, missing samples, quality flags, buffering, and provenance.  
**Description cues:** “Read measurements from sensors”; “normalize device data before use.”  
**Design levers:** Sampling rate, filtering, calibration, clock synchronization, and packet loss.  
**Boundary:** Not a device driver alone; ingestion establishes trustworthy measurement semantics.  
**Use when:** Analytics, fusion, control, or safety decisions depend on measurements.

---

## `[sensor-fusion]`

**Taxon:** Physical Runtime → Multi-Source State Estimation  
**Runtime signature:** Measurements from multiple sensors are combined into one state estimate with uncertainty.  
**Implicit checklist:** Coordinate frames, time alignment, noise model, confidence, outlier rejection, and failure modes.  
**Description cues:** “Combine GPS, IMU, and camera”; “use several noisy sensors to estimate reality.”  
**Design levers:** Kalman or particle filters, weighting, calibration, and observability.  
**Boundary:** Not an `[aggregator]`; fusion reasons about uncertainty and shared latent state.  
**Use when:** No single sensor is sufficient or reliable.

---

## `[feedback-controller]`

**Taxon:** Physical Runtime → Error-Correcting Actuation  
**Runtime signature:** Measured output is compared with a target and control action is adjusted to reduce error over time.  
**Implicit checklist:** Setpoint, measurement, error, control law, saturation, stability, sampling, and failsafe.  
**Description cues:** “Keep temperature, speed, or position at target”; “correct based on measured error.”  
**Design levers:** PID or state-space control, gain tuning, anti-windup, and filtering.  
**Boundary:** Not `[reconciliation-loop]`; feedback control operates continuously under dynamic-system constraints.  
**Use when:** Maintaining a physical variable requires closed-loop correction.

---

## `[feedforward-controller]`

**Taxon:** Physical Runtime → Anticipatory Actuation  
**Runtime signature:** Known inputs or disturbances produce control action before output error appears.  
**Implicit checklist:** Model, disturbance measurement, command mapping, calibration, and feedback interaction.  
**Description cues:** “Compensate before error happens”; “adjust based on expected load.”  
**Design levers:** Model accuracy, blending with feedback, and adaptation.  
**Boundary:** Not `[feedback-controller]`; feedforward acts from predicted effect rather than observed error.  
**Use when:** Disturbance is measurable and response delay matters.

---

## `[real-time-scheduler]`

**Taxon:** Physical Runtime → Deadline-Aware Task Dispatch  
**Runtime signature:** Tasks are dispatched according to timing guarantees, priorities, periods, and worst-case execution assumptions.  
**Implicit checklist:** Task periods, deadlines, priority, WCET, jitter, preemption, and overload policy.  
**Description cues:** “This loop must run every millisecond”; “missing the deadline is failure.”  
**Design levers:** Rate-monotonic or earliest-deadline-first scheduling, interrupt priority, and resource ceilings.  
**Boundary:** Not `[runtime-scheduler]`; real-time scheduling governs execution deadlines, not calendar starts.  
**Use when:** Embedded, control, signal, or safety systems have deadline-bound tasks.

---

## `[hard-real-time-loop]`

**Taxon:** Physical Runtime → Deadline-Critical Control Cycle  
**Runtime signature:** Every cycle must complete within a proven deadline; missing one constitutes system failure.  
**Implicit checklist:** Worst-case execution time, bounded blocking, deterministic scheduling, clock, jitter, overload handling, and proof basis.  
**Description cues:** “Never miss the deadline”; “late is unsafe”; “deterministic cycle time.”  
**Design levers:** Static allocation, interrupt discipline, memory behavior, and certification evidence.  
**Boundary:** Not “fast”; hard real-time is a guarantee about worst-case timing.  
**Use when:** Deadline violation can create hazard or invalidate the mission.

---

## `[soft-real-time-loop]`

**Taxon:** Physical Runtime → Latency-Sensitive Control Cycle  
**Runtime signature:** Cycles have a target deadline and bounded degradation when occasional misses occur.  
**Implicit checklist:** Target latency, jitter budget, miss rate, quality degradation, overload behavior, and telemetry.  
**Description cues:** “Needs to feel live”; “occasional late frames are tolerable”; “keep latency under target most of the time.”  
**Design levers:** Priorities, buffering, frame dropping, adaptive quality, and miss metrics.  
**Boundary:** Not `[hard-real-time-loop]`; occasional deadline misses do not constitute immediate system failure.  
**Use when:** Timeliness strongly affects quality but not absolute safety.

---

## `[safety-interlock]`

**Taxon:** Physical Safety → Condition-Enforced Inhibition  
**Runtime signature:** A physical or logical condition directly prevents unsafe actuation regardless of higher-level intent.  
**Implicit checklist:** Hazard, sensed condition, inhibit path, independence, reset, diagnostics, and proof test.  
**Description cues:** “Cannot move while the door is open”; “hardware condition blocks operation.”  
**Design levers:** Hardwired vs software interlock, redundancy, fail-safe state, and bypass control.  
**Boundary:** Not `[command-validator]`; an interlock blocks action at the actuation boundary and should resist upstream software failure.  
**Use when:** One condition must make unsafe action impossible.

---

## `[failsafe]`

**Taxon:** Physical Safety → Safe Failure State  
**Runtime signature:** Loss of power, signal, control, or confidence drives the system toward a predefined safer condition.  
**Implicit checklist:** Failure modes, safe state, stored energy, transition time, reset, and verification.  
**Description cues:** “On failure, stop, close, or release safely”; “default physical state is safe.”  
**Design levers:** Fail-safe vs fail-operational design, passive mechanisms, and redundancy.  
**Boundary:** Not `[graceful-degradation]`; failsafe prioritizes hazard reduction over continued function.  
**Use when:** Uncontrolled continuation is more dangerous than shutdown.

---

## `[emergency-stop]`

**Taxon:** Physical Safety → Immediate Hazardous-Motion Stop  
**Runtime signature:** A conspicuous independent control rapidly removes or inhibits hazardous energy and requires deliberate reset.  
**Implicit checklist:** Stop category, hardware path, reachability, latching, reset, restart prevention, and test.  
**Description cues:** “Big red stop”; “immediately halt machinery”; “independent emergency cutoff.”  
**Design levers:** Energy isolation, braking, reset location, and governing standards.  
**Boundary:** Not `[kill-switch]` as a general software control; emergency stop is a physical safety function.  
**Use when:** Operators need immediate intervention against hazardous motion or energy.

---

## `[watchdog-timer]`

**Taxon:** Embedded Recovery → Independent Deadline Reset  
**Runtime signature:** A timer outside the supervised control flow resets or transitions the system if not serviced on schedule.  
**Implicit checklist:** Service interval, independent clock, reset scope, boot diagnosis, and loop prevention.  
**Description cues:** “Hardware timer reboots if software hangs”; “must pet the watchdog.”  
**Design levers:** Windowed watchdog, staged reset, and fault retention.  
**Boundary:** Not `[watchdog]` broadly; this is the embedded timing mechanism.  
**Use when:** Software lockup must not persist indefinitely.

---

## `[command-expiry]`

**Taxon:** Physical Safety → Stale Command Rejection  
**Runtime signature:** Commands carry freshness bounds and are rejected when delayed, replayed, or no longer valid for current state.  
**Implicit checklist:** Timestamp or sequence, clock synchronization, TTL, replay protection, safe fallback, and audit.  
**Description cues:** “Don’t execute old movement commands”; “commands expire quickly.”  
**Design levers:** Clock tolerance, sequence windows, buffering, and retransmission.  
**Boundary:** Not `[timeout-policy]`; command expiry protects actuation semantics after transmission delay.  
**Use when:** Robots, vehicles, remote control, trading, or dynamic systems receive delayed commands.

---

## `[degraded-control-mode]`

**Taxon:** Physical Continuity → Reduced-Capability Safe Operation  
**Runtime signature:** When sensors, actuators, communications, or compute degrade, the system enters a bounded lower-performance control mode.  
**Implicit checklist:** Entry criteria, allowed functions, limits, operator indication, exit criteria, and test.  
**Description cues:** “Limp mode”; “continue safely with fewer sensors”; “reduced speed after fault.”  
**Design levers:** Fallback sensor, speed limits, alternate control law, and operator takeover.  
**Boundary:** Not `[failsafe]`; degraded mode preserves restricted operation rather than stopping.  
**Use when:** Limited continuation is safer or operationally necessary.

---

# XVI. Class XIII — AI Runtime and Semantic Mediation

These are runtime specializations for systems that interpret natural language, retrieve context, select models or tools, and act through probabilistic components. They are one domain within the larger runtime taxonomy.

---

## `[semantic-prompt-compiler]`

**Taxon:** AI Runtime → Intent-to-Operative-Specification Compiler  
**Runtime signature:** Ordinary-language intent is resolved against a governed token ontology, expanded into implied obligations, validated, and emitted as a downstream operative prompt.  
**Implicit checklist:** Raw-prompt preservation, intent frame, candidate retrieval, contrastive selection, token stacking, scope preservation, ambiguity gate, semantic diff, and provenance.  
**Description cues:** “Figure out what exact professional terms describe what I mean and treat the prompt as having them”; “turn vague descriptions into a governed executable specification.”  
**Design levers:** Ontology structure, confidence thresholds, local context, rewrite policy, and downstream format.  
**Boundary:** Not `[prompt-rewriter]`, `[intent-classifier]`, or `[semantic-search]` alone; compilation produces a typed, obligation-bearing instruction.  
**Use when:** Users can describe the desired thing but do not know its canonical high-density terms.

---

## `[intent-resolver]`

**Taxon:** AI Runtime → Operative Goal Extraction  
**Runtime signature:** The runtime identifies the requested outcome, object, user, constraints, evidence, and completion condition independently of surface wording.  
**Implicit checklist:** Goal, object, actors, inputs, outputs, constraints, exclusions, unknowns, and confidence.  
**Description cues:** “Understand what they are actually asking for”; “extract mechanics rather than keywords.”  
**Design levers:** Granularity, multi-intent handling, context use, and uncertainty.  
**Boundary:** Not `[intent-classifier]`; resolution produces a structured intent frame, not merely a category label.  
**Use when:** Routing, token inference, planning, or tool selection depends on the user’s actual objective.

---

## `[artifact-type-resolver]`

**Taxon:** AI Runtime → Described-Mechanics Classification  
**Runtime signature:** A described interaction or system is mapped to its canonical artifact type from behavior, topology, analogy, and intended use.  
**Implicit checklist:** Mechanics, demo signature, use-when criteria, negative boundaries, candidate margin, and evidence spans.  
**Description cues:** “One of those installer-like forms” → `[wizard]`; “a screen showing live system state” → `[monitoring-console]`.  
**Design levers:** Ontology quality, paraphrase examples, contrastive candidates, and local context.  
**Boundary:** Not lexical matching; the token name need not appear in the prompt.  
**Use when:** Users describe the shape or behavior of a known artifact without naming it.

---

## `[analogy-decomposer]`

**Taxon:** AI Runtime → Structural Analogy Extraction  
**Runtime signature:** An analogy is split into relevant transferable mechanics and irrelevant source-specific surface traits.  
**Implicit checklist:** Source analogy, target task, retained properties, rejected properties, and uncertainty.  
**Description cues:** “Like a Windows installer, but not Windows-looking”; “Uber for X, only the matching mechanism.”  
**Design levers:** Property selection, negative constraints, and domain transfer.  
**Boundary:** Not style transfer; analogy decomposition preserves structure without importing accidental aesthetics or domain assumptions.  
**Use when:** A prompt explains an unknown thing by comparison.

---

## `[ontology-mapper]`

**Taxon:** AI Runtime → Concept Alignment  
**Runtime signature:** A structured intent frame is mapped onto governed concepts, relationships, aliases, exclusions, and parent-child classes.  
**Implicit checklist:** Ontology version, candidate concepts, relation types, evidence, conflicts, and unmapped spans.  
**Description cues:** “Map this description to the formal vocabulary”; “align free text with our concept system.”  
**Design levers:** Embedding retrieval, graph traversal, synonyms, hierarchy, and reranking.  
**Boundary:** Not `[semantic-search]`; mapping must produce concept-level alignment and expose unresolved meaning.  
**Use when:** Downstream behavior depends on canonical concepts.

---

## `[token-stack-resolver]`

**Taxon:** AI Runtime → Cross-Layer Semantic Selection  
**Runtime signature:** Compatible tokens are selected across artifact, behavior, runtime, authority, boundary, assurance, gate, and evidence layers.  
**Implicit checklist:** Layer classification, candidate scores, compatibility, redundancy, conflict, maximum stack, and explanation.  
**Description cues:** “Infer the full set of terms that apply, not one keyword”; “artifact plus production state plus evidence.”  
**Design levers:** Layer rules, precedence, over-stacking control, and confidence.  
**Boundary:** Not a tagger; stack resolution enforces typed composition and non-overlap.  
**Use when:** One request implies several orthogonal semantic macros.

---

## `[obligation-expander]`

**Taxon:** AI Runtime → Token Checklist Materialization  
**Runtime signature:** Selected tokens are expanded into concrete requirements appropriate to the local environment and risk profile.  
**Implicit checklist:** Token definition, environment, recipient, applicable obligations, excluded obligations, assumptions, and evidence target.  
**Description cues:** “What does production-ready imply here?”; “turn `[wizard]` into actual required mechanics.”  
**Design levers:** Scope, environment qualifiers, normative sources, and implementation feasibility.  
**Boundary:** Not generic checklist generation; obligations must trace to token semantics and context.  
**Use when:** Concept selection is complete and the downstream agent needs executable requirements.

---

## `[ambiguity-gate]`

**Taxon:** AI Runtime → Material Interpretation Stop  
**Runtime signature:** Automatic execution pauses or narrows output when multiple interpretations would produce materially different artifacts, recipients, or side effects.  
**Implicit checklist:** Candidate set, materiality test, confidence margin, shared obligations, user choice, and safe fallback.  
**Description cues:** “Ask only when the alternatives change what gets built”; “don’t guess between two different products.”  
**Design levers:** Thresholds, unattended mode, intersection behavior, and choice presentation.  
**Boundary:** Not low confidence alone; ambiguity concerns divergent consequences.  
**Use when:** A branch cannot be cheaply reversed.

---

## `[confidence-gate]`

**Taxon:** AI Runtime → Evidence-Weighted Automation Threshold  
**Runtime signature:** Inferred classifications or actions are auto-applied, proposed, or withheld according to calibrated evidence and decision cost.  
**Implicit checklist:** Score source, calibration, threshold, runner-up margin, risk tier, override, and logging.  
**Description cues:** “Auto-apply only when clear”; “show candidates when confidence is middling.”  
**Design levers:** Cost-sensitive thresholds, per-layer calibration, and abstention.  
**Boundary:** Not an arbitrary model confidence number; the gate should incorporate measurable evidence and consequence.  
**Use when:** Probabilistic inference controls deterministic execution.

---

## `[prompt-router]`

**Taxon:** AI Runtime → Instruction Path Selection  
**Runtime signature:** A request is routed to the appropriate prompt template, agent, workflow, or policy package based on resolved intent.  
**Implicit checklist:** Intent frame, route table, capability match, risk, fallback, and trace.  
**Description cues:** “Send coding tasks to one agent and research to another”; “choose the right prompt program.”  
**Design levers:** Multi-route behavior, cost, latency, specialization, and fallback.  
**Boundary:** Not `[model-router]`; the destination can be an entire workflow or instruction program.  
**Use when:** Several agents or workflows have different competence boundaries.

---

## `[model-router]`

**Taxon:** AI Runtime → Model Selection  
**Runtime signature:** The runtime selects a model or model configuration according to capability, cost, latency, context length, modality, and risk.  
**Implicit checklist:** Task requirements, model registry, policy, budget, fallback, evaluation history, and trace.  
**Description cues:** “Use the cheap model for simple extraction and the stronger model for hard reasoning.”  
**Design levers:** Routing rules, cascading, ensembles, and regional availability.  
**Boundary:** Not `[prompt-router]`; model routing selects the inference engine, not the whole workflow.  
**Use when:** No single model is optimal for every task.

---

## `[retrieval-controller]`

**Taxon:** AI Runtime → Evidence Acquisition Policy  
**Runtime signature:** The runtime decides whether, where, how deeply, and with which filters to retrieve context before generation or action.  
**Implicit checklist:** Query plan, corpus authority, freshness, top-k, reranking, stop rule, provenance, and failure behavior.  
**Description cues:** “Search the manuals only when needed”; “retrieve enough evidence, not the entire corpus.”  
**Design levers:** Hybrid search, query expansion, reranking, and context budget.  
**Boundary:** Not `[semantic-search]` as a user-facing artifact; this is the runtime policy governing retrieval.  
**Use when:** RAG, codebase agents, document systems, or grounded automation must control evidence acquisition.

---

## `[tool-policy-enforcer]`

**Taxon:** AI Runtime → Tool Permission and Effect Control  
**Runtime signature:** Tool availability, argument constraints, side-effect classes, approvals, budgets, and retry rules are enforced at invocation time.  
**Implicit checklist:** Tool identity, allowed caller, schema, effect level, budget, confirmation, idempotency, and audit.  
**Description cues:** “The agent can read freely but must ask before deleting or sending”; “constrain tool arguments.”  
**Design levers:** Dynamic permissions, dry-run, per-tool policy, and cost limits.  
**Boundary:** Not a system prompt alone; enforcement must exist at the tool boundary.  
**Use when:** Probabilistic systems can trigger external actions.

---

## `[agent-supervisor]`

**Taxon:** AI Runtime → Goal-Directed Executor Oversight  
**Runtime signature:** A supervisor bounds an agent’s loop, tools, budget, progress, failure handling, and escalation while preserving inspectable state.  
**Implicit checklist:** Goal, step budget, tool policy, progress criteria, loop detection, checkpoints, escalation, and stop conditions.  
**Description cues:** “Watch the agent while it works”; “stop loops, control costs, escalate uncertainty.”  
**Design levers:** Plan approval, token/time budgets, subagents, retries, and intervention.  
**Boundary:** Not `[agent-trace-viewer]`; supervision actively controls execution.  
**Use when:** Agents are long-running, tool-using, or capable of consequential action.

---

## `[output-validator]`

**Taxon:** AI Runtime → Generated Result Contract Check  
**Runtime signature:** Generated output is checked against schema, constraints, evidence, safety policy, and downstream acceptance before release.  
**Implicit checklist:** Output contract, parser, semantic checks, citation support, repair loop, rejection, and audit.  
**Description cues:** “Don’t pass malformed or unsupported output downstream”; “validate before emitting.”  
**Design levers:** Schema repair, semantic validators, confidence, and human fallback.  
**Boundary:** Not `[citation-auditor]` alone; output validation covers the complete downstream contract.  
**Use when:** Probabilistic generation feeds deterministic systems.

---

## `[interpretation-trace]`

**Taxon:** AI Runtime Evidence → Prompt-to-Meaning Provenance  
**Runtime signature:** Prompt spans, context, candidate concepts, exclusions, selected tokens, added obligations, and final operative wording remain inspectable.  
**Implicit checklist:** Raw prompt, span evidence, candidates, scores, rejected reasons, transformations, and versions.  
**Description cues:** “Show why each token was selected”; “debug how the system interpreted the prompt.”  
**Design levers:** Trace granularity, privacy, interface, retention, and semantic diff.  
**Boundary:** Not private chain-of-thought; the trace records decision evidence and structured rationale.  
**Use when:** Interpretation must be debugged, regression-tested, or audited.

---

## `[prompt-provenance-manifest]`

**Taxon:** AI Runtime Evidence → Complete Instruction Derivation Record  
**Runtime signature:** A durable manifest records raw prompt, context sources, token-registry version, transformations, assumptions, approvals, and emitted prompt.  
**Implicit checklist:** Identifiers, versions, hashes, sources, selected tokens, semantic diff, final prompt, and execution linkage.  
**Description cues:** “Preserve exactly how this operative prompt was produced”; “audit prompt compilation.”  
**Design levers:** Retention, privacy, reproducibility, and export.  
**Boundary:** Not `[interpretation-trace]`; the manifest is the durable handoff and evidence artifact.  
**Use when:** Prompt transformation itself becomes part of the system contract.

---
# XVII. Runtime Composition Patterns

The highest leverage comes from combining non-overlapping runtime tokens.

## Reliable webhook processor

```text
Receive callbacks through [webhook-ingress].
Verify signatures and replay protection.
Persist accepted events through a durable [work-queue].
Use an [inbox-deduplicator] for at-least-once delivery.
Apply a bounded [retry-policy].
Move exhausted failures to a [dead-letter-queue].
Propagate [correlation-context].
Emit [structured-logging] and operational metrics.
```

## Long-running batch processor

```text
Run as a [batch-runtime] on a bounded input manifest.
Use a [worker-pool] under a [concurrency-limiter].
Apply [checkpoint] state at deterministic boundaries.
Propagate a [deadline-budget].
Use [retry-policy] only for classified transient failures.
Preserve failed items in an [exception-queue] or [dead-letter-queue].
Return a run manifest with counts, failures, retries, checkpoints, and outputs.
```

## Distributed business transaction

```text
Coordinate the operation as a [saga].
Make every step idempotent.
Use [transactional-outbox] for state-to-message publication.
Apply [compensating-action] in reverse dependency order.
Persist process progress in a [workflow-runtime].
Expose an [audit-journal] and [correlation-context].
Route irreconcilable states to an [exception-queue].
```

## Production AI agent

```text
Assemble bounded evidence through a [context-assembler] and [retrieval-controller].
Run the goal through an [agent-supervisor].
Enforce tools through a [tool-policy-enforcer] and [least-privilege-session].
Validate every consequential command with a [command-validator].
Require an [approval-gate] for high-impact side effects.
Record an [interpretation-trace], [provenance-trace], and [audit-journal].
Bound loops with budgets, deadlines, and explicit stop conditions.
```

## Physical control system

```text
Admit measurements through [sensor-ingestion].
Estimate state through [sensor-fusion].
Control the target with a [feedback-controller].
Dispatch under a [real-time-scheduler].
Reject stale commands through [command-expiry].
Enforce hazards through a [safety-interlock].
Enter [degraded-control-mode] or [failsafe] on defined faults.
Maintain an independent [watchdog-timer] and [emergency-stop].
```

## Offline field application

```text
Run as an [offline-first-runtime].
Store local [durable-state] and an [append-only-log].
Use a [reconciliation-loop] when connectivity returns.
Apply explicit conflict resolution and tombstone semantics.
Expose sync status and unresolved conflicts.
Preserve a [provenance-trace] for merged records.
```

## Semantic prompt compiler

```text
Receive the raw request through an [entrypoint].
Build a token-neutral frame with an [intent-resolver].
Decompose structural comparisons with an [analogy-decomposer].
Retrieve governed candidates through an [ontology-mapper].
Select compatible concepts with a [token-stack-resolver].
Materialize hidden requirements through an [obligation-expander].
Apply a [confidence-gate] and [ambiguity-gate].
Emit the final instruction through a [semantic-prompt-compiler].
Preserve an [interpretation-trace] and [prompt-provenance-manifest].
Validate behavior through a prompt regression suite and golden cases.
```

---

# XVIII. Runtime Prompt Grammar

```text
ARTIFACT
Build a [specific artifact token] for [domain, user, and intended outcome].

RUNTIME TOPOLOGY
Run it as [request-response / event-driven / stream / batch / workflow / control-loop].

ACTIVATION
Start work through [entrypoint / event-trigger / runtime-scheduler / watcher / webhook-ingress].
Apply [admission-controller / preflight-check] before execution.

CONTEXT
Assemble [identity, configuration, references, history, constraints] through [context-assembler].
Resolve [configuration / secrets / capabilities / tenant scope] explicitly.

COORDINATION
Route with [runtime-router / dispatcher / event-bus / work-queue].
Coordinate with [orchestrator / workflow-runtime / saga / supervisor / approval-gate].

STATE
Persist [ephemeral / session / durable / event-sourced] state.
Name transaction, idempotency, checkpoint, and reconciliation semantics.

TIME AND RESOURCES
Set deadlines, timeouts, concurrency, rate, backpressure, quota, and drain behavior.

SIDE EFFECTS
Cross external boundaries through [gateway / tool-broker / side-effect-boundary].
Validate, authorize, preview, and audit consequential actions.

FAILURE
Name retryable failures, terminal failures, containment, fallback, compensation, rollback, and failover.

POLICY
Enforce identity, authorization, isolation, consent, retention, and human authority at runtime boundaries.

EVIDENCE
Expose correlation, logs, metrics, traces, provenance, audit, replay, and current-state inspection.

AUTHORITY AND TARGET STATE
Treat [source] as [authority token].
Deliver [boundary-state token].
Return [acceptance-manifest / execution-manifest / provenance manifest].
```

---

# XIX. Runtime Execution Manifest

`[execution-manifest]` is the recommended companion artifact for nontrivial runtime work.

## Definition

| Runtime obligation | Source token | Implementation location | Test or evidence | Failure behavior | Residual gap |
|---|---|---|---|---|---|

For stateful or distributed systems, add:

| State authority | Transition | Trigger | Side effect | Idempotency rule | Recovery path |
|---|---|---|---|---|---|

For AI-mediated execution, add:

| Prompt span | Inferred concept | Candidate alternatives | Selection evidence | Added obligations | Final operative wording |
|---|---|---|---|---|---|

## Prompt shape

> “Return an execution manifest mapping every inferred runtime obligation to code, configuration, tests, telemetry, failure behavior, and residual external dependency.”

---

# XX. Diagnostic Questions

Before choosing runtime tokens, answer:

1. **What starts execution?**
2. **Does the initiator wait, or is execution temporally decoupled?**
3. **What context must exist at the start, and which source is authoritative?**
4. **Where can work branch, wait, retry, or require human authority?**
5. **What state must survive a request, process restart, deployment, or disconnection?**
6. **What consistency invariant cannot be violated?**
7. **Which external actions are reversible, compensatable, or irreversible?**
8. **What are the deadline, concurrency, rate, and cost limits?**
9. **Which failures are transient, terminal, hazardous, or ambiguous?**
10. **What must continue during partial failure?**
11. **What evidence is required to reconstruct one execution?**
12. **Who can pause, override, approve, escalate, or stop the runtime?**
13. **What happens to in-flight work during shutdown or upgrade?**
14. **Which token describes the mechanism, and which token merely describes the interface around it?**

When unknown:

> “Infer conventional runtime semantics from the selected pattern, state all assumptions, and do not silently claim guarantees the chosen infrastructure cannot provide.”

---

# XXI. Failure Modes

## 1. Runtime token used as decoration

“Use a queue” can produce an in-memory list with no acknowledgement, retry, lease, or recovery semantics.

Fix:

> “Use a durable `[work-queue]` with visibility timeout, idempotent jobs, bounded retries, dead-letter handling, and queue-depth telemetry.”

## 2. Retry without idempotency

Blind retries duplicate payments, messages, records, and physical actions.

Fix:

> “Classify retryable errors, propagate an idempotency key, cap attempts within the deadline, and define terminal disposition.”

## 3. Async without ownership

Work is launched and forgotten; failures disappear.

Fix:

> “Every asynchronous execution has an owner, identity, durable status, terminal state, and observable failure path.”

## 4. State without authority

Two stores silently become competing truths.

Fix:

> “Name the authoritative state, derived views, synchronization direction, conflict policy, and rebuild path.”

## 5. Event-driven without delivery semantics

The implementation never defines duplicates, ordering, retention, or replay.

Fix:

> “State whether delivery is at-most-once or at-least-once, define ordering scope, and implement deduplication and replay behavior.”

## 6. Distributed transaction fantasy

The prompt requests atomic behavior across systems that cannot share one transaction.

Fix:

> “Use a `[saga]` with explicit compensations, irreversible-step policy, idempotency, and exception handling.”

## 7. Human-in-the-loop theater

A confirmation button is added, but the reviewer lacks context, authority, edit controls, or accountability.

Fix:

> “Use an `[approval-gate]` with decision packet, named authority, edit/reject/escalate paths, timeout, and audit.”

## 8. Observability without correlation

Logs exist but one execution cannot be reconstructed.

Fix:

> “Propagate `[correlation-context]` through logs, messages, tools, workflows, callbacks, and external actions.”

## 9. Safety only in the planner

A model or controller decides an action is safe, but no independent gate exists at effect time.

Fix:

> “Enforce a `[command-validator]`, `[actuation-gate]`, and independent `[safety-interlock]` at the side-effect boundary.”

## 10. Exactly-once claim laundering

The system claims exactly-once execution although infrastructure only provides at-least-once delivery.

Fix:

> “State delivery honestly. Achieve effectively-once domain effects through idempotency, atomic receipt/effect recording, and reconciliation.”

## 11. Over-stacking runtime patterns

Every fashionable pattern is included, creating duplicate ownership and conflicting semantics.

Fix:

Choose one principal topology, one state authority, one coordination model, and only the controls justified by actual failure modes.

## 12. Runtime hidden behind a UI token

A `[workflow-builder]` is built, but no durable workflow execution exists.

Fix:

> “Separate the design artifact from the `[workflow-runtime]` that persists instances, timers, signals, retries, versions, and history.”

---

# XXII. Upgrade Map

```text
run it later
→ admit it through a durable [work-queue] with ownership, retries, and terminal state

whenever this changes
→ use a [watcher] or [event-trigger] with deduplication and missed-event recovery

keep checking
→ use a [poller] with cursor, rate-limit handling, backoff, and checkpoint

do several things at once
→ [fan-out] through a bounded [worker-pool], then [fan-in] under explicit partial-failure policy

don’t overload the API
→ combine [concurrency-limiter], [rate-limiter], and [backpressure-controller] according to the provider contract

remember where it was
→ use [session-state], [durable-state], or [checkpoint] according to required lifetime

keep systems in sync
→ define authority and use a [reconciliation-loop] with conflict and drift policy

update the DB and send an event
→ use a [transactional-outbox]

make the distributed operation atomic
→ use a [saga] with compensating actions; do not claim global ACID semantics

retry if it fails
→ use a classified, idempotent, deadline-bounded [retry-policy]

use a backup when it breaks
→ choose [fallback] for alternate results or [failover] for alternate service ownership

let a person check it
→ use an [approval-gate] or [exception-queue] with authority, context, and audit

let a person take control
→ use [operator-override] with state reconciliation and return-to-automation procedure

make it observable
→ propagate [correlation-context] and emit logs, metrics, traces, provenance, and health signals

run untrusted code safely
→ use an [execution-sandbox] with filesystem, network, process, time, and resource boundaries

control a physical device
→ combine [command-validator], [command-expiry], [actuation-gate], [safety-interlock], and [failsafe]

infer the exact prompt terms automatically
→ use a [semantic-prompt-compiler] with [intent-resolver], [ontology-mapper], [token-stack-resolver], [obligation-expander], [ambiguity-gate], and [interpretation-trace]
```

---

# XXIII. Compact Secondary Runtime Registry

These tokens are valid extensions of the taxonomy. They are listed compactly because their full entries follow directly from the detailed parent patterns above.

## Coordination and membership

`[leader-election]` — Selects one active coordinator among peers, with term identity, fencing, failure detection, and reelection.  
`[barrier]` — Prevents participants from advancing until all required parties reach the same synchronization point.  
`[rendezvous]` — Matches two or more independently arriving participants or messages before continuation.  
`[consensus-group]` — Replicates a decision or log across members under a named quorum and failure model.  
`[membership-service]` — Maintains current participant identity, health, join, leave, and suspicion state.  
`[handoff-controller]` — Transfers active ownership while preserving state, authority, acknowledgement, and rollback path.

## Routing and placement

`[service-discovery]` — Resolves a logical service identity to currently healthy network endpoints.  
`[shard-router]` — Maps keys to storage or execution partitions with rebalance and migration semantics.  
`[affinity-router]` — Preserves placement near prior state, locality, hardware, or session identity.  
`[geofence-router]` — Routes or denies work according to physical or jurisdictional location.  
`[cost-aware-router]` — Selects a path using explicit budget, latency, and quality tradeoffs.  
`[load-shedder]` — Rejects or degrades lower-priority work when capacity is exhausted.

## State and storage

`[write-ahead-log]` — Records intended changes durably before applying them so recovery can replay or undo incomplete work.  
`[memoizer]` — Caches pure function results by complete input identity.  
`[write-through-cache]` — Writes cache and authority synchronously under one update contract.  
`[write-behind-cache]` — Accepts writes into cache first and flushes to authority asynchronously with durability and replay requirements.  
`[conflict-resolver]` — Selects, merges, or escalates competing state versions according to explicit causal and domain rules.  
`[tombstone]` — Represents deletion as durable state so replicas do not resurrect removed records.  
`[idempotency-key]` — Gives repeated commands one stable identity so the same domain effect is returned rather than repeated.

## Time and work control

`[priority-scheduler]` — Selects the next waiting task by priority, fairness, deadlines, and starvation prevention.  
`[capacity-pool]` — Represents consumable runtime capacity with reservation, release, exhaustion, and measurement semantics.  
`[retry-budget]` — Caps aggregate retry work so recovery attempts cannot become the outage.  
`[grace-period]` — Provides a bounded interval for completion, renewal, cleanup, or safe transition before enforcement.  
`[coalescer]` — Combines equivalent pending work into one execution while preserving all interested callers.  
`[windowing]` — Groups stream records by event time, processing time, count, or session boundaries.

## Failure and recovery

`[poison-message-handler]` — Detects repeatedly failing inputs, isolates them, and prevents infinite redelivery.  
`[checkpoint-restart]` — Restores execution from the latest valid checkpoint under version and compatibility checks.  
`[self-healing-loop]` — Detects a known unhealthy condition and applies bounded automatic remediation with escalation.  
`[hedged-request]` — Starts a duplicate request after a delay and accepts the first valid response while cancelling the rest.  
`[brownout-mode]` — Temporarily disables optional expensive features under load while preserving core service.  
`[disaster-failover]` — Transfers ownership to alternate infrastructure under explicit recovery objectives and data-loss bounds.

## Runtime evidence

`[synthetic-probe]` — Runs controlled test transactions against the live system to verify complete user or machine paths.  
`[anomaly-detector]` — Identifies runtime behavior outside learned or specified normal bounds and emits evidence with confidence.  
`[event-journal]` — Preserves ordered domain events for inspection without necessarily making them the state authority.  
`[tamper-evident-log]` — Chains or signs records so later modification is detectable.  
`[side-effect-ledger]` — Records every external effect, idempotency identity, target, result, and compensating status.  
`[semantic-diff]` — Shows meaning-bearing changes between two configurations, prompts, policies, or execution plans.

## Policy and authority

`[data-classification-gate]` — Applies handling rules according to the sensitivity class of data crossing a runtime boundary.  
`[dual-control]` — Requires two independent control paths or authorities for one consequential operation.  
`[separation-of-duties]` — Prevents one role from initiating, approving, and reconciling the same action.  
`[egress-filter]` — Inspects and blocks prohibited outbound data while preserving evidence of the decision.  
`[purpose-limiter]` — Restricts data or capability use to the purpose under which it was collected or granted.  
`[policy-obligation]` — Attaches required runtime actions such as logging, redaction, notification, or human review to an allow decision.

## Physical and edge runtime

`[actuator-gateway]` — Normalizes, validates, sequences, and audits commands sent to physical actuators.  
`[telemetry-loop]` — Samples device state and transmits bounded operational evidence with buffering and loss semantics.  
`[edge-controller]` — Executes local decisions near devices while synchronizing policy, state, and evidence with a central system.  
`[safe-state-estimator]` — Determines whether current physical state is sufficiently known to permit actuation.  
`[command-sequencer]` — Enforces legal ordering, spacing, and acknowledgement of physical commands.  
`[fault-latch]` — Preserves a detected hazard state until an authorized and verified reset occurs.

## AI runtime

`[agent-loop]` — Repeats observe, plan, act, and evaluate under explicit budgets and stop conditions.  
`[planner-executor]` — Separates plan generation from controlled step execution and replanning.  
`[agent-memory-manager]` — Selects, stores, expires, retrieves, and scopes agent memory under provenance and privacy rules.  
`[candidate-lattice]` — Represents selected, rejected, nested, and competing semantic concepts rather than one flat ranking.  
`[prompt-firewall]` — Separates trusted instructions from untrusted content and blocks instruction injection across context boundaries.  
`[model-cascade]` — Escalates from cheaper or narrower models to stronger ones only when evidence or evaluation requires it.  
`[repair-loop]` — Revalidates and revises generated output until acceptance, budget exhaustion, or escalation.  
`[abstention-path]` — Emits a bounded non-answer or human handoff when evidence does not support safe completion.

---

# XXIV. Highest-Leverage Runtime Tokens

## Topology

`[event-driven-runtime]`, `[stream-processing-runtime]`, `[pipeline-runtime]`, `[DAG-runtime]`, `[state-machine-runtime]`, `[workflow-runtime]`, `[reactive-control-loop]`

## Activation and context

`[webhook-ingress]`, `[admission-controller]`, `[preflight-check]`, `[context-assembler]`, `[configuration-resolver]`, `[secret-broker]`, `[context-firewall]`

## Routing and coordination

`[content-based-router]`, `[policy-router]`, `[work-queue]`, `[fan-out]`, `[fan-in]`, `[orchestrator]`, `[saga]`, `[approval-gate]`, `[exception-queue]`

## State and consistency

`[durable-state]`, `[event-sourced-state]`, `[checkpoint]`, `[ACID-transaction]`, `[transactional-outbox]`, `[inbox-deduplicator]`, `[reconciliation-loop]`

## Time and capacity

`[deadline-budget]`, `[timeout-policy]`, `[lease]`, `[worker-pool]`, `[concurrency-limiter]`, `[rate-limiter]`, `[backpressure-controller]`, `[quiescence-gate]`

## Effects and resilience

`[side-effect-boundary]`, `[command-validator]`, `[dry-run]`, `[actuation-gate]`, `[retry-policy]`, `[circuit-breaker]`, `[bulkhead]`, `[graceful-degradation]`, `[dead-letter-queue]`, `[compensating-action]`, `[failover]`, `[kill-switch]`

## Evidence and governance

`[correlation-context]`, `[distributed-tracing]`, `[audit-journal]`, `[provenance-trace]`, `[deterministic-replay]`, `[shadow-mode]`, `[policy-enforcement-point]`, `[least-privilege-session]`, `[execution-sandbox]`, `[four-eyes-control]`

## AI runtime

`[semantic-prompt-compiler]`, `[intent-resolver]`, `[artifact-type-resolver]`, `[analogy-decomposer]`, `[ontology-mapper]`, `[token-stack-resolver]`, `[obligation-expander]`, `[ambiguity-gate]`, `[tool-policy-enforcer]`, `[agent-supervisor]`, `[interpretation-trace]`

---

# XXV. Discovery Rule

To discover new runtime tokens in any domain, look for language used where work changes execution mode.

Search for:

- `___ runtime pattern`
- `___ execution model`
- `___ control loop`
- `___ coordination pattern`
- `___ failure mode`
- `___ retry semantics`
- `___ delivery guarantee`
- `___ consistency model`
- `___ scheduling policy`
- `___ admission control`
- `___ safety interlock`
- `___ reconciliation`
- `___ supervision strategy`
- `___ transaction pattern`
- `___ failover`
- `___ audit trail`
- `___ human approval`
- `___ side-effect boundary`

The strongest runtime tokens appear at these transitions:

```text
idle → active
external input → admitted work
request → context
context → decision
decision → command
command → side effect
one step → next step
parallel branches → combined result
memory → durable state
desired state → actual state
healthy → degraded
failure → retry
failure → compensation
automation → human authority
software command → physical actuation
raw prompt → operative specification
execution → traceable evidence
active work → quiescent stop
```

A candidate token is strong when a profession or engineering discipline has already accumulated a conventional answer to:

> **What must happen here so execution remains correct when timing, concurrency, uncertainty, failure, or responsibility changes?**

---

# XXVI. Final Rule

Artifact tokens specify topology visible to a user.

Behavior tokens specify the capability inside the artifact.

Runtime tokens specify how work actually moves while the system is alive.

Authority tokens specify what governs interpretation.

Boundary-state tokens specify the accepted terminal condition.

Gate tokens control whether execution may cross a consequential boundary.

Evidence tokens prove what happened.

The complete semantic control surface is therefore:

```text
WHAT EXISTS
+ WHAT IT DOES
+ WHAT STARTS IT
+ WHAT IT KNOWS
+ HOW WORK MOVES
+ WHAT IT REMEMBERS
+ HOW IT CHANGES THE OUTSIDE WORLD
+ HOW IT FAILS AND RECOVERS
+ WHO CAN OVERRIDE IT
+ WHAT EVIDENCE IT LEAVES
+ WHAT GOVERNS IT
+ WHAT ACCEPTED STATE IT MUST REACH
```

That is the missing runtime domain.

It is not exclusive to AI systems. AI agents are one class of runtime participant among services, workers, operators, devices, controllers, pipelines, institutions, and physical machinery.

The guide is written for AI agents because those agents need the canonical names. The systems named by those tokens can belong to any domain.
