# Dashboard Roadmap

This is a proposed roadmap for turning the skill into a visual content operations tool.

## Product Goal

Make the workflow visible:

```text
Candidate Pool
-> Scoreboard
-> Content Thesis Editor
-> Platform Variants
-> Risk Review
-> Publishing Package
-> Feedback Record
-> Knowledge Base
```

## v0.1 Current State

- Markdown skill.
- Structured templates.
- Example content thesis package.
- Manual save to `datas/`.

## v0.2 CLI

- Add command-line runner.
- Add config validation.
- Add example regression outputs.
- Save generated packages using stable filenames.

## v0.3 Local Dashboard

Views:

- Candidate list with score columns.
- Topic detail page with source links and verification status.
- Content thesis editor.
- Platform variant preview tabs.
- Risk review checklist.
- Feedback record form.
- Knowledge-base search.

## v0.4 Workflow Integrations

Optional integrations:

- RSS/news collection.
- n8n or Dify workflow templates.
- Draft publishing to supported platforms where permitted.
- Analytics import from CSV exports.

## v0.5 Team Mode

Roles:

- Researcher: verifies sources.
- Editor: approves thesis and variants.
- Producer: handles video/audio production.
- Operator: publishes and records feedback.

## Design Principles

- Human review before publishing.
- Facts, inference, and opinion remain separated.
- Platform variants share one stable content thesis.
- Feedback updates the knowledge base.
