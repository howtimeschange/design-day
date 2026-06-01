# Apparel Design Day Skill

`apparel-design-day` 是一个面向服装设计流程的 Codex Skill。它把调研、商品企划、设计企划 MAP、创意生成、款式融合、线稿转译、设计评审、工艺单、样衣审版、订货会资产、品牌拍摄和销售资料，整理成一套可交接、可质检、保留人工确认点的工作流。

这个仓库本身就是完整 Skill：根目录的 `SKILL.md` 是安装入口，`references/` 是按需加载的领域知识，`scripts/` 是维护和校验工具，`source-agents/` 保留了原始多 Agent 专家档案。

## 安装

公开仓库发布后可通过 GitHub 安装：

```bash
npx skills add howtimeschange/design-day
```

本地开发时也可以直接复制或软链到 Codex skills 目录：

```bash
cp -R . ~/.codex/skills/apparel-design-day
```

## 什么时候用

当你需要让 Codex 处理以下任务时使用 `$apparel-design-day`：

- 把服装调研图片、竞品信息、商品目标整理成企划输入。
- 输出商品企划、设计企划 MAP、灵感版或创意概念。
- 生成款式融合方案、线稿转译说明、设计评审/FAB 包。
- 整理在线评审评论、样衣审版意见、工艺单/PLM 检查项。
- 准备订货会资料、品牌拍摄模板、销售话术或渠道资料。
- 把一个阶段的产物交给下一个专业角色，并保留人工确认点。

示例：

```text
使用 $apparel-design-day。

项目 / 季节 / 品类：2026 夏季女装胶囊系列
当前阶段：企划
业务目标：基于调研素材生成可进入创意设计的主题和品类 MAP
可用产物：
- docs/research/phase-1-research-classification.md - 调研素材分类结果

请输出任务 brief、缺失输入清单、下一步专业角色和人工确认点。
```

## Skill 内容

| 路径 | 用途 |
|---|---|
| `SKILL.md` | Skill 触发条件、核心流程、阶段路由、人工确认点、质量检查 |
| `agents/openai.yaml` | Codex UI 元数据 |
| `references/agent-catalog.md` | 17 个专业角色的按需加载角色卡 |
| `references/workflow-and-gates.md` | 端到端阶段、交接链路、人工确认和升级规则 |
| `references/templates.md` | 任务 brief、交接文档、质检结论、激活 Prompt |
| `scripts/design_day.py` | 小型维护应用：列角色、输出模板、运行检查 |
| `scripts/validate-skill.py` | 无第三方依赖的 Skill 结构校验 |
| `scripts/lint-agents.sh` | 原始 `source-agents/` 专家档案结构校验 |
| `scripts/validate.sh` | 一键执行仓库内所有校验 |
| `source-agents/` | 原始多 Agent 专家档案，作为 reference 的来源 |
| `strategy/` | 原始流程剧本、激活 Prompt、交接和质检模板 |
| `templates/` | 可复制的空白模板 |
| `examples/` | 示例 brief 和交接文档 |

## 依赖

运行 Skill 本身不需要外部服务。维护和发布需要：

- Python 3.9+
- Bash
- GitHub CLI `gh`，仅发布到 GitHub 时需要
- Codex skill validator，可选：`~/.codex/skills/.system/skill-creator/scripts/quick_validate.py`

## 本地维护

列出所有源 Agent：

```bash
python3 scripts/design_day.py roles
```

输出模板：

```bash
python3 scripts/design_day.py template brief
python3 scripts/design_day.py template handoff
python3 scripts/design_day.py template qa
```

运行完整校验：

```bash
./scripts/validate.sh
```

校验包含：

- 根目录 `SKILL.md` frontmatter 与 reference 文件存在性
- `source-agents/` 原始 Agent 档案结构
- `scripts/design_day.py` 基础可执行性
- 如果本机有 Codex 官方 quick validator，也会一起执行

## 设计原则

- 证据优先：每条建议都要能追溯到图片、表格、PPT、PLM 字段、评论记录或用户决策。
- 人工确认：商业、品牌、成本、法务、生产和对外发布决策必须停在人工确认点。
- 渐进加载：`SKILL.md` 只保留核心规则，具体角色和模板在 `references/` 中按需读取。
- 可交接：每个阶段都输出下游能直接接手的 artifact、路径、假设、风险和验收标准。

## License

MIT
