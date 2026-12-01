---
name: uneed-submission
title: "Uneed Listing and Submission"
description: "Prepare a Uneed listing from the launch kit, check for an existing product and guide submission through the official form with the maker's approval."
license: Apache-2.0
capabilities: uneed-research browser
rules:
  - match((?i)\b(submit|list|publish|launch|schedule|reschedule)\s+(?:(?:my|our|this|the|a|an)\s+(?:developer\s+)?(?:product|tool|app|startup|listing|submission|draft|launch|sdk|cli)\s+|it\s+)?(?:on|to)\s+uneed\b)
  - match((?i)\b(prepare|draft|create|edit|update|review|submit|schedule)\s+(?:(?:my|our|this|the|a|an)\s+)?uneed\s+(submission|listing|draft|launch draft)\b)
  - match((?i)\b(prepare|draft|create|edit|update|review)\s+(?:(?:my|our|this|the|a|an)\s+)?(submission|listing|draft)\s+(for|on)\s+uneed\b)
---

## Overview

Turn the selected Uneed channel into a submission. The directory MCP reads public listings; the maker’s official web form handles submission. A request for copy produces a local draft, not an account change.

## Procedure

1. Start from the launch kit: canonical product URL, name, one-line benefit, audience, description, pricing, category or tags, and approved visuals. Flag missing facts instead of inventing them. Look up the URL or product name with the Uneed research tools; if it already exists, verify ownership and the intended update rather than submitting a duplicate.
2. Use [Uneed’s submission form](https://www.uneed.best/submit-a-tool). It starts with the product URL. Review any imported text and images against the kit; if the import fails, prepare the fields manually. Don't send the URL to start an import unless the maker requested work in the account.
3. Default to the free waiting line for a zero-budget plan. Read the current choices in the form: a place in line is not a launch date. If the requested date requires a paid option, show the price and trade-off; leave checkout to the maker.
4. Before submitting, show the exact listing, route, cost and timing. Get the maker’s explicit approval of that version. If signed out or the form cannot be operated, return the paste-ready fields and the form link.

## Checklist

Report prepared, submitted to the waiting line, scheduled or live only as the form confirms. Record the receipt or public listing URL if available; never promise a homepage feature.
