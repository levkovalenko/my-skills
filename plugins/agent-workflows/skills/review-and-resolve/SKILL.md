---
name: review-and-resolve
description: Run an evidence-grounded independent review and bounded resolution loop for a plan, code diff, configuration, research report or other substantial deliverable. Use when the user wants a second opinion, independent review, critique with adjudication, review-and-fix or final acceptance. Do not apply changes in review-only tasks or force a review loop for trivial work.
---

# Review and resolve

Treat review as a search for real defects and material uncertainty, not a mandate to generate comments. Honor the user's requested mode: assess only versus assess and fix.

## Independent pass
- Obtain original requirements and acceptance criteria, exact artifact/revision, relevant constraints, and primary sources; do not rely on the author's summary. Select the high-risk paths and related contracts/consumers. For plans, verify assumptions, architecture and testability; for code, inspect actual diff and impacted behaviour; for other artifacts verify content, usability and source grounding.
- Use a fresh reviewer context/model when available and permitted. Supply raw artifacts and original constraints, not author's conclusion or desired finding; ask for substantiated defects, including permission to return none. If unavailable, conduct a separate structured pass and disclose that it is not independent.
- For important suspected defects, verify with an executable reproduction or precise source/control-flow reasoning. Check scope, expected and actual consequences. Distinguish confirmed defects from plausible but unverified concerns and optional enhancements.
- Use deterministic checks when possible. For acceptance tests, derive outcomes independently of implementation; guard against test/metric tampering. Review relevant negative paths, compatibility and auth by risk, not by generic checklist.

## Adjudicate and resolve
- Use [findings.md](references/findings.md). Record each material finding as accept, reject with evidence, needs evidence, outside scope, or deferred by user. Consolidate duplicates; prioritize correctness, safety, data, and user impact. Avoid speculative redesign and style noise.
- For disagreement, examine artifacts or run a discriminating check, then revise disposition. A reviewer may retract a claim; the author may be wrong. Do not settle based solely on model authority or insist on unanimous approval.
- In review-and-fix mode only, correct accepted defects with minimal scope, preserve unrelated work and verify the original finding. Re-review changed areas and important regressions using original acceptance criteria. Do not silently add features, weaken checks or broaden permission. Resolve remaining high-impact disputes with user if evidence cannot determine the choice.
- Stop once material issues are verified resolved or clearly reported; if another cycle adds no evidence, stop the loop or change method. For review-only report findings and limits without editing.

## Deliver
Report the verdict with evidence, important findings and resolved/deferred items, checks actually run and limits, clearly separating approval for the checked scope from untested risks. Do not announce release/readiness if acceptance was blocked.
