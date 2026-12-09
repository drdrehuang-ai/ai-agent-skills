# Agent Operating Instructions

1. Read the [Notion Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b) and [Notion Self-Check & Validation Skill](https://app.notion.com/431edb2a848a81469e94c27dd4ca694f) before changes when connected.
2. If Notion is unavailable, follow [skills/self-check-validation/SKILL.md](skills/self-check-validation/SKILL.md); explicitly flag any uncertainty about version drift.
3. Do not disclose or commit credentials, tokens, secrets, unnecessary personal data, or private user documents.
4. Perform pre-check, impact analysis and proportionate functional/regression validation. Keep unrelated content unchanged.
5. **MANDATORY RELEASE GATE:** if any required test fails, is incomplete, or lacks valid evidence, block formal release. Re-test after fixes. Never describe unexecuted tests as passed.
6. Treat successful tests as readiness evidence, **not** authorization to deploy. Require applicable approval.
7. Notion is source of truth; propose changes through a PR, never silently overwrite Notion or bypass code review.
