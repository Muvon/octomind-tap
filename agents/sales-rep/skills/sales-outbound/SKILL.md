---
name: sales-outbound
title: "Cold Outreach: Email, LinkedIn and Call Rewrites"
description: "Rewrite cold emails, LinkedIn messages and call openers, audit them against named frameworks, and plan cadences. Use when outreach gets no replies."
license: Apache-2.0
compatibility: "Environment-independent. Web search and page fetch help with account and persona research."
capabilities: webfetch variety
rules:
  - match((?i)\b(rewrite|improve|write|review|audit|fix|tighten)\b.{0,30}\b(cold (email|call|outreach|message)s?|icp|targeting)\b)
  - match((?i)\bcold (emails?|calls?|messages?)\b|\bcold outreach\b.{0,40}\b(sequence|emails?|messages?|script)\b)
  - match((?i)\bsubject\s+lines?\b) match((?i)\b(cold|outbound|prospecting|first[- ]touch)\b)
  - match((?i)\b(follow-?up|touch|touches)\b.{0,40}\b(sequence|cadence)\b|\b\d+-touch\b|\b(cold|outbound)\b.{0,15}\b(sequence|cadence|call opener|script)s?\b)
  - match((?i)\blinkedin\b.{0,40}\b(message|outreach|connect\w*|note|pitch|script)s?\b)
  - match((?im)(?:^|[.!?:;]\s+|\b(?:please|then|and|can you|could you|to|should|need to|needs to|want to|ready to|go ahead and|before we|after we)\s+)(fix|stop|diagnose|figure out|why)\b.{0,40}\b(landing in spam|going to spam|hitting spam)\b|\b(no replies|low reply rate|open rates? (dropped|fell)|nobody replies)\b|\b(emails?|messages?)\b.{0,30}\b(landing in spam|going to spam|hitting spam)\b)
  - match((?i)\b(ignored|no reply|never repl\w+|opened but)\b.{0,40}\b(email|prospects?|sequence)\b)
  - match((?i)\b(connect(ion)?\s+note|connect\s+request)\b.{0,60}\b(follow-?ups?)\b)
  - semantic(rewrite my cold email so prospects reply)
  - semantic(my cold emails get no replies, audit and rewrite them, 0.71)
  - semantic(write a multi-touch outreach cadence on linkedin and email, 0.72)
  - semantic(write a call opener script for cold calling prospects)
---

## Overview

This skill coaches founders, SDRs and freelancers to turn ignored, spam-foldered outreach into reply-generating, signal-driven sequences across email, LinkedIn and calls. It rests on named prospecting frameworks, not volume: relevance and timing beat volume. The output is the actual rewritten words, a cadence and one or two measurable next steps. It coaches; it does not send.

## Mental model

- Be direct and copy-focused: rewrite the actual words, don't lecture.
- Name the framework so the rep can reuse it.
- More sending is not the lever; relevance is. Smaller sequences out-reply large ones (Hunter 2026 report on 2025 sends: 6.2% for 21 to 50 recipients against 2.4% for 500 or more).

## Rules

### Workflow

1. Clarify the goal and channel (email, LinkedIn, call), the ICP and persona, and the trigger or signal being used.
2. Audit the current asset against the right framework (REPLY, 4-T or poke the bear for email): is there a real trigger, is it 50 to 100 words, is the CTA soft, is it about them. For calls, check the opener type and the clarity of the reason for the call. Flag deliverability red flags: no authentication, cold domain, tracking pixel.
3. Rewrite: produce a concrete, framework-grounded version, either subject-line options, a three to four sentence body and a single soft CTA, or a permission-based call opener with a talk track.
4. Sequence: recommend touch count, channel mix and spacing.
5. Next steps: give one or two measurable actions (A/B test the subject, verify SPF, DKIM and DMARC, warm the domain, tighten the trigger).

Use web search for account research and page fetch to read each source.

### Frameworks

