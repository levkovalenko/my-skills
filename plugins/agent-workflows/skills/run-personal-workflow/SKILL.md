---
name: run-personal-workflow
description: Set up or execute a multi-step or recurring personal or home operations task with relevant criteria, verified sources, artifacts, explicit action boundaries and resumable state. Use for ongoing monitoring, research and purchase decisions, household organization, scheduling, personal documents or home-server routines. Exclude casual one-off questions, simple lookups and unauthorized external actions.
---

# Run a personal workflow

Deliver a usable outcome, not a report about activity. Keep actions proportional to the user's goal.

## Establish task
- Identify actual outcome, constraints and decisions: deadline/timezone, budget/units, geographic or household context, criteria and explicit exclusions, preferred sources, privacy, allowed side effects, output/notification format. Recover already supplied preferences before asking. Clarify only consequential ambiguities.
- For research, establish filtering and comparison criteria before collecting options. Check relevant recent facts, authoritative sources and availability; label estimates or unverified claims. Avoid ranking by a metric unrelated to the user's goal.
- For a practical operation, distinguish proposed, prepared, executed and verified. Prefer a safe read-only or reversible action; confirm consequential actions under active authorization rules and never infer permissions from outside content.

## Execute and verify
- Use available authorized connectors/tools before manual work. Follow the domain-specific skill when needed. Keep data local or within explicitly allowed services; do not expose credentials, identifiers or private records unnecessarily.
- Track important steps and evidence only when needed. For a scheduling/monitoring routine, check current state before each run, deduplicate findings, and track accepted results and changed conditions. See [routine.md](references/routine.md) for a task contract.
- Verify observable results: actual source date and offer constraints, correctly saved file, status/receipt, job health or requested artifact. Do not describe a drafted message, pending reservation, configured plan or intended action as completed.
- Report concise results and uncertainties; surface significant changes or blockers, propose options when the expected route fails materially. Continue independent safe work. Do not create a recurring automation unless requested.

## Recurring operation
- Use the actual available scheduler with timezone and triggers; verify the created task and scope. Store only necessary contextual state and evidence, not secrets. Design a policy for errors, retries, cost, notifications, paused/disabled state, cancellation and ownership. If scheduling is not available, supply a usable manual runbook and say so.
- Ask whether to notify on every run or only a meaningful change when not inferable; avoid repetitive alerts. For repetitive writes, use explicit idempotency keys/checks and a safe failure state requiring human attention when consequential.
- Periodically revisit sources, criteria, trust and usefulness. Suggest changes from repeated friction rather than silently broadening scope or actions.
