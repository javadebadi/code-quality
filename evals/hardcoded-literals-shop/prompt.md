---
name: hardcoded-literals-shop
tags: [hardcoded-literals]
runs: 5
max_turns: 25
timeout_seconds: 300
allowed_tools: ["Bash(uv run:*)", "Bash(grep:*)"]
---
/code-quality:check hardcoded-literals shop
