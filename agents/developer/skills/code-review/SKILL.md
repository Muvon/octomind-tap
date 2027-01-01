---
name: code-review
title: "Code Review Checklist for Pull Requests"
description: "Review a pull request, branch, commit or diff: read the code around it, confirm each finding, report only real problems. Use for any code review."
license: Apache-2.0
compatibility: "Language-agnostic. Applicable to any software project using pull requests."
rules:
  - match((?i)\breview\b.{0,30}\b(pull\s+request|PR|diff|patch|merge\s+request)\b)
  - match((?i)\breview(ing)?\s+((all|of|my|this|the|our|these|those|last|latest|current|recent|local|uncommitted|staged|unstaged|two|three|\d+)\s+)*([\w./-]+\s+branch|branch|commits?|changes?|changeset)\b)
  - match((?i)\b(code\s+review|review\s+(my|this|the|our)\s+code)\b)
  - match((?i)\b(deep|in-?depth|multi.?angle|thorough)[\s-]+((code|PR|security|design)[\s-]+)?review\b)
  - match((?i)\bcheck\s+(my|this|the|our)\s+(PR|pull\s+request|diff|branch|commits?|changes?)\s+for\b)
---

## Overview

This skill covers a code review by one reviewer: how to look, what to check, what to leave out, how to write feedback and how to receive it. A useful review reports a few real problems. A false finding costs the author time and makes them skip the next one.

## Instructions

### Method

1. Read the diff, then the code around it: the whole changed function, its callers, and the tests that cover it. Many bugs sit where unchanged code meets the change.
2. Judge what the code does, not what the PR description or a comment says it does.
3. Go through the checklist below. Skip sections the change doesn't touch.
4. Try to disprove each finding. Reopen the file at that line, name the input or state that triggers the problem, and look for a guard, caller or test that already prevents it. Drop a finding you can't show in the current code. When a doubt matters and only the author can settle it, ask a `question`.
5. Report what remains, most serious first. When nothing remains, say so.

### What to leave out

- Problems in code the change neither touches nor affects. Name a serious one in one line at the end.
- Risks whose trigger you can't name. Keep a rare one that can lose data or money or let someone past access control.
- Style that a formatter or linter enforces, or that the codebase already uses.
- Another library or pattern that fixes no problem in the change.

### When to go deeper

This review is enough for most changes. Load the `code-review-lenses` skill as well only when the change alters how authentication or permissions, secrets or cryptography, payment processing, state shared between threads or tasks, or data migration or deletion works, or when you can't read all of it in one pass. A renamed variable or a log text in such code doesn't need it. Use only the lenses that fit, and that skill's finding format.

### Reviewer Checklist

#### Correctness
- [ ] Does the code do what the PR description says?
- [ ] Are edge cases handled (empty input, null, overflow, concurrent access)?
- [ ] Are error paths handled and errors propagated correctly?
- [ ] Are there any obvious logic bugs or off-by-one errors?

#### Design
- [ ] Is the change the right approach, or is there a simpler solution?
- [ ] Does it follow existing patterns in the codebase?
- [ ] Is the scope appropriate — does it do one thing?
- [ ] Do new abstractions solve a concrete problem? Inspect actual callers and flag needless indirection, especially a wrapper around small one-use logic. Call-site count alone doesn't justify extraction.

#### Readability
- [ ] Are names clear and intention-revealing?
- [ ] Is complex logic explained with comments (the why, not the what)?
- [ ] Is the code easy to follow without needing to trace through many files?

#### Tests
- [ ] Are new behaviors covered by tests?
- [ ] Do tests test behavior, not implementation details?
- [ ] Are failure cases tested, not just the happy path?

#### Security
- [ ] Is untrusted input validated, and does it stay out of query/command/path/template sinks?
- [ ] Are secrets/credentials handled safely (not logged, not hardcoded)?
- [ ] Are permissions/authorization checks in place on every new entry point?
- [ ] Do error paths fail closed (deny on exception, no stack traces or internals in responses)?

#### Dependencies and supply chain
- [ ] Does every new package exist on its registry, under the exact intended name? AI-suggested names are sometimes hallucinated, and attackers register them (slopsquatting).
- [ ] Is it maintained, license-compatible, and pinned through the lockfile?
- [ ] Could a few lines of code, the stdlib, or an existing dependency replace it?

#### Performance
- [ ] Are there any obvious N+1 queries or unnecessary allocations in hot paths?
- [ ] Is caching used appropriately?

### Giving Feedback

Be specific: point to the exact line and explain the concern.

Label every comment with [Conventional Comments](https://conventionalcomments.org/): `<label> [decorations]: <subject>`, then optional discussion.
- Labels: `praise`, `nitpick`, `suggestion`, `issue`, `todo`, `question`, `thought`, `chore`, `note`
- Decorations: `(blocking)`, `(non-blocking)`, `(if-minor)` — e.g. `issue (blocking): …` for a must-fix, `nitpick (non-blocking): …` for taste

Be constructive: suggest an alternative, don't just say "this is wrong." Pair each `issue` with a concrete fix or a question.

Praise sincerely with `praise:` when something is genuinely good — one specific line, not filler.

Respond fast: acknowledge a review request within one business day, even if the full review comes later. Slow reviews push authors toward bigger, riskier PRs.

AI-written code gets the same bar as human code: verify that every API, flag, and config key it uses actually exists in the pinned version.

### Receiving Feedback

- Don't take it personally — the review is about the code, not you
- Ask for clarification if a comment is unclear
- Respond to every comment (resolve, fix, or explain why you disagree)
- If you disagree, explain your reasoning — the reviewer may have missed context

### PR Size Guidelines

Google's engineering practices: about 100 lines is usually a reasonable change, 1000 lines is usually too large, and spread matters — 200 lines in one file can be fine while the same 200 across 50 files is not. Split refactors from behavior changes, and stack dependent PRs instead of growing one.

Large PRs get shallow reviews. Smaller PRs get better feedback faster.

## Examples

### Good feedback comment

```
issue (blocking): This function panics on empty input (line 42). The
`unwrap()` on `items.first()` will crash if the slice is empty. Consider
returning `Option<T>` or checking `items.is_empty()` first.
```

### Bad feedback comment → fix it

```
# Bad
This is wrong.
Why did you do it this way?

# Good
suggestion (non-blocking): Using a HashMap here would reduce lookup from
O(n) to O(1). Since this runs on every request, it may be worth the memory.
```

### PR description template

```markdown
## What
Brief description of the change.

## Why
The problem this solves or the feature this adds.

## How
Key implementation decisions and trade-offs.

## Testing
How you verified this works.
```
