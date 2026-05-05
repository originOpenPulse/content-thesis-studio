# Content Thesis Studio

`content-thesis-studio` is a Codex Skill for building a high-output commentary content workflow.

It turns daily news and public materials into a reusable content thesis, then adapts that thesis into long-form video scripts, short video scripts, articles, carousel copy, social posts, live-stream outlines, podcast outlines, newsletters, and knowledge-base cards.

The core idea is simple:

```text
News Pool
-> Conflict Scoring
-> Content Thesis
-> Multi-Platform Assets
-> Risk Review
-> Feedback Loop
-> Knowledge Base
```

## What It Does

- Collects daily candidate topics from public sources.
- Scores topics by conflict, relevance to ordinary people, factual clarity, depth, and practical value.
- Builds a structured `Content Thesis` before writing any platform-specific content.
- Generates platform-specific variants instead of copying one draft everywhere.
- Adds risk checks for factual uncertainty, exaggerated titles, and unsafe claims.
- Produces a feedback record so every published asset can improve the next one.

## Content Formats

One high-scoring topic can become:

- Long video script for YouTube/Bilibili, 5-8 minutes.
- Short video script for Shorts/Douyin/Video Channels, 60-90 seconds.
- Toutiao-style article, 1200-1800 Chinese characters.
- WeChat/Zhihu long-form essay, 2500-5000 Chinese characters.
- Xiaohongshu/social carousel copy, 6-9 slides.
- Weibo/X/Threads short post with one key opinion and 3-5 points.
- Live-stream outline for 30-60 minutes.
- Podcast outline.
- Newsletter issue.
- Knowledge-base card for future reuse.

## Example Prompts

```text
使用 content-thesis-studio，帮我列 10 个今日候选。
```

```text
使用 content-thesis-studio，自动跑今天一期，生成内容母题包。
```

```text
选 3，生成内容母题包，并保存到 datas 目录。
```

```text
把这条改成 1200 字今日头条文章。
```

```text
根据这些数据复盘：播放 12000，完播率 38%，评论 240，帮我判断是否追更。
```

## Optional CLI

The project includes a lightweight CLI for repository checks and local content-ops utilities.

Install locally:

```bash
python -m pip install -e .
```

Run health checks:

```bash
content-thesis validate-config
content-thesis doctor
```

Copy the bundled example to a local `datas/` directory:

```bash
content-thesis example --output datas
```

Create a feedback record:

```bash
content-thesis feedback --topic "Real Estate Rebound" --views 12000 --completion 38% --comments 240
```

## Repository Structure

```text
content-thesis-studio/
  SKILL.md
  README.md
  LICENSE
  CONTRIBUTING.md
  CODE_OF_CONDUCT.md
  SECURITY.md
  RELEASE_CHECKLIST.md
  pyproject.toml
  .github/
    workflows/
      ci.yml
  configs/
    platforms.yaml
    scoring.yaml
    sources.yaml
  docs/
    CLI_SPEC.md
    DASHBOARD_ROADMAP.md
  examples/
    2026-05-05-real-estate-rebound-content-thesis-package.md
  references/
    benchmark-and-roadmap.md
    content-thesis-template.md
    creator-style.md
    feedback-record-template.md
    operator-manual.md
    pipeline.md
    platform-variant-matrix.md
    source-and-scoring.md
```

## Core References

- [SKILL.md](SKILL.md): Codex Skill entrypoint.
- [pipeline.md](references/pipeline.md): End-to-end workflow.
- [source-and-scoring.md](references/source-and-scoring.md): Source levels, search keywords, scoring rules.
- [content-thesis-template.md](references/content-thesis-template.md): Content thesis template.
- [platform-variant-matrix.md](references/platform-variant-matrix.md): Platform-specific output matrix.
- [feedback-record-template.md](references/feedback-record-template.md): Publishing feedback template.
- [creator-style.md](references/creator-style.md): Commentary structure and safety boundaries.
- [operator-manual.md](references/operator-manual.md): Usage guide.
- [benchmark-and-roadmap.md](references/benchmark-and-roadmap.md): GitHub benchmark and roadmap.

## Future Engineering Layer

The current release is Markdown-first and skill-first, with a small CLI for validation and local workflow utilities. A future implementation can add:

- Config files for sources, scoring, and platforms.
- Local dashboard for topic review, thesis editing, platform variants, and feedback records.
- Optional n8n/Dify workflows for collection, publishing drafts, and data feedback.

See [CLI_SPEC.md](docs/CLI_SPEC.md) and [DASHBOARD_ROADMAP.md](docs/DASHBOARD_ROADMAP.md).

## Safety Principles

- Do not impersonate real creators.
- Do not clone unauthorized voice, image, avatar, or account identity.
- Do not copy public video scripts or published articles.
- Do not present unverified claims as facts.
- Keep facts, inference, and opinion clearly separated.
- Human review is recommended before publishing.

## Status

This is an early but usable skill. It is strongest at:

- Topic selection.
- Conflict scoring.
- Content thesis generation.
- Multi-format content adaptation.

It does not yet provide:

- Built-in platform account login.
- Automatic final publishing.
- Guaranteed factual correctness.
- Legal, financial, medical, or investment advice.

## License

MIT. See [LICENSE](LICENSE).

