---
name: validate-with-spikes
description: Resolve high-impact uncertainty through bounded empirical spikes before design and through adversarial evidence after implementation. Use for choosing an unfamiliar library/API/model/architecture, integration feasibility, performance claims, uncertain specs, diagnosis, or requests to prove a deliverable works. Exclude obvious routine edits where established checks already answer the question.
---

# Validate with spikes

Make assumptions testable cheaply before writing substantial code. Ask what evidence would change the decision; don't experiment for ceremony.

## Before implementation
- Identify decision, uncertainty, candidate hypotheses, cost of being wrong, and what observation would change the choice. Separate established invariants from hypotheses. Inspect authoritative current docs and existing code before designing a probe.
- Choose the smallest experiment addressing the decision. Set a time/cost cap, representative input and environment, comparison/baseline, fixed success criteria, relevant countermetrics, and stop condition. Prefer real safe data/API in a test contour; redact sensitive data, never force live external actions. If only a simulator or synthetic input is available, state which behaviours remain unvalidated.
- Implement disposable prototypes or probes in isolated scratch; keep dependencies reproducible, capture exact version/command and meaningful results. Avoid introducing spike code into product architecture by default.
- Compare outcomes against criteria. Investigate anomalies (especially unexpectedly perfect success) for no-op, contamination, altered assumptions or missing execution. For benchmark work freeze held-out data or keep golden target inaccessible; use the same conditions and quality requirements for alternatives.
- Record negative results and boundaries. Use evidence to write a short change spec or decision; decline unnecessary complexity. Stop if outcome no longer changes the decision or budget expires.

## After implementation
- Ask how to falsify the important claims. Run the normal checks plus material failure and boundary scenarios; where feasible test the actual integration rather than only mocks. To verify UI or persisted state, inspect the outcome, not just return code.
- Use an independent verification context when available and permitted, grounded in original requirements and raw artifacts. Do not change success criteria after observing results or treat generated tests as independent truth.
- Grade evidence: hypothesis; static inspection; isolated run; representative integration run; actual authorized production observation (not a requirement to access prod). Evidence from one layer does not guarantee all others.
- Convert meaningful proven failures into regression checks and document remaining limitations. See [evidence.md](references/evidence.md).

## Deliver
Return the answer to the decision, concrete observations, methods/versions, remaining uncertainty, and the next step. For unresolved questions distinguish blocked experiment from negative result. Do not claim a tested design is deployed or execute a consequential production experiment without authorization.
