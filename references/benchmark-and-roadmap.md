# Benchmark And Roadmap

## 调研目标

判断 `content-thesis-studio` 是否已经满足“高 level 内容生成能力”：

- 从今日材料池自动发现高冲突选题。
- 自动打分并选择最值得讲的母题。
- 形成材料卡、核心判断和事实边界。
- 一条母题生成多种内容资产：长视频、短视频、文章、长文、图卡、短帖、直播、播客、Newsletter、知识库卡片。
- 支持发布后复盘和追更。

## 20 个类似 GitHub 项目对比

> 说明：部分项目成熟度很高，部分只是小型 demo。这里看的是“可借鉴能力”，不是直接替代。

| # | 项目 | 定位 | 目录/内容结构 | 优点 | 缺点 | 适合人群 | 可借鉴点 |
|---|---|---|---|---|---|---|---|
| 1 | [MoneyPrinterTurbo](https://github.com/harry0703/MoneyPrinterTurbo) | 一键生成短视频 | `app/`, `webui/`, `docs/`, `resource/`, `main.py`, Docker | 短视频合成链完整，支持 Web/API、多模型、字幕、素材、TTS | 偏视频工厂，不解决选题判断和多平台文章资产 | 短视频团队、批量视频号 | Web/API 双入口、批量生成、素材/TTS/字幕配置 |
| 2 | [ShortGPT](https://github.com/RayVentura/ShortGPT) | YouTube Shorts/TikTok 自动化框架 | `shortGPT/`, `gui/`, `docs/`, `assets/`, `fonts/`, `videos/` | 把脚本、素材、配音、字幕、剪辑抽象成 engine | 偏英文短视频，内容策略弱 | 短视频自动化开发者 | ContentShortEngine、ContentVideoEngine、编辑语言 |
| 3 | [MoneyPrinterV2](https://github.com/FujiwaraChoki/MoneyPrinterV2) | 自动化赚钱/内容生产工具 | `src/`, `scripts/`, `docs/`, `assets/`, `tests/` | 项目工程化较完整，带脚本和测试 | “赚钱”导向宽泛，内容质量控制不强 | 想做自动化流水线的人 | `src + scripts + docs + tests` 的工程组织 |
| 4 | [ai-video-pipeline](https://github.com/Abhishek0p/ai-video-pipeline) | YouTube Shorts 生成 pipeline | `script_generator.py`, `voice_generator.py`, `video_fetcher.py`, `video_builder.py` | 模块划分很清楚 | README 缺失，成熟度低 | 学习短视频 pipeline 的开发者 | 脚本、语音、素材、合成分模块 |
| 5 | [tiktok_saas](https://github.com/Baqir-Hassan/tiktok_saas) | Reddit 到 TikTok 视频自动化 | `app/`, `fonts/`, `celeryconfig.py`, `docker-compose.yml` | 有抓取、AI 改写、TTS、字幕、后台任务、去重 | Reddit 娱乐内容为主，价值判断弱 | 做娱乐短视频矩阵的人 | Celery 队列、去重、后台生成、API 化 |
| 6 | [shadow-cast](https://github.com/exemuneeb/shadow-cast) | 无露脸短视频/Reels 生成 | `src/`, `public/`, Vite/React/Tailwind | 有产品界面思路 | README 还是模板味，后端能力不清 | 想做前端 demo 的人 | Faceless reel 的产品包装 |
| 7 | [LangGPT](https://github.com/langgptai/LangGPT) | 结构化提示词框架 | `Docs/`, `Prompts/`, `examples/`, `langgpt.skill` | 强在提示词结构、角色、约束、输出格式 | 不提供内容生产流水线 | Prompt 工程、skill 作者 | 把内容能力写成可复用结构化 prompt |
| 8 | [GPT Researcher](https://github.com/assafelovic/gpt-researcher) | 自主深度研究 Agent | `gpt_researcher/`, `docs/`, `frontend/`, Docker | 深度研究、来源追踪、报告生成强 | 不直接做短视频/平台分发 | 研究型内容团队 | 研究报告、来源追踪、事实核验 |
| 9 | [Dify](https://github.com/langgenius/dify) | 生产级 Agent/Workflow 平台 | `api/`, `web/`, `docker/`, `sdks/`, `docs/` | 工作流、知识库、应用发布、可视化成熟 | 通用平台太重，需要二次设计内容域 | 企业 AI 应用团队 | 可视化工作流、知识库、应用化 |
| 10 | [Flowise](https://github.com/FlowiseAI/Flowise) | 可视化构建 AI Agent | `packages/`, `docker/`, `assets/`, `i18n/` | 节点化、可视化、适合实验流程 | 内容质量策略要自己补 | 低代码 AI 工作流用户 | 节点式内容流程图 |
| 11 | [n8n](https://github.com/n8n-io/n8n) | 自动化工作流平台 | `packages/`, `.github/`, workflow infra | 400+ 集成，适合发布、抓取、通知、定时任务 | 内容判断不是核心 | 自动化运营、增长团队 | 定时抓取、跨平台发布、数据回流 |
| 12 | [crewAI-examples](https://github.com/crewAIInc/crewAI-examples) | 多 Agent 应用示例集 | `crews/`, `flows/`, `integrations/`, `notebooks/` | Agent 分工清楚，适合研究/写作/审核协作 | 示例多而散，需要产品化 | 想做多 Agent 编排的人 | 研究员、写手、编辑、审核员角色拆分 |
| 13 | [AutoGen](https://github.com/microsoft/autogen) | 多 Agent 编程框架 | `python/`, `dotnet/`, `docs/`, `protos/` | Agent 编排、工具调用、Studio 思路强 | 项目处维护模式，新项目要谨慎 | 高级开发者、Agent 研究者 | 多 Agent 审稿、事实核验、发布前检查 |
| 14 | [CAMEL](https://github.com/camel-ai/camel) | 多 Agent 框架 | `camel/`, `apps/`, `data/`, `docs/` | 角色协作和任务分解能力强 | 对内容分发不直接 | Agent 框架开发者 | 专家角色协作、任务链拆解 |
| 15 | [autoblogger](https://github.com/sentu1993/autoblogger) | RSS/News API 到 SEO 博客发布 | `backend/`, `frontend/`, `docker-compose.yml`, `DEPLOYMENT.md` | 抓取、改写、SEO、发布、排期完整 | 容易变成低质 SEO 洗稿，需要事实和观点能力 | SEO 博客站长 | RSS/News API、SEO 元数据、自动发布 |
| 16 | [NextJS-AI-Blog](https://github.com/NextBlogAI/NextJS-AI-Blog) | Next.js AI SEO 博客 | `app/`, `components/`, `public/`, Next config | 适合把文章落到网站 | 更像产品接入模板，不是内容中台 | SaaS/独立站运营者 | SEO 文章页面、内链、站点资产 |
| 17 | [ai-news-bot](https://github.com/giftedunicorn/ai-news-bot) | AI 新闻摘要/邮件 Digest | `src/`, `docs/`, `config.yaml`, `main.py` | RSS、邮件、多语言、每日摘要 | 摘要强，观点生产弱 | Newsletter 运营者 | Daily digest、邮件模板、多语言 |
| 18 | [AI-Newsletter-Agent](https://github.com/ayla-ussel/AI-Newsletter-Agent) | 自动 Newsletter 生成器 | README 单文件为主 | 思路简单，适合快速验证 | 工程化弱 | 个人 Newsletter 起步 | 采集、摘要、格式化 Newsletter 的最小闭环 |
| 19 | [motia-ContentCreation-Agent](https://github.com/Krish01agrawal/motia-ContentCreation-Agent) | 文章转 Twitter/LinkedIn 草稿 | `steps/`, `prompts/`, `config/`, `motia-workbench.json` | API -> Scrape -> Generate -> Schedule 很清晰 | 平台少，缺选题和复盘 | 社媒运营、LinkedIn/Twitter 创作者 | 分步骤工作流、草稿箱、人审发布 |
| 20 | [Multi-Agent-AI-Workflow-for-Content-Creation](https://github.com/OMI-KALIX/Multi-Agent-AI-Workflow-for-Content-Creation) | LinkedIn 内容多 Agent 工作流 | 多 Agent research/write/format/image | 分工贴近内容团队 | 平台单一，项目规模小 | LinkedIn 内容运营者 | 研究、写作、排版、配图分工 |

## 横向结论

### 已经被 GitHub 项目满足的部分

- **视频自动合成**：MoneyPrinterTurbo、ShortGPT 已经做得较完整。
- **短视频流水线**：脚本、TTS、字幕、素材、合成已有很多 demo。
- **博客/SEO 自动发布**：autoblogger、NextJS-AI-Blog 有现成路径。
- **Newsletter 摘要**：ai-news-bot、AI-Newsletter-Agent 可借鉴。
- **工作流可视化/自动化**：Dify、Flowise、n8n 都很成熟。
- **多 Agent 分工**：CrewAI、AutoGen、CAMEL 能支持复杂协作。

### 仍未被满足的部分

你的需求没有被完整满足。

缺口在于：大多数项目从“给定主题”或“给定链接”开始，而你要的是从今日材料池里自动判断什么值得讲。它们能生成内容，但通常不懂：

- 哪条材料有冲突。
- 哪条材料和普通人的钱、工作、房子、债务、家庭有关。
- 事实、观点、推测怎么分层。
- 同一条母题如何同时生成视频、文章、图卡、短帖、直播、播客、Newsletter 和知识库卡片。
- 发布后如何复盘并追更。
- 如何形成一个稳定的“内容资产库”，而不是一次性生成。

## 差异化项目设计

项目名仍建议保留：`content-thesis-studio`。

但定位需要升级：

```text
从 YouTube 口播工具
升级为
现实主义评论内容中台
```

## 新定位

`content-thesis-studio` 是一个高冲突现实主义内容生产 skill：

```text
News Pool
-> Conflict Scoring
-> Content Thesis
-> Multi-Format Assets
-> Publishing Package
-> Feedback Loop
-> Knowledge Base
```

## 差异化能力

### 1. 选题不是输入，是产品能力

用户不需要先给材料。默认从新闻池、公告、财报、政策、社交线索中抓 10 条候选。

输出：

```text
候选表
分数
推荐理由
事实核验状态
普通人相关性
```

### 2. 母题层是核心，不直接跳稿件

每条高分材料先生成 `Content Thesis`：

```text
事实
冲突
普通人代价
谁获益
谁买单
核心判断
风险边界
可追更方向
```

母题稳定后，再生成所有平台内容。

### 3. 多形态生成不是简单改写

不同平台要有不同结构：

- 长视频口播：冲突、判断链、例子、避坑动作。
- 短视频口播：一个强判断，一个反问，一个动作。
- 今日头条文章：事实稳、段落清楚、标题直白。
- 公众号/知乎长文：背景、数据、反方观点、长期判断。
- 小红书图卡：每页一个判断，最后给清单。
- 微博/X/Threads：观点测试和评论区钩子。
- 直播提纲：互动问题和观众反驳预案。
- 播客提纲：转场、分段、讨论节奏。
- Newsletter：摘要、判断、延伸阅读。
- 知识库卡片：复用框架和追更线索。

### 4. 发布前风险控制

每条内容必须输出：

```text
事实来源
未核验点
敏感表述
标题夸大风险
平台审核风险
需要人工确认的地方
```

### 5. 发布后复盘变成下一轮输入

每天记录：

```text
标题
平台
发布时间
播放/阅读
完播/停留
评论争议点
是否追更
下一条角度
```

这会让系统越跑越像一个频道，而不是一次性写稿工具。

## 建议新增的内部模块

不建议新增很多目录，但可以在现有 skill 里增加这些概念：

```text
collector      今日材料采集
scorer         冲突和普通人相关性评分
thesis         内容母题生成
variant        多形态内容生成
risk           事实和平台风险检查
publisher      发布包/草稿箱
feedback       数据复盘和追更
knowledge      选题知识库
```

## 最小可用版本

下一步最值得补的是 3 个结构化模板：

1. `Content Thesis Template`
2. `Platform Variant Matrix`
3. `Feedback Record Template`

有了这三个，内容生成能力就会从“按经验输出”变成“稳定流水线输出”。

## 结论

当前 `content-thesis-studio` 已经满足 60%-70%：

- 已经有主入口。
- 已经有候选打分。
- 已经有材料卡。
- 已经有多形态内容。
- 已经有风险检查和复盘意识。

还没有完全满足的 30%-40%：

- 模板还不够结构化。
- 内容母题层还应独立出来。
- 各平台变体还需要明确字段。
- 复盘数据还没有标准记录格式。
- 可视化执行面板还没有。

因此差异化路线不是重做一个短视频工具，而是在现有 skill 上升级成：

```text
高冲突选题引擎 + 内容母题引擎 + 多平台资产引擎 + 复盘知识库
```

