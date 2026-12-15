# Experiment and acceptance record

## Before run
Question; competing hypotheses; decision that changes; authorized environment and inputs; baseline; fixed metric/expected output and countermetric; prohibited shortcuts; time/cost cap; stop condition.

## After run
Actual commands, fixtures/versions and environment; results with units; artifacts and observations; failures (including negative results); evidence level and limitations; effect on decision; when to reassess.

## After implementation
Claim → verification method → observed result → artifact/trace → pass/fail/not tested. For important failures demonstrate baseline and corrected behaviour, when feasible.

Examples:
- API integration: verify pagination, status/error semantics and an authorized representative response; no real mutation to test an unknown API without approval.
- Local model serving: compare replicas and tensor parallelism on identical documented hardware, real context sizes, concurrency and tool-call evaluation; measure TTFT percentiles, decode and cached tokens, error rate and cost. Avoid claiming all systems benefit from one configuration.
- Data extraction: run a few representative redacted documents, check actual text/table grounding vs trusted manually verified outputs; do not blend ground truth into predictions or tune acceptance after the run.

Retain only enough artifact evidence to reproduce and evaluate; avoid secrets or private logs.