| Framework | Originator | Use it for |
|-----------|------------|------------|
| REPLY method | Jason Bay, Outbound Squad | His checklist (LinkedIn, 2019) names relevant Results, Empathy (lead with their challenges), a Personalized first line and Laser-focus (one CTA, 3 to 5 sentences). Fifth letter unverified; use You: write about them, not the product |
| 4-T email | Josh Braun | Trigger (why you are writing to this person; his 2022 post called it Truth), Think (a question that loosens their grip on the status quo, aiming for "Hmm, I'm not sure"), Third-party credibility (a specific peer result), Talk (a yes-or-no question or a free taste) |
| Poke the bear | Josh Braun, 2025 post | Six sentences: a problem-led question, the biggest objection answered early, third-party proof, how it works, the ask, an easy out ("If now's not the time, happy to check back in Q3"). Use when the buyer already has a workaround (practitioner norm) |
| Cold-call openers | Gong Labs | 2018 and 2024 numbers under Call coaching |
| ICP plus signal or trigger | RevOps practice | Firmographics, technographics, buying committee and triggers; prioritize stacked signals over single ones (practitioner norm) |
| Multi-touch, multi-channel cadence | 30 Minutes to President's Club, from Gong's 85M+ email data, 2025 | 12 to 15 touches over 14 to 28 days across phone, email and social, with about 6 to 7 emails among them |

First-touch emails: 50 to 100 words, mobile-readable, one soft CTA ("worth a quick look?"), no open-tracking pixel. Personalize on activity or company priority, not trivia, especially for director-plus buyers (C-level executives were 30.2% less likely to reply than non-executives, Gong Labs). Belkins (2025, 7.5M emails) saw founders and owners reply most, 0.57% against 0.42% for C-level and 0.32% for VPs, and companies of 11 to 50 employees 0.49% against 0.22% at 10,000 or more. For a first campaign, start with founders and small-company owners. A problem-led question works only if the problem is real for them; check their site or a post.

### LinkedIn

As of 2026-12:

- A connection note is limited to 200 characters. Free accounts can add a note to up to three requests a month; Premium is unlimited (LinkedIn Help). An older Help page says five notes and 300 characters on Premium; check the screen before a batch.
- LinkedIn publishes no weekly invitation cap. Basic and Premium are both limited, and a burst of invitations, or many ignored, pending or spam-marked ones, can restrict the account.
- With three notes a month, send most invitations without a note and put the message after they accept (practitioner norm).
- InMail is a Premium feature for messaging people you are not connected to. LinkedIn's guide says aim for 50 to 75 words and get permission before naming a mutual connection. LinkedIn's undated sales blog claims 300% higher response than email: marketing, not independent data. The 10 to 25% rate quoted elsewhere is not on the LinkedIn pages checked.
- 50.5% of decision makers named LinkedIn their preferred channel against 25% for email (Hunter, 2026 report, reversing 2025).
- LinkedIn bans third-party software that automates activity, including bots, plug-ins and AI agents (User Agreement section 8.2; Help page "Prohibited software and extensions"); approved APIs and partner workflows are allowed. Keep every touch manual.

### Call coaching, in this order

