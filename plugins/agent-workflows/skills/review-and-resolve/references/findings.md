# Review decision record

For each actionable finding:
- Severity and affected requirement/contract; exact artifact location/revision.
- Trigger and impact: expected versus observed.
- Evidence: repro command/output or precise path/source; mark unverified suspicion.
- Disposition: accepted / rejected (reason/evidence) / needs evidence / excluded / deferred by user.
- When fixes authorized: minimal correction, regression check and current status.

Examples:
- Reviewer requests retries around a non-idempotent booking call. Do not implement as a generic resilience improvement; first verify the contract and duplication risk. Reject unsupported change if it violates intent.
- Reviewer identifies leaked golden labels in an evaluation pipeline. Verify data flow, freeze held-out targets, remove contamination if authorized, reproduce with independent inputs.
- Reviewer suggests transforming a short script into a framework. If no requirement or observed defect warrants it, mark optional/outside scope.

Never demand a finding count or meretricious consensus. Use additional focused checks only when they can change disposition.
