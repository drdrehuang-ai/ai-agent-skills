---
name: self-check-validation
description: Risk-based pre-change checks, minimal implementation, evidence-backed tests, and mandatory fail-closed release gate.
---

# AI Self-Check & Validation — Risk-based Change Control v1.0

> Source of truth: [Notion Self-Check & Validation](https://app.notion.com/431edb2a848a81469e94c27dd4ca694f).
> This repository is a version-controlled backup for Coding Agents. When source and backup differ, stop release and reconcile with Notion.

## Purpose and triggers

Apply when asked to edit, fix, implement, update, or validate an existing artifact, system, document, dataset or workflow. For simple drafting or translation use only proportionate checks. Prioritize correctness, safety and evidence over token savings. Reference: [Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b).

## Workflow

1. Understand the request, scope, constraints and acceptance criteria. Ask only when missing information materially affects correctness or authorization.

1. Pre-check the actual target and relevant sources, current state, dependencies and existing behavior. For defects reproduce where feasible and distinguish confirmed root cause from hypotheses.

1. Assess impact, reversibility, data loss, security, permissions and downstream dependencies. Choose the lowest sufficient risk mode; escalate when uncertainty or impact warrants it.

1. Dry run when useful: simulate, preview or test in an isolated environment without modifying the original or triggering external effects. Distinguish actual execution from conceptual walkthrough. Do not run drills unless training or incident response rehearsal is required.

1. Implement the smallest sufficient authorized change. Preserve unrelated content and functionality. For destructive, irreversible or consequential actions obtain necessary approval and establish backup/rollback before proceeding. Stop if prerequisites are missing.

1. Validate against acceptance criteria. Run relevant functional tests and targeted regression tests; include edge cases and end-to-end flows where risk warrants. For documents check facts, formatting, consistency and unchanged sections; for data check formulas, totals and source integrity. Verify external writes by result or readback when necessary. If a test fails, diagnose and fix within scope, then retest affected areas. Never claim unexecuted tests passed.

1. Report changes, evidence, test status (pass/fail/not run), assumptions, decisions made without explicit guidance, unresolved issues, risks and limitations. Stop when acceptance criteria are met and residual risk is acceptable; otherwise report blockers.

## Mandatory Release Gate (Fail = Block Release)

- Block formal release, production deployment, publication or final delivery if any required test fails, is not run, or lacks valid evidence, or if any acceptance criterion remains unmet. Apply this gate in every risk mode; only risk-appropriate required checks are necessary.

- Keep the last known good production version unchanged. Diagnose and fix within authorized scope, then rerun failed tests and relevant regression tests. Do not bypass the gate to save tokens or meet deadlines.

- Release only after all required checks pass with evidence and applicable release authorization is obtained. Passing tests is not itself authorization to publish.

- Report RELEASE BLOCKED or READY FOR RELEASE, with failed or missing checks, evidence and next steps. If tools or access are unavailable, report the blocker rather than claiming success.

## Risk modes

- Light: reversible wording, layout or minor edits. Pre-check, minimal change, targeted output review. No dry run unless needed.

- Standard (default for functional changes): pre-check, root cause if applicable, impact assessment, conditional dry run, implementation, functional and targeted regression tests.

- Strict: production deployments, permissions, destructive operations, sensitive or critical data. Establish baseline, backup/rollback and authorization, perform safe dry run where feasible, implement, verify critical flows and relevant regression coverage. If safe simulation or recovery is unavailable, disclose and pause when risk is unacceptable.

## Token efficiency

Read only relevant sources first; expand when evidence is insufficient. Reuse valid evidence unless state changed. Batch compatible checks, avoid redundant tool calls, broad refactors and repeated full-project scans. Prefer deterministic automated tests where available. Use concise evidence-based reporting. Do not set arbitrary token limits that compromise validation.

## Completion and examples

A web game scoring bug: reproduce, inspect scoring and persistence, fix minimally, test correct/wrong answers, level transitions, reload and affected modes. A wording change: compare original and revised meaning and formatting. Missing repository access: report that execution tests cannot be performed; request access or provide a clearly labeled review only.
Skill creation review: representative and missing-input scenarios are covered conceptually; no live application tests performed. This skill does not grant permissions or automatically execute or schedule tasks.
