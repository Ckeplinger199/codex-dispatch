# Codex Dispatch

Task-aware routing for Codex that keeps the user-selected model on the critical
path and delegates only bounded support work.

Codex Dispatch classifies work by value, ambiguity, scope, risk, parallelism,
and verification needs. It then selects the smallest capable topology:

- **Direct** for tiny, obvious work
- **Pit crew** for one bounded support lane
- **Builder** for routine implementation under primary oversight
- **Builder + QA** when independent verification is warranted
- **Control plane** for high-value, risky, ambiguous, external, architectural,
  or tightly coupled work
- **Multi-lane** for three or more genuinely independent lanes

The invariant is simple: the model the user selected remains the primary,
critical-path owner. Workers provide evidence and support; they do not silently
replace the selected model or make final acceptance decisions.

## Install

Add this repository as a Codex marketplace:

```bash
codex plugin marketplace add Ckeplinger199/codex-dispatch
```

Then install the plugin:

```bash
codex plugin add codex-dispatch@codex-dispatch
```

Start a fresh Codex task after installation so the session hook can inject the
routing contract.

## Use

Invoke the skill explicitly:

```text
$codex-dispatch implement this change and verify it
```

Or ask Codex to choose a route:

```text
Use Codex Dispatch to execute this with deliberate token discipline.
```

You can also inspect the deterministic recommendation directly:

```bash
python3 plugins/codex-dispatch/skills/codex-dispatch/scripts/route_task.py \
  --kind change \
  --scope medium \
  --value medium \
  --ambiguity low \
  --risk low \
  --lanes 1 \
  --verification targeted \
  --json
```

## Design

The plugin has two cooperating parts:

1. A `SessionStart` hook injects a compact routing contract.
2. The `codex-dispatch` skill supplies the full decision matrix, modes, mission
   cards, escalation rules, and deterministic router.

Workspace instructions and explicit user requests take precedence over fallback
worker suggestions. External actions, authorization, secrets, architecture,
critical-path work, integration, and final acceptance stay with the primary.

## Test

```bash
python3 -m unittest discover -s plugins/codex-dispatch/tests -v
python3 scripts/validate_public_package.py
```

The test suite covers route precedence, selected-primary invariants, worker
budgets, QA selection, session-hook output, and invalid-input handling.

## Repository layout

```text
.agents/plugins/marketplace.json       Marketplace metadata
plugins/codex-dispatch/                Installable Codex plugin
  .codex-plugin/plugin.json            Plugin manifest
  hooks.json                           Session hook registration
  scripts/session_start.py             Compact context injection
  skills/codex-dispatch/               Routing skill and CLI
scripts/validate_public_package.py     Public-package safety checks
```

## License

[MIT](LICENSE)
