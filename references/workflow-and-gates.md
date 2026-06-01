# 服装设计日 Workflow And Gates

## Contents

- 运行原则
- 阶段 0：任务接入
- 阶段 1：调研
- 阶段 2：商品企划与设计企划
- 阶段 3：设计探索
- 阶段 4：设计评审
- 阶段 5：打样
- 阶段 6：内评与订货会
- 阶段 7：品牌与销售赋能
- 交接链路
- 升级规则

## 运行原则

- 按产物分工，而不是按部门分工；每个角色负责一个下游能直接使用的交付物。
- 只有输入互不依赖时才并行。
- 每个阶段结束时，必须输出交接文档或人工确认结果。
- AI 可以推荐方案；商业、品牌、成本和对外发布决策必须由人确认。
- 证据优先于口头结论：使用源图片、表格、PPT 页、PLM 字段、评论记录和样衣照片。

## 阶段 0：任务接入

负责人：设计流程总控 Agent

目标：确认项目背景、产物位置、当前阶段和缺失输入。

输入：
- 季节、品类、业务目标。
- 已有调研文件夹、PPT、MAP、款式文件、样衣照片、PLM 记录。
- 已知约束：价格带、面料、上市时间、渠道、品牌风格。

输出：给下一个 Agent 的任务 brief。

## 阶段 1：调研

资料已具备时可以并行执行。

| Agent | 触发条件 | 输出 |
|---|---|---|
| 调研素材分类 Agent | 已收到线上社媒/付费/搜图图片，或线下门店照片 | ResearchMaterialsClassified |
| 竞品趋势 Agent | 已有竞品品牌清单或市场数据 | CompetitorSignalDetected |

人工确认点：确认标签体系、重点竞品范围和调研缺口。

## 阶段 2：商品企划与设计企划

| Agent | 使用输入 | 输出 |
|---|---|---|
| 商品企划 Agent | 已分类调研和竞品信号 | ProductPlanningDrafted |
| 设计企划 MAP Agent | 商品企划、品牌方向、调研素材 | PlanningMapReady |
| 灵感版/平面排版 Agent | 企划 MAP 和图片素材 | InspirationBoardGenerated |

人工确认点：商品负责人和设计负责人确认价格带、商品层级、主题、品类 MAP、色彩、面料和上市节奏。

## 阶段 3：设计探索

| Agent | 使用输入 | 输出 |
|---|---|---|
| 创意生成 Agent | 企划 MAP 和灵感版 | DesignConceptGenerated |
| 款式融合 Agent | 参考款、元素、面料限制 | StyleFusionProposed |
| 线稿/矢量转译 Agent | 已通过的概念或草图 | TechnicalLineartReady |

人工确认点：设计负责人确认创意方向、原创性和生产可行性后，才能进入评审包装。

## 阶段 4：设计评审

| Agent | 使用输入 | 输出 |
|---|---|---|
| 设计评审/FAB Agent | 设计概念、线稿、企划目标 | ReviewPackageReady |
| 在线评审协同 Agent | 评审包和相关方评论 | ReviewDecisionSubmitted |

人工确认点：评审小组确认改款方向、FAB、搭配逻辑和决策记录。

## 阶段 5：打样

| Agent | 使用输入 | 输出 |
|---|---|---|
| AI 工艺单 Agent | 已确认设计、线稿、面料、尺码、工艺要求 | TechPackSubmitted |
| 样衣审版 Agent | 样衣照片、试穿反馈、版师意见、成本信息 | SampleRevisionApproved |

人工确认点：版师、设计负责人和商品负责人确认样衣修改和 PLM 提交。

## 阶段 6：内评与订货会

| Agent | 使用输入 | 输出 |
|---|---|---|
| 内评/订货会资产 Agent | 已通过款式、MAP、PPT、FAB、样衣照片 | OrderFairKitReady |
| 陈列模拟 Agent | 款式清单、空间/货架规则、色彩/主题约束 | DisplaySimulationReady |

人工确认点：内评确认货盘、订货会材料、产品手册、Pad 图和陈列方向。

## 阶段 7：品牌与销售赋能

| Agent | 使用输入 | 输出 |
|---|---|---|
| 品牌拍摄模板 Agent | 样衣照片、品牌风格、拍摄主题 | ShootTemplateApproved |
| 销售资料 Agent | 最终款式、FAB、品牌图、推广主题 | SalesKitReady |

人工确认点：品牌和销售负责人确认对外模板、文案和渠道素材。

## 交接链路

```text
设计流程总控 Agent -> 调研素材分类 Agent -> 竞品趋势 Agent -> 商品企划 Agent -> 设计企划 MAP Agent
  -> 灵感版/平面排版 Agent -> 创意生成 Agent -> 款式融合 Agent -> 线稿/矢量转译 Agent -> 设计评审/FAB Agent
  -> 在线评审协同 Agent -> AI 工艺单 Agent -> 样衣审版 Agent -> 内评/订货会资产 Agent -> 陈列模拟 Agent -> 品牌拍摄模板 Agent -> 销售资料 Agent
```

## 升级规则

- 如果缺少必要输入，必须输出缺失输入清单，不能编造事实。
- 如果同一任务 3 次质检仍不通过，升级给设计流程总控 Agent，由其拆分任务或重新分配。
- 如果 AI 输出与品牌、成本、法务或生产约束冲突，必须停在人工确认点。
- 如果两个相关方意见冲突，在线评审协同 Agent 记录双方观点，并要求指定决策人。
