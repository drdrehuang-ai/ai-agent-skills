# Agent Operating Instructions

1. Read the [Notion Agent Operating Guide](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b) and [Notion Self-Check & Validation Skill](https://app.notion.com/431edb2a848a81469e94c27dd4ca694f) before changes when connected.
2. If Notion is unavailable, follow [skills/self-check-validation/SKILL.md](skills/self-check-validation/SKILL.md); explicitly flag any uncertainty about version drift.
3. Do not disclose or commit credentials, tokens, secrets, unnecessary personal data, or private user documents.
4. Perform pre-check, impact analysis and proportionate functional/regression validation. Keep unrelated content unchanged.
5. **MANDATORY RELEASE GATE:** if any required test fails, is incomplete, or lacks valid evidence, block formal release. Re-test after fixes. Never describe unexecuted tests as passed.
6. Treat successful tests as readiness evidence, **not** authorization to deploy. Require applicable approval.
7. Notion is source of truth; propose changes through a PR, never silently overwrite Notion or bypass code review.

## Deployment safety rules

For any app, website, or custom GPT, read the current canonical deployment rules before building, deploying, publishing, or sharing. Use the private operating guide when authorized; do not expose its private links or content in this repository. If the canonical version cannot be checked, record that gap and do not recommend release. The general checklist below does not replace existing release gates or approvals.

When building, deploying, publishing, or sharing any app, website, or custom GPT, apply these rules automatically without being asked.

1. **Choose the architecture.** Does it need multi-user or cross-device data sync, paid API calls, or restricted access? If all three are no, use static hosting such as Vercel, Netlify, or Cloudflare Pages. If any answer is yes, use a backend.
2. **Keep API keys server-side.** Store keys only in backend environment variables. Never put them in frontend code or public repositories.
3. **Enforce restricted access.** Require login or use an allowlist where access is restricted. An unshared URL is not access control.
4. **Default to denying database access.** Open only the permissions the app needs.
5. **Control costs.** Set cloud and API spending caps and alerts.
6. **Separate production and test.** Back up before updates. Know how to roll back or take the service offline.
7. **Keep sensitive data out.** Do not collect or include sensitive personal data. Do not put company, client, or personal data in public custom GPT instructions.
8. **Check before deployment.** Verify every rule above and flag gaps. Do not recommend publishing while material risks are unprotected.

**Principle:** Prototype on static hosting. Once the app collects data, syncs across devices, or spends API money, move to a backend with login and cost controls.
