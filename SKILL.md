---
name: content-thesis-studio
description: 一站式生产高频中文现实主义评论内容：自动收集候选新闻、评分排序、生成内容母题、多平台内容资产、风险检查和复盘模板。Use when the user wants to run a commentary content workflow, list 10 candidates, auto-pick high-conflict topics, generate original multi-platform content assets, reduce manual intervention, or build a high-output content operation system.
---

# Content Thesis Studio

## 目标

用一个入口完成“材料 -> 选题 -> 脚本 -> 数字人 -> 发布包”的生产链路。默认减少用户干预：系统先自动抓材料、打分、推荐；用户只在关键节点确认。

## 默认模式

### Auto Mode

当用户说“自动跑今天一期”“帮我做今天的视频”“按流程来”时：

1. 收集今日 10 条候选材料。
2. 自动按冲突性、普通人相关性、事实清晰度、可讲深度、避坑价值打分。
3. 自动选择分数最高的一条。
4. 生成材料卡、核心判断、6 分钟口播稿、数字人提示、YouTube 发布包。
5. 标注事实风险和需要核验的地方。

### Review Mode

当用户说“列 10 个候选”“先给我选题”时：

1. 输出 10 条候选材料，直接带分数和建议。
2. 推荐前 3 条。
3. 用户回复“选 X”后，直接生成完整视频包，不再要求额外打分。

## 工作流

完整流程见 [pipeline.md](references/pipeline.md)。

1. **收集材料**：来源和关键词见 [source-and-scoring.md](references/source-and-scoring.md)。
2. **自动评分**：25 分制，21 分以上优先讲。
3. **生成材料卡**：压缩为事实、冲突、普通人代价、谁获益谁买单。
4. **生成口播稿**：风格和结构见 [creator-style.md](references/creator-style.md)。
5. **生成发布包**：标题、简介、章节、标签、置顶评论。

竞品调研和差异化路线见 [benchmark-and-roadmap.md](references/benchmark-and-roadmap.md)。

## 内容形态

同一条高分材料可以生成多种内容资产：

- **长视频口播**：适合 YouTube/B站，5-8 分钟，讲完整判断链。
- **短视频口播**：适合抖音/视频号/Shorts，60-90 秒，只讲一个强判断。
- **图文文章**：适合今日头条/公众号/知乎，1200-1800 字，段落清晰、证据更稳。
- **长文深度稿**：适合公众号/博客/专栏，2500-5000 字，补背景、数据和案例。
- **图卡/轮播文案**：适合小红书/社媒，6-9 页，一页一个判断。
- **直播提纲**：适合直播或连麦，包含开场、论点、反问、观众互动问题。
- **社媒短帖**：适合 X/微博/Threads，一条核心观点加 3-5 个要点。
- **Newsletter**：适合邮件订阅，选题摘要 + 判断 + 延伸阅读。
- **播客提纲**：适合音频节目，保留口语节奏，但增加段落转场。
- **知识库卡片**：沉淀选题、事实、判断框架，方便以后复用。

## 默认输出

- 今日 10 条候选，含分数和建议
- 自动推荐前 3
- 自动选择或用户选择后的材料卡
- 内容母题卡
- 标题 10 个
- 核心判断
- 30 秒开场
- 6 分钟完整口播稿
- 金句 3 条
- 数字人口播提示
- YouTube 发布包
- 头条/B站适配发布包
- 风险检查
- 次日追踪动作
- 发布后复盘记录模板

## 用户常用口令

```text
使用 content-thesis-studio，帮我列 10 个今日候选。
```

```text
使用 content-thesis-studio，自动跑今天一期，选分数最高的材料并生成 6 分钟数字人口播稿。
```

```text
选 3，直接生成完整视频包。
```

```text
把这条改成今日头条图文版。
```

```text
自动跑今天一期，并给我可发布版本。
```

详细用法见 [operator-manual.md](references/operator-manual.md)。

## 原则

- 不冒充任何真实博主。
- 学习高阶生产能力，输出原创内容。
- 不把未经证实的材料写成事实。
- 没有冲突、没有普通人代价、没有可信来源的材料不讲。
- 默认系统多做一步，用户少做一步。

## 核心模板

生产内容时优先使用：

- [content-thesis-template.md](references/content-thesis-template.md)：内容母题模板。
- [platform-variant-matrix.md](references/platform-variant-matrix.md)：平台变体矩阵。
- [feedback-record-template.md](references/feedback-record-template.md)：发布后复盘模板。

## 还需要持续补齐的能力

- **事实核验**：关键数字、出处、主体、时间必须可追溯。
- **平台适配**：同一条材料默认可转为 YouTube/B站视频稿、今日头条图文稿、短视频口播稿。
- **发布后复盘**：记录标题、选题、完播率、评论争议点，第二天追踪后续。
- **选题库存**：17-20 分材料进入观察池，等待后续事件补强。
- **自动化边界**：可以自动生成草稿和发布包，最终发布建议人工确认。

