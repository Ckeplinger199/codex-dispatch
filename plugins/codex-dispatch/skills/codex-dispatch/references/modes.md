# Codex Dispatch modes

## Cruise

Default task-aware mode. Classify the work and choose the cheapest capable
route. Do not announce every classification unless the user asks; state only
meaningful delegation or escalation.

## Pit crew

Use one worker selected by explicit user instruction or the nearest applicable
policy for a bounded chore, search, isolated fix, fixture, formatting pass, or
test run. If neither exists, use `gpt-5.6-luna` at `low` with
`fork_turns: "none"`. The selected primary owns the mission card and acceptance.

## Tag Team compatibility

Use only when the user invokes Tag Team or specifically wants a plan and
implementation pair.

Spawn exactly two subagents:

1. Terra implementer and verifier: `gpt-5.6-terra`, `high`,
   `fork_turns: "none"`. It waits for the plan, then edits and runs the required
   checks.
2. Sol planner and reviewer: `gpt-5.6-sol`, `high`, `fork_turns: "none"`. It is
   read-only, sends one compact plan, reviews the evidence, and never executes
   the tests.

The selected primary coordinates, handles approvals and integration, and
remains the final decision-maker. Do not add scouts, replacement agents, or a
third reviewer. A wait timeout is not failure while the counterpart remains
active.

## Multi-lane

Use for three or more independent lanes, material parallel research, or work
requiring durable dependencies and recovery.

- Keep the current task as coordinator.
- Keep the user-selected model as the critical-path owner.
- Use same-task subagents for bounded lanes.
- Create separate Codex tasks only when the user explicitly requests them.
- Assign one writer per file or tightly coupled surface.
- Start with two to four ready lanes; refill only when results justify more.
- Encode dependencies and verifier gates in a ledger or graph only when
  interruption or recovery value exceeds setup cost.
- Integrate shared contracts before implementation, then tests and docs.

## Code Red / Full send

Explicit-only. Apply every useful acceleration lever while preserving the Codex
Dispatch cost model.

- The selected primary owns critical-path reasoning, implementation, and
  integration.
- Explicit user and applicable workspace routing policies select support
  workers.
- Without another policy, Luna-low is the fallback for discovery, repetitive
  operations, and QA; Terra-low is the fallback for routine bounded
  implementation and focused review.
- Increase reasoning effort only after a concrete escalation trigger.
- Maximize verified progress per coordination unit, not concurrency or token
  spend.
- Maintain a live queue for substantial work and stop duplicated or stale lanes.

Code Red increases urgency, never authorization.
