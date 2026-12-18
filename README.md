# AI Agent Skills

Public version-controlled backup of reusable AI agent skills. **Notion is the authoritative source.** GitHub is a read-only reference for Coding Agents except through reviewed synchronization PRs.

- [Self-Check & Validation Skill (Notion)](https://app.notion.com/431edb2a848a81469e94c27dd4ca694f)
- [Agent Operating Guide (Notion)](https://app.notion.com/p/431edb2a848a812cbc43fca77cb3a41b)
- [Local Skill backup](skills/self-check-validation/SKILL.md)

## Release safety

Required tests failing, incomplete, or without evidence mean **RELEASE BLOCKED**. CI workflows report validation results; **branch protection/rulesets must also require the `validate-skills` check** to prevent merges, and each deployment project must separately enforce its own check. A successful CI check does not itself authorize publication.

## Notion synchronization

Only content approved for public sharing belongs on the synchronized Skill page. Keep private operating context in Notion.

The scheduled workflow creates or updates a Pull Request from Notion once daily (or on manual dispatch). It never writes to `main` directly. Set GitHub Actions secret `NOTION_TOKEN` as a Notion integration token with access **only** to the Skill page. Do not store secrets in files, issues, comments or logs. A missing token causes synchronization to fail closed; the CI validation workflow can still run.

The converter is intentionally narrow: it extracts only the approved Skill page, normalizes Notion text blocks, and refuses missing mandatory release wording. If the Notion API response is incompatible or contains unsupported block types, synchronization fails for human review.

## Setup required by administrator

1. Provide the Notion integration with read access to the Skill page and store its token in GitHub Actions secret `NOTION_TOKEN`.
2. In **Settings → Rules → Rulesets** (or Branch protection), protect `main`: require PRs and status check `validate-skills`, prohibit bypasses where the plan allows. If private-repo protections are unsupported on the plan, use an alternate enforceable control and do not claim automatic blocking.
3. Inspect a test PR's passing and failing checks. Do not enable automatic merging.
