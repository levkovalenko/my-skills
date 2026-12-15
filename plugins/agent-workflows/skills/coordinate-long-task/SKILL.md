---
name: coordinate-long-task
description: Drive a multi-stage, long-running or interruptible task through durable state, bounded execution, checkpoints, and verified acceptance. Use for epics, cross-repository migrations, extended research or experiments, or explicitly requested coordination of other agents or remote workers. Exclude ordinary short edits and routine single-step requests.
---

# Coordinate a long task

Own the outcome, not the volume of activity. Preserve the user's original objective and acceptance criteria; use actual available runtime capabilities, never pretend a job is running or scheduled.

## Establish intent and control

- Identify deliverable, measurable acceptance, explicit non-goals, constraints, authorized actions, relevant context, time/cost limits and risk. Investigate important unknowns with a bounded probe before freezing a plan; ask for consequential ambiguous decisions.
- Choose one execution owner by default. Separate planning/acceptance from execution when duration, context loss or risk merits it. Use multiple workers only when authorized, available and their scopes are independently verifiable. Use a stronger decision/review model and a capable execution model when evidence supports the selection; do not assume a cheaper model yields a cheaper accepted result.
- Make milestones small enough to accept independently: inputs, owned paths/artifact, dependencies, completion check and invalid shortcuts. Inspect baselines; plan error and boundary checks upfront. In evaluation tasks freeze datasets/metrics and deny access to held-out answers or other shortcuts when feasible.
- Create a durable task state in the project-approved location or a private task workspace. Use [protocol.md](references/protocol.md) for a compact state format, assignment and audit packet.

## Run and monitor

- Start the next ready milestone, only within scope. If delegating, provide the original relevant requirements, constraints, claimed artifacts and verification method; retain worker/run ID and ownership. Use disjoint worktrees, ports, credentials and data where necessary. Never delegate a vague objective alone.
- Verify understanding and early action soon after start when the runtime permits (e.g. first minute or first observable checkpoint); correct direction before major effort. For longer jobs use supported status polling, events or scheduled checks at a risk-appropriate cadence. Avoid tight polling and fake timers. If background execution is unavailable, perform work synchronously or leave a real resumable checkpoint.
- At each milestone, inspect the output, execute the agreed acceptance check, record evidence, then mark accepted or reopen. Do not equate reported completion, green logs, code volume or model confidence with actual completion.
- Update the task state after material changes and before handoff/compaction. Record only meaningful deviations, decisions and evidence. Recover from the file plus original request, not a worker's summary alone.
- If activity continues without new evidence, compare current state with intended progress. After repeated non-progress, change the diagnostic approach; use a fresh independent audit if authorized and available. Ask the auditor to assess direction, scope, evidence and next discriminating experiment, not to manufacture defects. Stop repetitive or exceeded-budget work; preserve useful partial results.

## Resolve deviations and finish

- Let reversible routine discoveries update task details; do not silently change acceptance criteria, broaden access, degrade functionality or introduce a material workaround. For consequential departures, state the blocker and options; request a decision while continuing independent safe work.
- Use evidence to evaluate reviewer findings; do not take every suggestion or demand endless agreement. Escalate unresolved material conflicts.
- Finish only with independently verified acceptance or an explicitly partial disposition. Give the user a concise result, evidence, remaining risks, decisions and run status. Record stopped/blocked jobs, clean up only authorized temporary resources, and do not leave orphan workers.
