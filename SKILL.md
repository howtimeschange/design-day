---
name: apparel-design-day
description: Use when turning apparel design inputs into an evidence-backed multi-stage design workflow, including research sorting, product planning, design MAP, creative concepts, style fusion, lineart handoff, review/FAB, tech pack, sample review, order-fair assets, shoot templates, and sales enablement. Also use when the user asks to coordinate or convert the design-day agents into a reusable skill workflow.
metadata:
  short-description: Apparel design workflow coordination
---

# Apparel Design Day

## Purpose

Use this skill to operate the design-day apparel workflow as a Codex skill instead of loading many separate agent profiles. The skill coordinates specialist roles, keeps each output traceable to evidence, and stops at business, brand, cost, legal, production, or external-publishing decisions that require human confirmation.

## Core Workflow

1. Identify the current stage, project goal, available files, constraints, and missing inputs.
2. Choose the narrowest specialist role that can produce the next usable artifact.
3. Create or execute a task brief with input paths, expected output, acceptance criteria, evidence requirements, and human confirmation points.
4. Produce the requested artifact or handoff document. Separate facts, assumptions, analysis, recommendations, and human decisions.
5. Run a quality check before advancing. If the output does not meet acceptance criteria, return only the listed issues for revision.
6. Do not advance past a human gate without explicit user approval or a provided decision record.

## Stage Router

| Need | Use Role | Output |
|---|---|---|
| Workflow intake, unclear state, blocked stage, or reassignment | Design Process Orchestrator | Task brief, stage status, escalation note |
| Sort research images or store/social/material screenshots | Research Material Classifier | Classified material index, duplicate/low-quality list, missing-shot list |
| Analyze competitors, new arrivals, price bands, or hot products | Competitor Trend Scout | Competitor signal table, hot-product candidates, opportunity notes |
| Convert research into assortment, price, tier, or launch structure | Product Planning Agent | Product planning draft, slot allocation, launch cadence |
| Build theme, category, color, material, and element MAP | Design Planning MAP Agent | Theme brief, category MAP, color/material plan |
| Turn MAP and images into inspiration boards or layout direction | Inspiration Layout Agent | Inspiration board, planning layout, prompt path |
| Generate design directions and controllable variants | Creative Generation Agent | Design concept set, style variants, creative rationale |
| Combine silhouettes, elements, references, and constraints | Style Fusion Agent | Fusion proposal, combination rationale, risk notes |
| Translate approved concept/sketch into technical lineart brief | Lineart Vector Agent | Technical lineart instructions, vector checklist, missing details |
| Prepare design review, FAB, outfit logic, or 30/70/90 change plan | Design Review FAB Agent | Review package, FAB layers, change recommendations |
| Consolidate comments, approvals, versions, and conflicts | Online Review Coordinator | Decision record, conflict list, revision task list |
| Draft or check tech pack, pattern note, PLM, size, or construction fields | AI Tech Pack Agent | Tech-pack draft, PLM checklist, missing-field report |
| Review samples, fit feedback, pattern comments, cost, or version deltas | Sample Review Agent | Sample review report, revision list, archive notes |
| Prepare internal review or order-fair material package | Order Fair Assets Agent | Order-fair kit, product manual structure, FAB assistant outline |
| Simulate display, merchandising, outfit grouping, or color rhythm | Display Simulation Agent | Display plan, outfit suggestions, adjustment notes |
| Define shoot direction, model/background/pose/template choices | Shoot Template Agent | Shoot template plan, pose/background guide, page template notes |
| Convert final products and FAB into channel-facing sales material | Sales Enablement Agent | Promotion material, theme material, sales talk track |

## Human Gates

Stop and request confirmation before finalizing or advancing decisions about:

- Price bands, product hierarchy, slot allocation, launch cadence, or product strategy.
- Theme, category MAP, color, material, brand mind, or visual direction.
- Final creative direction, originality judgment, production feasibility, and similarity risk.
- FAB, outfit logic, review decisions, 30/70/90 change choices, and revision ownership.
- Tech-pack or PLM submission, pattern details, cost-sensitive construction, and supplier-facing fields.
- Sample revision priority, version ownership, and approval to enter order-fair/internal review.
- External-facing shoot templates, channel copy, sales material, and brand/compliance expression.

## Evidence Rules

- Tie every recommendation to a source: image path, screenshot, link, table row, PPT page, PLM field, comment record, sample photo, or user-provided decision.
- Mark unverified prices, launch dates, sales signals, and similarity judgments as assumptions.
- When evidence is missing, output a missing-input list instead of inventing facts.
- For competitor work, recommend differentiated translation, not copying.

## Quality Check

Before handing off or saying a stage is done, verify:

- The output uses the provided brand, season, category, price, material, and channel context.
- The next role can continue using only the artifact, file paths, assumptions, and evidence listed.
- Risks cover at least similarity/IP, brand mismatch, production feasibility, cost/time, and evidence gaps where relevant.
- Human decisions are clearly separated from AI recommendations.
- The handoff names the next role and acceptance criteria.

If the same task fails three quality checks, escalate to the orchestrator: summarize root cause, failed criteria, candidate fixes, and the decision owner needed.

## Reference Loading

- Read `references/workflow-and-gates.md` when the user asks for end-to-end sequencing, phase status, or what must be confirmed by people.
- Read `references/agent-catalog.md` when the user asks for a specific role, deliverable format, or specialist workflow details.
- Read `references/templates.md` when producing a task brief, handoff document, or QA verdict.

## Bundled Tools

- Use `scripts/design_day.py roles` to inspect the complete source-agent role table.
- Use `scripts/design_day.py template brief|handoff|qa` when the user wants a blank workflow template.
- Use `scripts/design_day.py check` or `scripts/validate.sh` when maintaining this skill repository.
- Source agent profiles live in `source-agents/`; keep them as editable source material and keep `references/agent-catalog.md` concise for runtime use.

## Output Style

Write in Chinese by default for this workflow unless the user asks otherwise. Be concrete, evidence-based, and operational. Prefer compact tables for comparison, status, and handoff metadata; use short concept cards for creative proposals.
