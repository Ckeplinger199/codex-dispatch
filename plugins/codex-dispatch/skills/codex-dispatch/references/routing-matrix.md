# Routing matrix

## Decision table

| Signal | Direct | Pit crew | Builder + QA | Control plane | Multi-lane |
| --- | --- | --- | --- | --- | --- |
| Value | low | low | medium | high | low-medium |
| Ambiguity | low | low | low-medium | high | any |
| Scope | tiny | small | medium | large or tightly coupled | 3+ independent lanes |
| Risk | low | low | low-medium | high | bounded per lane |
| Typical writes | none or one obvious edit | one isolated surface | a few established surfaces | cross-system or policy-bearing | non-overlapping owned surfaces |
| Verification | readback | targeted | independent targeted | independent end-to-end | per-node plus integrated |
| Critical-path owner | selected primary | selected primary | selected primary | selected primary | selected primary |
| Default workers | none | applicable policy | applicable policy | bounded support under policy | capacity-sized policy workers |

## Tie-break rules

1. Keep the user-selected model as primary and critical-path owner.
2. Route high-value, high-risk, high-ambiguity, external, or tightly coupled
   large work to the control plane before considering parallelism.
3. Choose the cheapest support route that can satisfy the outcome and its
   evidence bar.
4. Raise the route for value, ambiguity, or consequence, not raw line count.
5. Lower the route when dispatch would repeat obvious work.
6. Use parallelism only for independent questions or write scopes.
7. Prefer one strong mission card over several vague workers.
8. Do not delegate an approval, external side effect, irreversible action,
   architectural decision, critical-path implementation, or final acceptance.

## Agent budget defaults

- Tiny: zero workers.
- Small: one worker.
- Medium: two workers, normally builder then QA.
- Large and tightly coupled: selected primary owns the critical path; add only
  bounded support.
- Three or more independent lanes: start with two to four ready support lanes.
- Review: zero by default; one when a named material risk warrants it.
- Retries: one focused revision after the initial attempt. Escalate or re-plan
  after a second materially similar failure.

These are coordination budgets, not quality caps.

## Selected-primary invariant

- The selected model remains the main model regardless of whether it is Sol,
  Terra, Luna, or another supported model.
- Dispatch never infers that a named worker is better than the user's selection.
- A support worker may research, perform a mechanical edit, run routine
  verification, or review a named risk.
- High-value implementation stays with the selected primary unless the user
  explicitly delegates it.
- Worker evidence informs acceptance; it never becomes acceptance by itself.
- If the runtime hides or inherits child model selection, report that
  uncertainty and do not claim a cheaper worker was enforced.

## Escalation triggers

A worker stops and returns evidence when any of these appears:

- requirements allow materially different user-visible outcomes;
- the needed write scope exceeds the assignment;
- authorization, secrets, money, deletion, deployment, or an external action is
  involved;
- source evidence conflicts with tests or local assumptions;
- architecture, schema, API contract, security posture, or migration behavior
  must be chosen;
- the same validation failure survives one focused correction;
- the worker cannot name a binary completion observable.

Escalation packet: observation, evidence pointer, decision required, safe
options, recommendation, and work preserved.

## Verification ownership

- Builder: fast feedback needed to create a credible candidate.
- QA: routine test suites, browser or CLI scenarios, logs, screenshots, and
  artifact capture.
- Reviewer: a specifically named risk lens, read-only.
- Primary: acceptance criteria, source or diff integration, authorization, and
  final decision.

The primary may inspect one small final signal when that is cheaper than a
dispatch, but must not repeat QA.

## Cost anti-patterns

- Spawning a worker for a one-command read.
- Asking multiple agents the same broad question without a high-risk reason.
- Sending full conversation history instead of pointers and constraints.
- Giving a low-reasoning worker an ambiguous task and paying for repeated
  failures.
- Having the primary rerun tests already evidenced by QA.
- Creating separate tasks for disposable work.
- Adding reviewers without naming the risk they own.
- Treating maximum concurrency as maximum throughput.
