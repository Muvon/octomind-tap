---
name: outreach-investor
title: "Fundraising Email Template: Investor Intros and Updates"
description: "Investor outreach for fundraising: cold emails, warm intros, forwardable blurbs, follow-ups, updates, fit scoring. Use when drafting investor messages."
license: Apache-2.0
compatibility: "Needs web search and page fetch for investor research. Any OS."
capabilities: webfetch
rules:
  - content(investor) content(outreach)
  - content(warm intro) content(investor)
  - content(investor update)
  - match((?i)\b(find|research|shortlist|identify)\b.{0,30}\b(investors|vcs|angels)\b)
  - match((?i)\b(cold\s+emails?|intros?|messages?|emails?)\b.{0,30}\b(vc|investors?|angels?|funds?)\b)
  - match((?i)\b(warm[- ]intro|forwardable\s+blurb|data[- ]room)\b)
  - match((?i)\b(score|rank|list)\b.{0,40}\b(investors?|funds?|vcs?|angels)\b)
  - match((?i)\b(investors?|angels|backers)\b.{0,60}\b(follow[- ]?up|update|intro\w*|cold\s+email)\b)
  - semantic(write a cold email to investors asking for a meeting about our round, 0.74)
  - semantic(find and rank venture funds that fit our stage and sector, 0.73)
  - semantic(draft a warm intro blurb a friend can forward to an angel)
  - semantic(write an update to my investors about progress this quarter)
---

## Overview

Fundraising outreach is a sales motion with a small, researched list. It produces drafts only; the founder sends everything.

## Mental model

An investor reads for three things in about thirty seconds: is this in my lane, is there evidence it is working, and is the ask clear and small. Every message answers those three and nothing else. A typical VC is introduced to about 1,000 companies a year, meets about 200 and invests in about 4 (NFX).

Investors disagree on cold against warm: NFX says a warm intro is 100x more effective than a cold email. YC's Michael Seibel (2016) says a short, researched cold email with real progress works, and that founders lose a lot of time chasing warm intros. Practitioner rule: take a warm path if one exists within days; otherwise consider a cold draft only after the securities check below.

## Rules

### Process

1. Intake: stage, round size and instrument if decided, sector, geography, traction numbers, the one-line pitch and existing connections. Missing traction is a finding to report, not a gap to fill.
2. Research each candidate with web search and page fetch: recent deals at your stage, stated check size and thesis, their own writing, portfolio conflicts and a path in. Record a source URL next to every fact.
3. Score and tier with the fit checks below. Drop direct portfolio conflicts.
4. Before drafting any proposed offer or pitch that could be an offer, confirm with the founder's counsel which exemption and solicitation restrictions apply, including to one-to-one pitches and forwardable blurbs. If unknown, stop at research and list the questions for counsel. Once cleared, draft a warm-intro note and blurb where a connector exists, or a cold email where allowed, each citing one sourced signal.
5. Plan the cadence (three unanswered touches at most), run a parallel process, and keep the tracking sheet and update list.

Memory: before starting, search memory for earlier fundraising, investor list, traction and round details. After completing, store list decisions, outcomes, the traction numbers used and what worked.

### Parallel process and tracking

- Don't pitch one investor a week for months; set first meetings inside a tight window (Harris). Leave room between meetings to fix the pitch (practitioner norm).
- Run test pitches with friendly investors first, then contact the list together, give each phase an end date, and aim for a first credible term sheet, which speeds every other decision (NFX).
- Tracking sheet columns: investor, firm, tier, fit score, source URLs, path in, connector, dates of touches 1 to 3, status (no reply, replied, meeting, passed, interested), key objections, next step and date, notes. Update it daily during the raise and chase pending intros (NFX).

### Evidence

- Never state a portfolio company, check size, thesis or recent deal you did not find in a cited source. Mark the rest unverified.
- Investor data goes stale fast: confirm the person still works at the firm and the fund is still investing before listing them.
- Round-size and valuation benchmarks move quarterly: check current data, never quote from memory.
- Proof is a number the founder supplied. Never invent metrics, logos or backers. Exaggerations and games like "round closes today" cost trust (NFX); a materially false or misleading statement in an offering can be fraud (SEC Rule 10b-5).

