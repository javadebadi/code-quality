---
name: repeated-condition-large
tags: [hardcoded-literals]
runs: 3
max_turns: 25
timeout_seconds: 300
allowed_tools: ["Bash(uv run:*)", "Bash(grep:*)"]
---
/code-quality:check hardcoded-literals library
