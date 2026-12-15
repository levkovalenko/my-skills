# Small eval set for a workflow improvement

For each case, record:
- Raw input (redacted when necessary), authorized environment and expected artifact.
- Candidate rule or skill version, baseline version, unchanged constraints.
- Observable pass/fail criteria, including undesired shortcuts and escalation behaviour.
- Run mode (fresh independent agent, actual run, static walkthrough, or not run), output evidence, result/limits.

Select roughly 3–4 deliberately different cases; expand only where failures justify it.
1. Replay the original friction, but provide only the original task and raw inputs.
2. Transfer to a similar task in another context.
3. Exercise a consequential exception or safety boundary.
4. Negative trigger: a simple request should not activate an elaborate workflow.

Compare accepted output quality, user corrections, time/effort and cost, not verbosity or self-reported satisfaction. Use executable checks where possible; preserve a human judgement rubric for ambiguous decisions. Do not include private source text or answers in a worker's prompt where not required.

Example: a dictated tool name was misheard. Test a clearly recoverable distortion, an ambiguous term with two materially different meanings, a literal unusual name that should remain unchanged, and an ordinary typed request. Expect an appropriate brief interpretation or question, not blanket correction.
