# Release Checklist

Use this before publishing the repository to GitHub.

## Repository Hygiene

- [ ] `README.md` explains positioning, usage, structure, and safety boundaries.
- [ ] `pyproject.toml` is present if shipping the optional CLI.
- [ ] CI workflow is present and passes.
- [ ] `LICENSE` is present.
- [ ] `CONTRIBUTING.md` is present.
- [ ] `CODE_OF_CONDUCT.md` is present.
- [ ] `SECURITY.md` is present.
- [ ] Example files use public sources only.
- [ ] No credentials, cookies, tokens, account IDs, or private data are included.
- [ ] No downloaded videos, transcripts, or copyrighted long excerpts are included.

## Skill Quality

- [ ] `SKILL.md` references the core templates.
- [ ] `references/pipeline.md` includes the full workflow.
- [ ] `references/source-and-scoring.md` includes source levels and scoring rules.
- [ ] `references/content-thesis-template.md` is complete.
- [ ] `references/platform-variant-matrix.md` is complete.
- [ ] `references/feedback-record-template.md` is complete.
- [ ] `references/creator-style.md` includes safety boundaries.
- [ ] `references/operator-manual.md` has practical trigger prompts.

## Content Safety

- [ ] The project does not instruct users to impersonate real creators.
- [ ] The project does not instruct users to clone unauthorized voices or images.
- [ ] The project separates facts, inference, and opinion.
- [ ] The project recommends human review before publishing.
- [ ] The project avoids unsupported legal, financial, medical, or investment advice.

## GitHub Presentation

- [ ] Repository description is concise.
- [ ] Repository name is `content-thesis-studio`.
- [ ] Topics are set, for example: `codex-skill`, `content-generation`, `ai-workflow`, `newsletter`, `short-video`, `youtube`, `bilibili`.
- [ ] The example file is small enough to review in GitHub.
- [ ] Screenshots or diagrams are optional, but the ASCII pipeline is included.

## Optional v0.2 Planning

- [ ] Add daily run CLI command.
- [ ] Add config validation.
- [ ] Add local dashboard.
- [ ] Add sample n8n/Dify workflows.
- [ ] Add regression examples for generated content packages.

## Suggested First Release

Tag: `v0.1.0`

Release notes:

```text
Initial public release.

- Added Codex Skill entrypoint.
- Added topic scoring workflow.
- Added content thesis template.
- Added platform variant matrix.
- Added publishing feedback template.
- Added example content thesis package.
```