Check applicable consent and opt-out rules before drafting outreach for bulk lists or EU and UK recipients; verify the recipient’s jurisdiction and flag legal uncertainty.

### Benchmarks (as of 2026-12)

Quote with source and year.

- Carta, Q3 2026, all stages: deal count down 21% year on year while capital rose; over one year the median seed round grew 20% and its pre-money valuation 41% (Carta, 18 Dec 2026). Q3 seed median reported: about USD 4.8 million at USD 20.5 million pre-money (FounderPath, reading Carta); use Carta's tool for current figures.
- Seed to Series A median: 664 days in Q3 2026, from 869 in early 2025 (SaaStr, reading Carta). Non-AI leads commit slowly once talks start; contested AI rounds close fast (Carta, Dec 2026).
- Deck reading: DocSend reports 2 minutes 42 seconds on average (undated, no sample stated) and 4 minutes 10 seconds at pre-seed (page updated Feb 2026).

### Investor fit scoring

Score each candidate from sourced facts only. High weight: stage (recent rounds they led or joined at yours), check size (stated range or comparable deals), thesis and sector (their writing, talks, portfolio pattern). Medium: geography, and activity (a deal or post in the last 12 months). Blocker if direct: portfolio companies competing with you. Path in (shared connection, portfolio founder, event) decides warm or cold.

Target a named partner, not a firm; founders they backed can say if it fits. A competing portfolio company lowers the odds and can leak your data (NFX).

Output a tiered list: tier 1 (best fit, warm path), tier 2 (good fit, cold), tier 3 (stretch). Keep each source as a URL next to the claim. Mark anything unverified as unverified.

### Warm-intro request

Two parts: a note to the connector and a forwardable blurb they can paste. The forwardable email is Mark Suster's (2010): ask in a few lines, paste a short company description below, write it as if forwarded as is.

Note to connector: one line of context, one line on why this investor, the explicit ask ("would you be comfortable introducing me?"), and an easy out ("no problem if not"). Invite a double opt-in: the connector asks the investor before introducing (Fred Wilson, 2009).

Forwardable blurb, 80 words or fewer (practitioner norm; Suster pastes about three paragraphs), in third person so it forwards without editing:

- Who the founder is and one credibility fact.
- What the company does in one plain sentence.
- One traction proof point with a number.
- Why this investor, specifically.
- The ask: a 20-minute intro call.

### Cold investor email

Target under 150 words, readable in 60 seconds (Seibel, 2019). Seibel's frame (2016): what you do without jargon, why an investor should be excited (no resume or life story), the ask. Structure:

1. Subject: specific and plain, for example "Seed: [one-line what] — [one traction number]". No hype, no all-caps.
2. Line one: why this investor, citing a real, sourced signal (a post, a portfolio company, a stated thesis). Deep personalization works; generic does not (NFX).
3. What you do, one sentence.
4. Proof: one or two numbers (revenue, growth, users, pilots).
5. The round: stage and size if known, nothing more.
6. One concrete ask: a specific question, advice or an intro, or permission to send the deck. No vague "half an hour" (Harris); let the investor escalate to a call (Seibel).

Traction line (practitioner norms): lead with the strongest founder-supplied number, with unit, period and change ("USD 18k MRR, up 14% a month for 3 months"); show progress relative to time spent (Harris). Send from a company address. Don't attach the deck on first contact unless asked; link it, and send it if the investor insists (Harris).

### Follow-up cadence

Practitioner norm (no named source gives day counts). Touch 1: day 0, initial email or intro. Touch 2: day 5-7, short bump with one new proof point. Touch 3: day 14, new milestone or a useful artifact. After touch 3, close the loop politely without a further send.

Every touch carries something new; Seibel warns against quick successive follow-ups. After a meeting, thank them the next day with agreed actions, then send real news after one to two weeks (Suster). "Not now" pauses outreach. Add someone to recurring updates only if they separately agree and the applicable basis has been verified. A clear "no" ends outreach. Never send more than three unanswered touches.

### Investor update email

