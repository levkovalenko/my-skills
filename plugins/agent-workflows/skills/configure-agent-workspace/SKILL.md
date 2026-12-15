---
name: configure-agent-workspace
description: Design, audit or prepare an agent workspace, harness, project onboarding, remote execution, tool integration, configuration and knowledge boundaries. Use when setting up bb/Codex/OpenCode or another agent harness, connecting local/remote tools, improving a legacy project's agent-readiness, or creating safe always-on execution. Exclude ordinary coding tasks and unrequested live environment changes.
---

# Configure an agent workspace

Target an agent that can discover relevant context, perform authorized work, and independently verify outcomes without relying on the user to relay logs. Separate written guidance from technical enforcement.

## Discover first
- Inventory actual runtimes, versions, supported tool surfaces, project instructions, current config, access boundaries, identity, network, secret management, scheduling, budget, state and verification commands. Verify current capabilities against authoritative docs and small probes. Avoid assuming that a CLI, web app and desktop wrapper expose the same tools.
- Define target workflows and risk classes (local dev, personal routine, corporate data, production). Identify data classification, allowed locations/models, required operations, human approval and missing capabilities. Keep unrelated environments and identities separate.
- Compare genuinely viable alternatives against portability, isolation, credential scope, reliable verification and ongoing maintenance. Prefer existing components and do not add a new platform merely for convenience.

## Build the minimum adequate environment
- Layer short global AGENTS.md, narrow local project instructions and referenced skills/docs. Record verified bootstrap/run/test commands, representative implementation paths, module contracts, source locations and non-obvious constraints. Keep raw source files unchanged and facts traceable to dates/versions.
- Establish reproducible project bootstrap from a fresh safe workspace, deterministic checks and representative test data. For parallel work isolate worktree, ports, DB/schema, temp artifacts and process locks. Baseline pre-existing failures; prevent new ones without silently hiding old problems.
- Select an interface for each tool: existing API/connector when adequate; CLI for local environment operations; remote MCP when a supported remote client needs typed capabilities; skills for workflow guidance; browser for authorized UI-only actions. Avoid rebuilding a working integration. Test actual discovery and execution in the intended harness. Expose scenario-level actions with validation, machine-readable errors, useful next-step context and minimal returned data.
- Enforce least privilege outside the LLM: isolated principals, scoped credentials, sandbox, explicit egress and allowed tool operations. Never expose secrets to model/logs or mix home/work. Require approvals for material access expansions and consequential actions as applicable. Read [runtime.md](references/runtime.md) for server, tool and knowledge boundaries.
- Add a durable run-state store and supported scheduler when needed. Use idempotent operations, budget and timeout, deduplication, cancellation, observable error states, no-op detection and safe rollback. Never silently switch to a weaker security policy or degraded feature.

## Verify and hand off
- From a fresh session, verify that the intended instructions are loaded, tools discoverable, authorization scoped, project can start and run checks, and actual task can be completed using representative inputs. Test refusal of out-of-scope access and duplicate/restart behaviour when applicable.
- For agent serving, measure input/output and cached token usage, TTFT percentiles, queue latency, correct tool calls, accepted task cost and failure rate on representative traces; validate optimizations on actual workload, not just tokens/sec benchmarks.
- Report actual configuration changes and tests, remaining gaps, decisions and rollback. For proposed designs, explicitly distinguish design from deployment. Do not activate a persistent schedule, install software, route private data or modify live systems outside the user's authorization.
