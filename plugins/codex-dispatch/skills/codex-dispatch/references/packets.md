# Compact packets

## Mission card

```text
Goal: <one bounded outcome>
Role/model: <route and enforced model>
Owned scope: <exact files, systems, or evidence>
Read scope: <only if broader than writes>
Known facts: <minimum needed to start>
Constraints: <permissions, unrelated work, do-not-touch>
Output: <patch, answer, artifact, or receipt>
Verification: <exact observable and command or surface>
Stop/escalate when: <ambiguity, scope, failure, or authority boundary>
```

Always tell a writer that the workspace may contain other people's edits and it
must preserve them. Tell every worker not to spawn agents.

## Worker receipt

```text
Result: DONE | BLOCKED | NEEDS_DECISION
Conclusion: <one paragraph>
Changed: <paths or none>
Checks: <command or surface -> pass or fail>
Evidence: <paths, IDs, hashes, screenshots, or exact coordinates>
Blockers: <none or precise blocker>
Confidence: high | medium | low
```

## QA packet

```text
Candidate: <changed paths and diff pointer>
Acceptance criteria: <binary criteria>
Scenarios: <smallest faithful test set>
Surface: <CLI, browser, app, API, file, or live system>
Artifacts: <where evidence must be stored>
Prohibited: do not repair the candidate; report failures
```

## Escalation packet

```text
Observation: <what made the original lane invalid>
Evidence: <pointer>
Decision required: <one concrete question>
Safe options: <bounded alternatives>
Recommendation: <worker's best supported choice>
Preserved state: <what remains usable>
```

## Relay rules

- Use paths, symbols, IDs, and commands instead of pasted files.
- Send one consolidated revision batch.
- Reuse the same worker for a continuous lane.
- Do not relay routine progress or full transcripts.
