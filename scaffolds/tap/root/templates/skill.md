---
name: <skill-name>
title: "<Human-readable title, 5–60 characters>"
description: "<What this skill does and when it should activate.>"
license: MIT
compatibility: "<Required tools, operating systems, or network access.>"
# capabilities: core
# Location: agents/<ns>/skills/<name>/SKILL.md. Omit domains; the directory binds the skill.
# rules:
#   - file(Cargo.toml) content(<keyword>)
#   - content(<keyword>)
#   - match((?i)\b(<verb>|<verb>)\b.{0,30}\b<noun>\b)
---

# <Skill Title>

## Overview

Describe the problem, when the skill applies, and the outcome it should produce.

## Mental model

State the principle that makes the instructions cohere. Omit this section for a
small, purely mechanical skill.

## Rules

- Give actionable instructions.
- Explain non-obvious constraints.
- Use a decision table when behavior changes by situation.

## Examples

Show at least one concrete bad-to-good transformation for non-trivial rules.

## Checklist

- [ ] The requested artifact or decision is complete.
- [ ] Every required validation was performed or marked unverified.
- [ ] The output follows the requested format.

## Live pages

Open the matching page before you quote a current price, limit or rule. Omit this
section when the agent opens no page during the task; sources used to write the
skill go in the pull request.

- <Page the agent must open>: <URL>