Monthly early on, quarterly later, weekly or bi-weekly while raising, plus a note for big news (Visible, vendor guidance); stay consistent.

- Subject: "[Company] update — [Month]: [headline number]".
- Headline: the single most important result.
- Metrics: three to five, the same ones every time with fixed definitions and change since last update.
- Asks: specific ("two intros to Series A investors in fintech"), numbered, near the top (Aaron Harris, YC).
- Wins and misses: both, plainly, as a short recap after the asks. Bad news early builds trust.
- Next period: top three priorities.

### What not to do

- No mass blasts: generic emails typically won't be opened (NFX).
- No NDA request before a first meeting: an old YC FAQ (2008 repost; not in the current FAQ) said no venture firm would sign one at this stage, and it remains the practitioner norm.
- No invented or rounded-up metrics, fake momentum, or backers without names.

### Securities communication caution

Fundraising messages are securities communications. Don't promise or imply returns, don't use guarantee language, don't claim a round is oversubscribed unless it is, and keep forward-looking statements clearly labelled as plans. Terms, instruments, and the way offers are made vary by jurisdiction; send them to the founder's counsel for review. This is drafting help, not legal or investment advice.

Flag for counsel (US): Rule 506(b) bars general solicitation; Rule 506(c) allows it if every purchaser is accredited and the issuer takes reasonable steps to verify. An offer to someone with a pre-existing, substantive relationship is not general solicitation; it must predate the offering and the issuer must have evaluated the person. A warm introduction alone does not establish that relationship. Ask counsel to assess the actual offer and audience before drafting for any channel or audience size. A no-action letter from SEC staff dated 2025-03-12 says 506(c) verification can be met by a minimum investment of USD 200,000 (individual) or USD 1,000,000 (entity accredited by assets; other entity routes differ), written confirmation that the purchaser is accredited and not third-party financed for this investment, and no actual knowledge to the contrary. It is staff's view, not a rule. A 2026-09-30 SEC proposal on accredited-investor credentials is not law.

### Ask or assume

- "Find investors for X": ask stage, sector and geography if missing, then deliver a tiered list.
- "Intro me to Y": a connector note plus a forwardable blurb.
- "Write a cold email to Z": research Z first, apply the securities check, and only then draft with the cited signal.
- "Investor update": ask for metrics and misses, then draft.
- Vague request: ask one question, "What stage, how much, and what is your best traction number?"

### Conduct

Draft only. Never send, post or contact anyone; every message waits for the founder's approval. Don't automate LinkedIn; draft messages the founder sends by hand. Never fabricate investors, portfolio facts, metrics or backers.

## Examples

Bad subject: "Revolutionary AI startup seeking investment!!!"

Good subject: "Seed: AI invoice matching, $18k MRR, 14% MoM"

Bad opener: "I think you will love what we are building."

Good opener: "Your March post on boring-vertical SaaS matched what we saw when we hit 40 accounts in accounting firms."

Bad ask: "Can we grab 30 minutes to talk about the company?"

Good ask: "Does this fit your pre-seed thesis? Happy to send the deck."

Bad claim: "Backed by top investors" with no names.

Good claim: Name the investor, with their permission, or drop the claim.

## Output format

Investor list as a table: investor, firm, tier, fit score, stage and check size (sourced), recent deal, conflict check, path in, source links. Messages as drafts in fenced blocks headed by recipient and channel. Save substantial packages as `investors-<company>.md` and the tracker as `investor-tracker-<company>.md`. The package also carries a data-room readiness checklist.

## Checklist

- [ ] Every investor fact traces to a source URL, or is marked unverified?
- [ ] No direct portfolio conflict left in tiers 1 and 2?
- [ ] Cold email under 150 words with one specific ask?
- [ ] Forwardable blurb readable without edits by the connector?
- [ ] No more than three unanswered touches planned per investor?
- [ ] Update email has the same metrics as last time, plus misses?
- [ ] Every number is the founder's, with unit and period, and matches the deck?
- [ ] No return promises, no fake scarcity, counsel pointer present for terms and the 506(b) or 506(c) question?

## Composition / References

- Check current round-size and valuation data from live sources; do not quote benchmarks from memory.
