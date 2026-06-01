#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
AGENTS_DIR="$ROOT_DIR/source-agents"

required_frontmatter_keys=(
  "name:"
  "description:"
  "domain:"
  "stage:"
  "inputs:"
  "outputs:"
  "handoff_to:"
  "human_gate:"
)

required_sections=(
  "## 角色"
  "## 何时使用"
  "## 所需输入"
  "## 工作流程"
  "## 交付物"
  "## 质量标准"
  "## 交接格式"
  "## 沟通风格"
)

failures=0

while IFS= read -r file; do
  rel="${file#$ROOT_DIR/}"

  if [[ "$(sed -n '1p' "$file")" != "---" ]]; then
    echo "失败 $rel: 缺少 frontmatter 起始分隔符"
    failures=$((failures + 1))
    continue
  fi

  delimiter_count="$(grep -c '^---$' "$file" || true)"
  if [[ "$delimiter_count" -lt 2 ]]; then
    echo "失败 $rel: 缺少 frontmatter 结束分隔符"
    failures=$((failures + 1))
  fi

  for key in "${required_frontmatter_keys[@]}"; do
    if ! sed -n '1,40p' "$file" | grep -q "^$key"; then
      echo "失败 $rel: 缺少 frontmatter 字段 $key"
      failures=$((failures + 1))
    fi
  done

  for section in "${required_sections[@]}"; do
    if ! grep -q "^$section$" "$file"; then
      echo "失败 $rel: 缺少章节 $section"
      failures=$((failures + 1))
    fi
  done

  if ! grep -q '^# ' "$file"; then
    echo "失败 $rel: 缺少 H1 标题"
    failures=$((failures + 1))
  fi
done < <(find "$AGENTS_DIR" -type f -name '*.md' | sort)

if [[ "$failures" -gt 0 ]]; then
  echo "Agent 结构校验失败，共 $failures 个问题。"
  exit 1
fi

echo "Agent 结构校验通过。"
