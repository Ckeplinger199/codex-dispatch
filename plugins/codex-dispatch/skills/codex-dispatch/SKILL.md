---
name: codex-dispatch
description: Task-aware routing and orchestration for Codex that preserves result quality while reducing expensive-model work. Use when executing tasks under a token budget; choosing between direct work, low-reasoning workers, Tag Team, parallel lanes, or durable orchestration; delegating chores, discovery, implementation, tests, QA, or review; auditing wasteful agent usage; or when the user invokes $codex-dispatch, asks to save tokens, wants the selected model to coordinate instead of run routine tests, requests task-aware routing, or asks to combine tag-team, multi-thread, orchestration, or Code Red behavior.
---

# Codex Dispatch

Keep the user-selected model in the driver's seat. Delegate bounded support work
when it reduces total cost without transferring the critical path to a less
capable or differently selected model.

## Non-negotiable contract

- The model selected by the user is the primary for the entire task. It owns
  task understanding, critical-path reasoning and implementation, integration,
  authorization, and final acceptance.
- Never replace, downgrade, or route the main deliverable away from the selected
  primary automatically. A different model may own only a bounded support lane
  unless the user explicitly requests another topology.
- High-value work stays with the selected primary even when it is mechanically
  small. Treat user importance and cost of error as stronger signals than file
  count.
- Preserve the requested outcome. Token efficiency never excuses missing work,
  weak verification, or a partial handoff.
- Optimize total task cost, including dispatch and coordination. Complete a tiny
  task directly when delegation would cost more.
- Keep routine test execution off the selected primary when an allowed worker is
  available. The primary may inspect a compact receipt or one negligible final
  signal; it must not repeat the test suite.
- Give every writer one explicit write scope. Give analysis-only workers
  read-only instructions. Workers never spawn workers.
- Delegate a decision only when its ambiguity fits the worker. A worker must
  stop and escalate when assumptions, scope, permissions, architecture, or
  product behavior become material.
- Require evidence-triggered escalation. Never raise model strength merely
  because a worker is slow.
- Keep external side effects, irreversible actions, secrets, user
  communication, and final acceptance with the primary agent.
- Honor the nearest applicable routing policy. Treat Luna/Terra worker
  suggestions as fallbacks, not overrides of workspace or user rules.
- Do not create separate Codex tasks unless the user explicitly asks for them.

## Route before acting

Classify the task on six axes:

1. **Value:** How important is the outcome to the user, and what is the cost of
   a subtly worse result?
2. **Ambiguity:** Are requirements and the correct approach already clear?
3. **Scope:** Is this one command/file, a few established edits, or a
   cross-system change?
4. **Risk:** Could failure lose data, affect users, change security, or create
   an external consequence?
5. **Parallelism:** Are there genuinely independent lanes with distinct outputs?
6. **Verification:** Is a readback enough, or is independent runtime or QA
   evidence needed?

Treat work as high-value when the user labels it important or critical, the
result is a core deliverable, a quality loss would be costly, it changes
architecture or product behavior, or it involves production, security, money,
legal consequences, private data, or external commitments.

Use `scripts/route_task.py` when the route is not obvious. Read
`references/routing-matrix.md` for exact thresholds and escalation rules.

## Default routes

| Route | Use | Execution |
| --- | --- | --- |
| Direct | Tiny, clear, low-value, low-risk work where dispatch is net waste | Selected primary acts and performs only the smallest readback |
| Pit crew | Bounded low-value search, chores, formatting, fixtures, or isolated fixes | One worker chosen by applicable policy; fallback Luna low |
| Builder | Medium-value implementation in established patterns with no independent QA requirement | Selected primary directs and integrates; one bounded worker chosen by policy |
| Builder + QA | Medium-value implementation requiring independent verification | Selected primary directs and integrates; bounded builder and QA workers |
| Control plane | High-value, ambiguous, architectural, risky, external, or tightly coupled large work | Selected primary owns reasoning and critical-path implementation; workers provide bounded support or QA |
| Multi-lane | Three or more genuinely independent non-high-value lanes | Selected primary owns the graph and integration; policy-compliant workers own non-critical lanes |

Select workers from explicit user instructions first, then the nearest
applicable routing policy. Only when neither exists, prefer Luna low for bounded
discovery, chores, and QA and Terra low for routine implementation. When
explicit routing is supported, use `fork_turns: "none"`. If routing is
unavailable, disclose inheritance and shrink delegation instead of claiming
savings that were not enforced.

## Dispatch compactly

Send a mission card, not the conversation. Include only goal, owned scope, known
facts, constraints, output, verification, and stop conditions. Require a receipt
containing conclusion, changed files, commands with results, evidence pointers,
blockers, and confidence. Read `references/packets.md` for the templates.

Continue useful primary work while workers run. Reuse an existing worker for the
same lane. Do not spawn duplicate scouts, speculative reviewers, or agents whose
expected value is lower than their coordination cost.

## Separate implementation from verification

- The builder may run fast local checks needed to create a credible candidate.
- A distinct policy-compliant QA worker owns routine target tests, browser or
  CLI scenarios, and evidence capture when independent verification is
  warranted. Use Luna low only as the fallback.
- The primary reads the receipt and source/diff necessary for acceptance. It
  does not rerun the same checks.
- Add an independent reviewer only for a specific correctness, security,
  migration, API, or maintainability risk. Never add review as ceremony or let
  it replace the selected primary's judgment.
- After two materially similar failures, stop retrying. Escalate the ambiguity,
  change the approach, or return the blocker.

## Explicit modes

Read `references/modes.md` only when the user names a mode or the task needs
multi-lane or durable execution.

- **Cruise:** Apply the default router and cheapest-capable rule.
- **Pit crew:** Force one bounded policy-compliant worker; use Luna low only as
  fallback.
- **Tag Team:** Preserve the exact two-subagent Sol planner/reviewer and Terra
  implementer/verifier contract. The selected primary remains coordinator and
  final decision-maker.
- **Multi-lane:** Use the smallest dependency-aware parallel topology; separate
  tasks remain explicit-only.
- **Code Red / Full send:** Explicit-only. Maximize verified progress, not agent
  count, while keeping cheap workers on bounded motion.

User-specified models, agent counts, modes, budgets, and reasoning efforts
override these defaults.

## Finish

Finish only after the requested outcome exists on the intended surface, worker
evidence has been read back, every active lane is accounted for, and uncertainty
is stated. Report the result and strongest receipt; do not narrate the
orchestration unless asked.
