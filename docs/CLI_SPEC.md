# CLI Spec

This document describes the lightweight CLI included in v0.1.0 and the proposed future commands.

## Goals

- Run the daily workflow from a terminal.
- Save generated content packages to a local directory.
- Validate config files.
- Keep publishing behind human confirmation.

## Proposed Commands

Implemented:

```bash
content-thesis validate-config
```

Validates the structure of `configs/sources.yaml`, `configs/scoring.yaml`, and `configs/platforms.yaml`.

```bash
content-thesis doctor
```

Checks required skill and reference files.

```bash
content-thesis example --output datas
```

Copies the bundled example content thesis package to a local output directory.

```bash
content-thesis feedback --topic "Real Estate Rebound" --views 12000 --completion 38% --comments 240
```

Creates a feedback record skeleton.

Proposed for a future version:

```bash
content-thesis run --today --save datas
```

Collects today's candidates, scores them, selects the top topic, generates a content thesis package, and saves it.

```bash
content-thesis candidates --today --limit 10
```

Lists candidates with scores and verification status.

```bash
content-thesis generate --candidate 3 --formats long-video,toutiao,short-video
```

Generates selected platform variants from a candidate.

## Proposed Output Layout

```text
datas/
  YYYY-MM-DD-topic-slug-content-thesis-package.md
  feedback/
    YYYY-MM-DD-topic-slug-feedback.md
```

## Non-Goals

- No automatic final publishing in v0.2.
- No credential storage.
- No bypassing platform review or terms of service.
- No claim that generated facts are automatically correct.

## Safety Requirements

- Every generated package must include source links.
- Every generated package must include risk boundaries.
- Every publishing workflow must keep a human confirmation step.
