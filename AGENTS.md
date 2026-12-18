# Agent Operating Instructions

1. Read the [Notion Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b) and [Notion Self-Check & Validation Skill](https://app.notion.com/431edb2a848a81469e94c27dd4ca694f) before changes when connected.
2. If Notion is unavailable, follow [skills/self-check-validation/SKILL.md](skills/self-check-validation/SKILL.md); explicitly flag any uncertainty about version drift.
3. Do not disclose or commit credentials, tokens, secrets, unnecessary personal data, or private user documents.
4. Perform pre-check, impact analysis and proportionate functional/regression validation. Keep unrelated content unchanged.
5. **MANDATORY RELEASE GATE:** if any required test fails, is incomplete, or lacks valid evidence, block formal release. Re-test after fixes. Never describe unexecuted tests as passed.
6. Treat successful tests as readiness evidence, **not** authorization to deploy. Require applicable approval.
7. Notion is source of truth; propose changes through a PR, never silently overwrite Notion or bypass code review.

## Deployment rules

Apply these rules when building, deploying, publishing, or sharing an app, website, or custom GPT.

1. Choose static hosting only when cross-device or multi-user data sync, paid API calls, and restricted access are all unnecessary. Use a backend when any applies. Upgrade static prototypes to a backend with login and cost caps when they begin collecting data, syncing across devices, or incurring API costs.
2. Keep API keys in backend environment variables.
3. Enforce restricted access with login or an allowlist. A hard-to-guess URL provides no access control.
4. Deny database access by default and grant only necessary permissions.
5. Set cloud and API cost caps and alerts.
6. Separate test and production, back up before updating, and verify rollback and shutdown procedures.
7. Exclude sensitive personal data. Keep company, client, and personal data out of public custom GPT instructions.
8. Check all items before deployment, flag gaps, and block a release with unresolved required safeguards.
