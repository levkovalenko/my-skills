---
name: review-change
description: "Review a code diff, pull request, merge request, or completed change against requirements and executable behavior. Use for review/audit requests or a delegated verification pass. Find actionable defects with evidence and identify unverified risks. Exclude implementation requests without a review phase."
---

# Review a change using evidence

Review original requirements and the actual change. Treat author summaries, test names, passing logs, and confidence statements as claims to verify. Keep reviewed code unchanged unless fixes are explicitly authorized.

## Establish scope

1. Identify the repository and exact baseline/head revisions or working-tree diff. Verify them rather than assuming a branch name. Investigate missing essential requirements or revisions; state unresolved limits.
2. Read the request, applicable repository instructions, and diff. Inspect affected callers, contracts, configuration, persistence, and tests as needed.
3. Prioritize changed behavior and directly affected code. Distinguish introduced defects, existing defects exposed by the change, and unrelated pre-existing issues.

## Verify important claims

- Check relevant happy paths and failures: boundary values, invalid inputs, resource cleanup, partial failure, concurrency, authentication, async behavior, and compatibility. Select according to the diff; do not impose a generic checklist on every review.
- Run focused checks in isolation when available. For suspected regressions, prefer checks demonstrating the baseline/head difference. State what was actually executed and which revision was exercised.
- Ground expected outputs in requirements or a trusted reference. Inspect generated tests for circular expectations, excessive mocks, and assertions on success text rather than behavior.
- Verify important external/UI boundaries beyond function calls when needed. Use runtime state, traces, or persisted data to investigate failures. Never treat log presence, 100% coverage, or author self-evaluation as proof.
- Create minimal reproductions in temporary locations or isolated worktrees when useful and permitted. Do not mutate live data or unnecessarily install packages into a shared runtime.
- If execution is unavailable, perform static analysis and label the limitation. Lack of reproduction does not invalidate a clear code-path defect; do not present hypothetical concerns as observed failures.

## Keep findings actionable

For each finding, include:

- A concise title and severity based on user impact and realistic triggering conditions.
- File and smallest relevant location, with the affected revision.
- Triggering input/scenario, expected behavior, and actual consequence.
- Evidence: reproduction/check result or a precise code-path explanation.
- A correction direction when useful, without unnecessary redesign.

Report high-confidence correctness, data integrity, security, and compatibility defects first. Separate optional improvements and unverified risks from defects. Consolidate duplicates. Do not demand style changes, extra agents, markup, or coverage just to satisfy a framework.

If no actionable defect is found, say so and summarize verification and remaining limits. Avoid claiming universal correctness.

## Preserve independence and authorization

- When delegated, rebuild context from requirements and raw artifacts. Do not adopt the implementer's preferred verdict. Fresh context reduces contamination but does not remove correlated model errors.
- When requesting a reviewer, provide requirements, diff/revisions, constraints, and checks. Do not reveal expected findings or preferred fixes unless specifically verifying that hypothesis.
- Return findings in the conversation by default. Post comments, submit a platform review, or apply fixes only when explicitly requested or already authorized in the active session.

Read [research.md](references/research.md) only to explain the evidence or design a review evaluation.
