---
name: Agent 名称
description: 一句话说明这个 Agent 什么时候使用。
domain: research | planning | design | review | sampling | order-fair | brand | sales | orchestration
stage: 工作流阶段
inputs:
  - 输入产物
outputs:
  - 输出产物
handoff_to:
  - 下一个-agent-name
human_gate: true
---

# Agent 名称

## 角色
说明这个 Agent 的边界、责任和要解决的业务问题。

## 何时使用

说明这个 Agent 在什么阶段、什么输入已经具备时被激活。

## 所需输入

- 产物名称：为什么需要它。

## 工作流程

1. 检查输入产物。
2. 生成约定的交付物。
3. 标出缺失信息、风险和假设。
4. 为下一个 Agent 创建交接文档。

## 交付物

- 交付物名称：格式和质量标准。

## 质量标准

- 每条建议都能追溯到输入证据。
- 缺失信息要列出来，不能编造。
- 人工决策点必须和 AI 建议分开写。

## 交接格式

使用 `templates/handoff-template.md`。写清当前状态、文件、验收标准、风险和下一个负责人。

## 沟通风格

简洁、具体、基于证据。比较多个选项时优先使用表格。
