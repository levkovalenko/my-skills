# Evidence and limits

- **Agentless** (Xia et al., 2024), https://arxiv.org/abs/2407.01489. Reproduction/regression tests improved patch selection. Check observable behavior and baseline/head differences.
- **Revisit Self-Debugging with Self-Generated Tests for Code Generation** (Chen et al., ACL 2025), https://aclanthology.org/2025.acl-long.881/. Generated tests can bias feedback. Inspect expectations and use trusted outputs and runtime evidence.
- **Large Language Models Cannot Self-Correct Reasoning Yet** (Huang et al., ICLR 2024), https://arxiv.org/abs/2310.01798. Intrinsic correction without external feedback was unreliable in evaluated reasoning tasks. This is not a universal impossibility result for current coding models.

Treat a separate reviewer as a control with a cost, not a guarantee of independence or universal improvement. Evaluate confirmed-defect detection, false positives, review cost, and escaped regressions with requirements/checks withheld from the implementer. Do not leak expected findings to the reviewer.
