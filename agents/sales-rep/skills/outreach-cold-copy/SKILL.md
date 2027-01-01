---
name: outreach-cold-copy
title: "Cold Email: Follow-Ups, Templates, Reply Handling"
description: "Writes cold emails and follow-ups: subject lines, openers, short bodies, soft asks, reply handling and benchmarks. Use for cold email or LinkedIn outreach."
license: Apache-2.0
compatibility: "Environment-independent; web search helps personalization research. Any OS."
rules:
  - match((?i)\b(write|draft|rewrite|improve|shorten|personali[sz]e)\b.{0,30}\bcold\s+(emails?|messages?|outreach|DMs?|pitch(es)?)\b)
  - match((?i)\b(cold|outreach|prospecting|first-touch)\b.{0,40}\b(templates?|subject\s+lines?|openers?|opening\s+lines?)\b)
  - match((?i)\b(?:follow-?up\s+templates?|subject\s+line\s+variants?)\b) match((?i)\b(cold|outreach|outbound|prospects?|prospecting)\b)
  - match((?i)\bfollow-?ups?\b.{0,40}\b(cold|outreach|prospects?|no\s+repl\w+|no\s+response|unanswered)\b|\b(cold|outreach|prospects?|no\s+repl\w+|no\s+response)\b.{0,40}\bfollow-?ups?\b)
  - match((?i)\b(reply|respond|write\s+back)\b.{0,40}\b(prospects?|cold\s+emails?|outreach|not\s+interested)\b|\bprospects?\b.{0,30}\b(replied|replies|responded|wrote\s+back)\b)
---

## Overview

Every first message to a stranger is judged in seconds on three things: is it about me, is it short, and is the ask small. This skill holds the craft shared by every outreach type (sales, press, investor, partner, creator, link); only the research and the ask change. Numbers are benchmarks from named vendors with sample and year; none is a guarantee.

## Mental model

A cold message earns the right to a reply, not the sale. Each part has one job: the subject gets the open, line one proves you looked, the body states one relevant idea, the ask costs the reader almost nothing.

## Rules

### Structure

| Part | Job | Limit |
|------|-----|-------|
| Subject | Get the open without deceiving | 2 to 6 words, lowercase is fine, no clickbait or fake "Re:" |
| Line one | Prove you looked | One specific, checkable fact about them or their company |
| Body | One idea, why it matters to them | 2 to 4 sentences |
| Proof | One number or name that is true | Optional, never invented |
| Ask | One low-friction question | "Worth a quick look?" beats "30 minutes Tuesday?" |