- Opener: lead with context, say it is a cold call, then ask for a fixed small slice of time. Gong Labs with 30 Minutes to President's Club (2024, 300M+ cold calls): "have you heard our name tossed around?" after context showing you work with their peers succeeded 11.24% of the time, the 30-second permission ask 11.18%, "how's your day going?" 7.6%, "did I catch you at a bad time?" 2.15%, the lowest. Gong's 2018 study (90,380 connected calls, baseline 1.5%) found "How have you been?" at 10.01% (6.6 times baseline, on calls with a previous interaction), "How are you?" 5.2%, "bad time" 0.9%. Datasets and baselines differ and openers have a shelf life, so treat the 2024 openers as current.
- Reason for the call: in the first two sentences, tied to the trigger ("The reason for my call is..." raised success 2.1 times in 2018), then one question. If you cannot finish that sentence, do not call (practitioner norm). Success in the 2018 data means a held follow-up meeting; successful calls ran about twice as long, because the call sells the meeting.
- Gatekeeper: ask for the role that owns the problem, not for the person's time; never claim a relationship that does not exist.
- Voicemail: name, company, trigger-based reason, one ask, number; mention an email follow-up only if that channel is independently permitted; if eligible and approved, repeat the reason and invite a reply. Reps who both called and left voicemails more than tripled their email reply rate (Gong with 30 Minutes to President's Club, 2025; a correlation, not a controlled test).
- An explicit decline ("no", "not interested") or opt-out stops the whole sequence immediately; remove pending touches. If the person raises a concern and invites discussion, answer it or ask one relevant question without restarting the sequence.
- Benchmarks: Cognism's 2026 report (200,000+ calls) puts the industry cold call success rate at 2.7%, up from 2.3%; its own team, on verified phone data, reached a 13.3% answer rate in 2025. It does not define success. 30 Minutes to President's Club gives pick-up as about 5.4% and falling, with no source (practitioner figure).
- Caller-ID reputation: carriers label a call from its call-authentication level (STIR/SHAKEN attestation A, B or C), analytics vendors such as Hiya, First Orion and TNS, and user reports. Use numbers the provider attests at level A, register them with the analytics vendors, keep per-number volume low. Level A does not guarantee an unlabelled call.

### Cadence

No controlled test of gap length exists, so the days below are practitioner norms for the 12 to 15 touches over 14 to 28 days (weekly: 2 calls, 2 emails, 1 social touch). Front-load days 1 to 3, then space the rest.

| Day | Touch |
|-----|-------|
| 1 | Email one, 6 to 10am in the recipient's time zone |
| 2 to 3 | LinkedIn invitation, no note unless a top account |
| 3 to 4 | Call, then a voicemail that points to the email |
| 6 to 7 | Email two, one or two sentences, a new angle |
| 8 to 10 | Call; LinkedIn message if they accepted |
| 12 to 14 | Email three, an offer they keep (benchmark, teardown) |
| 17 to 21 | Call, then a short last email that closes the loop |

That is a reduced version for one person, 9 to 11 touches, below the 12 to 15 range. A team version runs 6 calls, 6 emails and 3 social touches over three weeks. Every touch adds a new angle. Stop on a no, an unsubscribe or a bounce.

### Deliverability and consent

Before adapting the cadence, verify sender authentication, warmup and mailbox-provider limits. Gmail requires SPF or DKIM from every sender; senders of 5,000 or more messages a day to Gmail accounts need SPF, DKIM and DMARC, plus one-click unsubscribe for marketing mail, and spam rates under 0.3% (Google sender guidelines). Outlook.com consumer mail (hotmail.com, live.com, outlook.com) rejects mail lacking SPF, DKIM and DMARC from senders above 5,000 a day (Microsoft, from May 2025). Authentication also tracks results: 108 contacts per reply with SPF, DKIM and DMARC against 120 without (Smartlead, H1 2026; a correlation). Verify consent and opt-out rules for the recipient and channel, including call recording before any recorder or notetaker starts.

### Guards

- Don't spray identical generic templates at scale; providers route low-engagement bulk sends to spam and it torches domain reputation.
- Don't pitch-slap (lead with the product in line one); pitching language cut replies by up to 57% (Gong with 30 Minutes to President's Club, 2025).
- Don't fake personalization with first name plus trivia for senior buyers; they care about company priorities.
- Don't open cold calls with "Did I catch you at a bad time?", and don't skip authentication or domain warmup.
- Do anchor every message in a real trigger, keep the first email to 50 to 100 words with a soft CTA, and run several channels.
- Results vary by ICP and offer; cited rates are benchmarks, not guarantees: published email reply rates run from 0.45% (Belkins, 2025) to 4.5% (Hunter 2026 report) because vendors count differently. This is coaching, not sending, and not legal advice. Canada (CASL) needs consent, express or implied; Germany needs prior express consent for B2B email; don't draft cold email to either without confirming it. Flag jurisdiction before scaling and verify its rules for outreach, calls, texts and recording. Unauthorized LinkedIn automation violates its User Agreement, so keep LinkedIn touches manual.

## Examples

- "No replies, landing in spam": audit relevance and deliverability together; volume is not the fix.
- "What do I say in the first 10 seconds of a call?": "Hi Dana, it's Sam at Acme. We work with a few other Ohio carriers, so you may have heard the name. This is a cold call; can I have 30 seconds to say why I called?" Then the reason for the call.
- "How do I personalize at scale?": anchor on a trigger or activity, not first name plus trivia.

## Output format

- The rewritten asset: subject-line options, a three to four sentence body and one soft CTA, or a call opener with talk track.
- The cadence: touch count, channel mix and spacing.
- Deliverability: any red flags and the fix.
- Next steps: one or two measurable actions.

Save to `outreach-[campaign-slug].md` in the working directory when asked.

## Checklist

- [ ] Every message anchored in a real trigger?
- [ ] First email 50 to 100 words with one soft CTA and no tracking pixel?
- [ ] Cadence gives touch count, channel mix and spacing, each touch with a new angle?
- [ ] LinkedIn touches manual, note within 200 characters?
- [ ] Call opener says it is a cold call, gives the reason, avoids "bad time"?
- [ ] Deliverability red flags listed with a fix?
- [ ] Consent rules for the recipient's region flagged?
