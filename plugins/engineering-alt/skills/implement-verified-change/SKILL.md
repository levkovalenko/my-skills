---
name: implement-verified-change
description: "Implement a requested code change, fix a bug, or perform a behavior-preserving refactor with task-sized planning and execution-based verification. Use for implementation requests in an accessible codebase. Exclude review-only requests, architecture-only discussions, and skill authoring."
---

# Implement a verified change

Follow user scope, repository instructions, and session permissions. Complete implementation when requested; do not end after proposing a plan. Use the existing stack and workflow.

## 1. Establish the target and success condition

- Identify the repository, relevant revision, requested behavior, compatibility constraints, and verification commands. Inspect the working tree; preserve unrelated changes.
- Translate the request into observable acceptance criteria. Resolve ambiguities from source, tests, and documentation first. Ask only when missing information materially changes required behavior or a consequential decision.
- Choose the smallest adequate workflow:
  - Local, reversible change: inspect, edit, run a focused check. Do not create a formal plan or an agent team.
  - Substantial feature or cross-module change: make a short plan with affected contracts and verification steps.
  - Architectural uncertainty or difficult rollback: inspect dependencies and compare genuinely different options. Use `plan-complex-change` if available; do not require it for ordinary work.

## 2. Acquire relevant evidence

- Search filenames, symbols, error messages, and call sites before reading entire directories. Expand context only to resolve an outstanding dependency.
- Read actual files before editing. Prefer source and authoritative documentation over a generated repository overview.
- Reuse repository environment/dependency management. Create isolation when needed; avoid unnecessary reinstalls. Verify using temporary data, not live records.
- For a bug, reproduce the observed failure. For a feature, identify examples with independently grounded expected results. Record relevant baseline failures.

## 3. Make a focused change

- Prefer a small coherent diff. Preserve API/data compatibility unless requested otherwise. Keep logic separable from UI/infrastructure where this improves verification.
- Use ordinary types, validation, and concise documentation. Explain non-obvious invariants and reasons. Do not add mandatory XML envelopes, invented complexity scores, dummy documentation functions, or per-function change histories.
- Update documentation when contracts or operational commands change. Log factual operation/outcome/error data and useful correlation identifiers. Do not use belief statements as correctness evidence or log sensitive payloads.

## 4. Verify and recover

- For a bug, prefer a regression check that fails on the baseline for the intended reason and passes after the fix. An import failure does not reproduce a business bug.
- For features/significant refactors, check acceptance examples, edge cases, and affected integrations. Derive expected outputs from requirements, a specification, or a trusted reference, not by copying the implementation.
- Run checks appropriate to the diff: focused tests first, then affected regression, lint, type, build, or end-to-end checks. Exercise an actual UI/external boundary when handler-only tests cannot verify requested behavior.
- Do not mirror trivial implementation details in tests or force 100% coverage. Do not weaken valid tests to obtain a pass. Change expectations only when the requested contract warrants it and explain why.
- On failure, keep a concise record: observation, hypothesis, next discriminating check. Use actual test output, stack traces, runtime state, or documented API behavior for the next attempt.
- If two successive attempts yield no new evidence, change the diagnostic approach. Respect explicit time/cost limits; use judgment otherwise. Escalate unresolved behavior or missing access with gathered evidence, not a failed-test counter. The threshold is a heuristic, not a research result.

## 5. Review and report

- Inspect the final diff and results. For consequential changes, use a separate reviewer when available and permitted. Provide original requirements, baseline/head revisions, scope, and checks, not a preferred verdict. Parallelize implementation only across independent scopes with explicit ownership.
- If delegation is unavailable, perform a separate review pass; disclose the limitation when independence matters. A fresh context or different model does not guarantee independence.
- Report the change, checks actually run and their results, and material remaining uncertainty. Separate verified behavior from what was not exercised. Claim completion only for the scope supported by evidence.
- Perform commits, publication, deployment, or messages only within user authorization and active session rules. Do not add an approval gate for already-authorized reversible work.

Read [research.md](references/research.md) only when explaining evidence, changing this methodology, or designing an evaluation. Do not load it for routine implementation.