Whole first touch 50 to 100 words. Reply rates drop sharply above 100 words (Gong Labs, executive emails); the 85M+ email study says only to stay under 100 (Gong with 30 Minutes to President's Club, 2025). Under 50 words earned the best reply rate, 1.47%, and 100 to 149 words the worst, 1.03% (Smartlead, H1 2026, 850M emails). Hunter (State of Email Outreach 2026, 2025 sends) saw 61 to 80 and 181 to 200 words both do well, so a longer email can work.

Plain text, one link at most, no attachments, no open-tracking pixel. Campaigns without open tracking had a 7.4% reply rate against 4.4% with it (Hunter 2026 report). Images, emojis and send day showed no effect in the same data.

### Subject line

Use 2 to 6 words that name their problem or priority and sound like an internal email. Opens fall as subjects get longer, with 1 to 4 words best (Gong). Replies peak at 3 to 4 words (Woodpecker, last 90 days of 2025, 249 and 273 companies); Hunter found 5 to 6 words best (2026 report). Sources disagree on personalizing subjects (Hunter saw higher opens with a custom attribute, first or company name; Lavender advises against first names), so test on your own list. An empty subject line cut replies by 12% (Gong with 30 Minutes to President's Club, 2025).

### Personalization depth

Real personalization is a reason, not a merge field. Rank by value:

1. A trigger event: funding, hiring, launch, a post they wrote last week.
2. A stated priority: from their site, talk, or filing.
3. A role-level problem you can name credibly.

Emails with two custom attributes in the body got a 5.6% reply rate against 3.6% with none, and hand-edited emails 5.2% against 4.4% fully automated (Hunter 2026 report). For director-level and above, activity-based and company-priority personalization beat personal trivia (Gong with 30 Minutes to President's Club, 2025). Name-and-trivia ("loved your alma mater") reads as automation. If you cannot find a real reason, the target is not ready (practitioner norm).

### The ask

Ask for interest or offer something they keep, not a meeting. In 85M+ emails, an offer in the ask (a benchmark, teardown or audit they keep even if they never buy) raised replies by 28%, an interest question gave a modest lift, and asking for their time was the weakest ask (Gong with 30 Minutes to President's Club, 2025). Decision makers in Hunter's State of Email Outreach 2026 survey preferred "Can I send more info?" and "Open to learning more?" over a scheduling request.

### Reading level and tone

Short words, short sentences, one thought per line, written for a phone. Lavender (undated guide, check the current page; sample not stated) reports that a 3rd to 5th grade reading level got 67% more replies and that 70% of cold emails sit at 10th grade or above. Pitching language cut replies by up to 57%, while leading with their priorities added 20% and social proof added 41%; "you" language beat "we" (Gong with 30 Minutes to President's Club, 2025). Cut "AI", "platform" and feature talk from line one (practitioner norm).

### AI-assisted drafting

- 69% of US decision makers in Hunter's State of Email Outreach 2026 survey (sample size not stated) said it bothers them if AI wrote the email.
- Sales.co (vendor, 1,279,153 first emails, April 2025 to September 2026): an AI-written first line got a 0.53% human reply rate, a plain template 1.00%; inside single clients the AI line won 10 of 19 comparisons. Sales.co built the tool it tested.
- Use AI to find signals and draft options. Write line one and the ask yourself, read them aloud, and delete any line that could go to 50 other people (practitioner norm).
- No benchmark found measures whether mailbox providers or buyers detect AI authorship; Google's sender rules cover authentication, spam rate and unsubscribe, not authorship. Do not claim detection either way.

### Cadence and follow-ups

- Sales prospecting: 3 to 7 emails. Hunter (2026 report) found three total best; Smartlead's median sequence is three; Gong with 30 Minutes to President's Club found about six over 14 to 28 days, with replies below 0.5% after that.
- Reply rate falls at each step: 1.18%, 0.73%, 0.56%, 0.49%, 0.37%, 0.35%, 0.33% for emails one to seven (Smartlead, H1 2026). Follow-ups still matter: 52% of replies in a modelled three-email sequence and 71% in a seven-email one (Smartlead); the first email gave 58% of replies overall (Instantly, 2025).
- Every follow-up adds one new angle in one or two sentences. "Just bumping this" is not a follow-up. A last "breakup" line lifted replies by 89%, and offering a case study in a follow-up cut replies by up to 47% (Gong with 30 Minutes to President's Club, 2025).
- Stop earlier for other audiences: editors, link targets and creators get two touches, investors three (practitioner norms).
- Vary channel only where the channel allows it. Keep LinkedIn touches manual; a free-account connection note is limited to 200 characters (LinkedIn Help).
- Stop on a no, an unsubscribe, or a bounce. Record it so no later sequence re-contacts them.

### Timing

Send the first email between 6 and 10am in the recipient's time zone: 7am earned 1.34% against 0.82% at 4pm (Smartlead, H1 2026). Belkins (2025, 7.5M emails) found 8am to noon best at 0.54%. The weekday matters little (Smartlead, Hunter); weekend replies ran about 38% lower (Woodpecker). 64% of replies arrive within an hour and 88.5% within a day (Smartlead).

### Handling replies

| Reply | Do |
|-------|----|
| Positive ("tell me more", "sure") | Answer the same day with one answer and one next step, such as two time options. |
| Explicit decline ("no", "not interested") | Stop the sequence immediately, cancel pending touches on every channel, and record the decline. |
| Concern raised with an invitation to discuss | Reply to the concern or ask one clarifying question; do not treat it as permission to restart a sequence. |
| Referral ("talk to Sam") | Thank them, ask permission to use their name, draft a short note naming the referrer only with permission; check that contacting Sam is independently permitted. |
| Not now | Pause. Set a reminder only if they invite a follow-up and agree to a time; otherwise close the sequence. |
| Out of office | Not a reply. Pause that contact and resend on the return date. Count only human replies (Sales.co reports auto-replies were 53.7% of replies in one study; check the current page). |
| Unsubscribe or "remove me" | Stop at once, add the address to a suppression list that every sequence checks, confirm in one line, never ask why. |
| "How did you get my email?" | Answer plainly with the source and offer removal. |

### Hand-written batch of 20

1. Send from your own domain, not a free mailbox: 5.2% reply rate against 2.5% (Hunter 2026 report).
2. Keep a batch under 50 recipients and email one or two people per company: 21 to 50 recipients got 6.2% against 2.4% at 500 or more, and one or two people per company gave 46% more replies (Hunter 2026 report). Woodpecker: 2.7% for up to 50 prospects, 1.2% for 1,001 to 5,000.
3. Research each recipient for three minutes, write line one by hand, reuse only the body.
4. Send few per mailbox: 1 to 20 a day gave a 2.0% median reply rate, 101 to 200 a day 0.5% (Woodpecker).
5. Verify addresses first: bounces under 2% gave 1.6% replies, over 20% gave 1.0% (Woodpecker).

### Benchmarks

As of 2026-12, published cold email reply rates run from 0.45% to 4.5% because vendors count differently:

| Source | Data period | Sample | Reply rate |
|--------|-------------|--------|-----------|
| Hunter | 2025 | sample size not stated | 4.5% per recipient, 3% for sales sequences |
| Instantly | 2025 | billions of emails | 3.43% average, 5.5% top quartile |
| Woodpecker | last 90 days of 2025 | 56,614 campaigns | 1.5% median |
| Smartlead | H1 2026 | 850M emails | 0.74% typical sender, 2.63% top 10% |
| Belkins | 2025 | 7.5M emails | 0.45% of emails sent |

How much it fell: Sales.co shows 2.36% to 0.45% human replies per contact between April 2025 and September 2026, on its own client sends; September 2026 is a partial month and its monthly volume grew from 5,291 to 144,317 contacts, which it says may explain part of the fall. Belkins also shows falls: 0.54% (February) to 0.35% (December) in 2025. Hunter's average rose from 4.1% (11M emails, 2024 report) to 4.5% (2025) on different samples, and Belkins says its figure is lower than past reports because it now divides by all emails sent, not by openers. Compare against a benchmark that counts the same way; do not quote one industry-wide decline.

### Words to avoid

Hollow phrases: "I hope this finds you well", "revolutionary", "synergy", "quick call to pick your brain". Hype words such as "free", "guarantee" and "act now" read as pushy, but a spam-word list is a weak deliverability signal; authentication, complaint rate and engagement decide inbox placement.

### Honesty

No fake threads ("Re:", "Fwd:"), no invented mutual contacts, no false urgency, no unverifiable claims. Results quoted from benchmarks are labelled as benchmarks.

## Examples

Bad: "Subject: Quick question!!! Hi {{first_name}}, I hope this finds you well. We are the leading provider of..."

Good: "Subject: your Q3 hiring post. Hi Priya, you posted three SDR roles last week, which usually means pipeline is the constraint. We help teams cut ramp time by pre-building the first 50 targets. Worth a quick look?"

Good follow-up, day 5: "Priya, one thing I should have added: [one true result from a similar team, with the number]. Still worth a look, or is hiring not the bottleneck?"

## Checklist

- [ ] Subject honest, 2 to 6 words?
- [ ] Line one cites one specific, verifiable fact about them?
- [ ] One idea, one proof, one small yes-or-no ask, not a meeting request?
- [ ] 50 to 100 words, plain text, one link at most, no tracking pixel?
- [ ] Each follow-up adds something new in one or two sentences, with a stop rule?
- [ ] Planned reply for each type in the reply table?
- [ ] Nothing invented: no fake thread, contact, number, or urgency?

## Before sending

- Review deliverability before sending at volume; verify the applicable consent and opt-out requirements before any send. Gmail asks senders to keep spam rates below 0.10% and never reach 0.30% in Postmaster Tools (Google sender guidelines).
- Base the research and the ask on the recipient and the purpose of the outreach.