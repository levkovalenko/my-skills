---
name: plan-complex-change
description: "Plan a complex code change involving architecture choices, dependent components, API or data compatibility, migration, or difficult rollback. Use for explicit implementation-plan requests or consequential uncertainty discovered during implementation. Exclude routine local edits and review-only tasks."
---

# Plan a complex change

Use the request, existing code, repository instructions, and actual constraints as the source of truth. Make planning proportional to uncertainty. For a planning-only request, inspect and plan without implementing.

## Inspect before deciding

1. Identify current/target behavior, observable acceptance criteria, and authorized scope.
2. Inspect relevant entry points, contracts, consumers, persistence, tests, and deployment constraints. Separate facts from assumptions and unresolved questions.
3. Clarify only unknowns that materially change behavior, compatibility, cost, or risk. Continue independent investigation while waiting when possible.

## Choose an approach

- Recommend the simplest approach satisfying the criteria. Compare alternatives only when their consequences differ meaningfully; do not invent options for a settled local decision.
- For a real choice, compare 2-3 viable options on the same dimensions: correctness, compatibility, implementation cost, operational burden, and reversibility. State assumptions and recommend one.
- Keep sequential, state-dependent work with one owner. Delegate only independent scopes when tools and session rules allow it; specify contracts and ownership. Do not add agents merely to fill roles.
- Identify where execution, a prototype, or a reference check can resolve uncertainty more cheaply than discussion.

## Produce an executable plan

Include only relevant items:

| Item | Content |
|---|---|
| Goal | Target behavior and acceptance criteria |
| Scope | Affected components/contracts; exclusions when ambiguity requires them |
| Decisions | Recommended approach, reasons, and material assumptions |
| Steps | Coherent changes in dependency order, each with a verifiable outcome |
| Verification | Baseline/reproduction, expected outputs, affected regressions, integrations |
| Compatibility | API, schema, data, version, and rollout implications when applicable |
| Recovery | Reversibility or forward recovery for changes with failure consequences |
| Open questions | Only remaining decisions that affect execution |

Use prose or a short list for simple plans. Use a compact diagram only when it clarifies relationships or branching. Do not mandate an XML code graph, enumerate every future function, or prescribe a speculative rewrite.

Keep the plan in the conversation unless a durable file is useful or requested. Use the repository's established plan/ADR location when available. Record decisions once; avoid copying plans into comments throughout the code.

## Transition appropriately

- For planning-only requests, deliver the plan and material unresolved assumptions.
- For implementation requests, proceed when the next steps are supported by user scope and session rules. Do not require separate intent, concept, and plan approvals by default.
- Ask before a consequential choice only when it cannot reasonably be inferred or exceeds authorization. Reuse existing approvals.
- Revise the plan when execution changes a contract or disproves an assumption. Distinguish completed work from remaining steps.

Read [research.md](references/research.md) only to explain the evidence or evaluate a proposed process change.
