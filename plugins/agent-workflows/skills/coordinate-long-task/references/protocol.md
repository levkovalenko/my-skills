# Durable task protocol

Save one short state document per long task (adapt to existing project conventions).
Avoid embedding secrets, private data, whole transcripts or unchanged logs. Link artifacts.

## State
- Task ID / last updated / original user objective
- Scope and non-goals / acceptance criteria (observable) / allowed writes, environments, budget
- Decisions: decision, reason, source/evidence, owner, date
- Milestones: ID, dependency, owner/run ID, status (pending/running/blocked/accepted), acceptance command/artifact, evidence or open failure
- Current blocker / next discriminating action / remaining budget
- Deliverables with version, location and reproduction commands
- Resumption: validate current environment and run state; read latest accepted decisions and original objective; continue exactly the next verified dependency.

## Worker assignment
Goal; relevant original constraints; exact scope and artifacts; invariants; required tests and independent acceptance oracle; explicit metric-gaming shortcuts to exclude; earliest observable checkpoint; time/budget; when to stop/escalate.

## Deviation record
Expected state → observed evidence → impact → next action (or proposed choice) → risk. Keep materially consequential deviations even after compaction.

## Auditor packet
Original objective/criteria, actual state and revisions, raw output artifacts, attempts with observations, constraints and remaining budget. Ask what is genuinely verified, what has stalled, what assumptions are unsupported, and the next distinct check. If no problem is supported, accept that conclusion.

## Review rhythm
Initial check at first observable milestone (early, preferably around a minute if supported). Follow-up at meaningful events or a sensible interval proportional to task size/risk. Use independent audit on significant decisions, prolonged no-progress, or periodic checkpoints for epic-scale work (30–60 minutes is one possible cadence, never a hard requirement). Do not poll idle workers or schedule a job without a real scheduling capability.

## Example
A database client migration: record exact baseline and target versions, preserve public API and error semantics, run contract matrix against disposable DBs, assign per-library scope where independent, verify compatibility before integration. Hold current production credentials out of worker sessions.
