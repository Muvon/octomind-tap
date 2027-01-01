---
name: marketing-newsletter
title: "Newsletter Writing: Setup, Issue Flow, Growth"
description: "Plans a marketing newsletter and writes each issue: promise, format, cadence, subject lines, growth and sponsors. Use to start or improve a newsletter."
license: Apache-2.0
compatibility: "Needs web search and page fetch to gather and check items. Sending needs an email-capable tool and the user's approval. Any OS."
capabilities: messaging-email variety
rules:
  - match((?im)\b(?:(?:write|draft|plan|launch|start|create|make|build|produce|prepare|set\s+up|send(?:\s+out)?|grow|improve|audit|outline|edit|revamp|redesign|restructure)|(?:need|want)\s+(?:a|an|our|my|another))\s+(?:(?:a|an|the|my|our|this|next|first|weekly|monthly|daily|quarterly|marketing|email|subscriber|customer|curated|b2b|internal|company|product|editorial|opt[- ]in)\s+){0,4}newsletters?(?:\s*$|\s*[.,;:!?)]|\s+(?:for|about|on|that|to|with|and|or|in|from|this|next|so|because|every|each)\b))
  - match((?i)\bnewsletter\s+(?:issues?|editions?)\b|\b(?:issue|edition)\s+of\s+(?:the|my|our|this|a)\s+newsletter\b|\binto\s+(?:[\w'-]+\s+){0,3}newsletters?\b)
  - match((?im)^[ \t]*(?:marketing\s+)?newsletter\s+(?:brief|sponsorships?|growth|cadence|strategy|format|curation|monetization|monetisation|metrics|performance)[ \t]*(?::|[.!?]?[ \t]*$))
  - match((?i)\b(?:plan|design|grow|improve|audit|review|set\s+up|choose|diagnose|analy[sz]e|fix)\s+(?:(?:my|our|the|a|weekly|marketing)\s+){0,4}newsletter\s+(?:sponsorships?|referral\s+programs?|growth|sign-?up\s+pages?|landing\s+pages?|welcome\s+(?:email|issue)|cadence|strategy|format|curation|monetization|monetisation|paid\s+tiers?|metrics|performance|engagement|benchmarks?|(?:open|click|unsubscribe)\s+rates?)\b)
  - match((?i)\bgrow\w*\b.{0,20}\bnewsletter\s+(?:list|audience|subscribers?|readership)\b)
  - match((?i)\b(?:write|draft|rewrite|improve|test)\b.{0,25}\bsubject\s+lines?\b.{0,30}\bnewsletters?\b|\bnewsletter\s+subject\s+lines?\b)
  - match((?i)\b(?:sponsors?|sponsorships?|ads?|advertis\w+|referral\s+programs?)\b.{0,30}\b(?:in|for)\s+(?:my|our|the|a)\s+newsletter\b)
  - semantic(plan and write an issue of a marketing newsletter, 0.70)
  - semantic(start a newsletter and grow its subscribers, 0.70)
  - semantic(improve my newsletter format, cadence and subject lines, 0.70)
---

## Overview

Use this skill to set up a marketing newsletter and to produce one issue at a time. A newsletter here is a recurring email that readers chose, with a stated promise about what each issue holds. The outcome is a program brief or an issue draft ready for approval. Nothing is sent, published or paid for without the user's explicit yes to the exact draft.

## Mental model

Readers decide on one sentence: what this newsletter gives them. Format, lead item, subject line and length follow from it. Readers scan: Nielsen Norman Group (NN/g) eyetracked 42 people reading 117 newsletters (June 2006; an old study, so treat it as direction): 51 seconds average after opening, 19% fully read, 67% with zero fixations on the three-line intro. The best item goes first.

## Rules

Dated facts below are as of 2026-12 and come from the sources named. Disagreeing sources are given as a range and called a practitioner norm.

### Program setup

1. Write the promise in one sentence: who it is for, which problem it removes, how often it arrives. Morning Brew co-founder Alex Lieberman advises a narrow sub-niche and "a very specific, very painful problem" (HubSpot, 2025). Ann Handley: "I make sure new subscribers know exactly what they'll get" (Campaign Monitor).
2. Pick the format. The fit column is practitioner judgment, not measured.

| Format | Fits when | Anchor |
|---|---|---|
| Curated links | You follow the field daily and readers lack time | Early Morning Brew stories ran 150 to 300 words (Lieberman, HubSpot, 2025) |
| Single essay | One person has a view and the time to write it | Lenny Rachitsky: 10 to 30 hours per post (Lenny's Newsletter) |
| Digest of own content | Many posts or pages exist | One sentence per link on why it matters |
| Product or company update | Readers use the product | What changed, who it affects, what to do |
| Hybrid | Essay on top, a few links below | Handley: long issues with recurring sections and white space |

3. Cadence: pick one you can keep for years (Rachitsky: "a cadence you can keep up for years"). MailerLite (2025, 42,000+ accounts) saw unsubscribe rates of 0.87% for senders mailing under once a month, 0.38% weekly, 0.33% twice a week, 0.36% daily. In Baymard's survey of 2,473 US online shoppers, 51% cited one sender mailing too often as a reason to unsubscribe; offer a frequency choice.
4. Send time is a weak signal. MailerLite (2,138,817 campaigns, Dec 2024 to Nov 2025) saw opens peak on weekday mornings and clicks in the evening, with open rates between 46.5% and 47.5% across the week, and advises testing on your own list. Pick one slot and keep it.
5. Name the newsletter for its promise. Send from a person or brand name readers recognise and keep it stable (practitioner norm).

### Flow for one issue

1. Gather material: the user's own content, product news, customer results, and for curated items a web search. Fetch and read each source page, note its date and author, and keep the sentence you rely on. Drop any item known only from a headline. Credit the original. Never invent an item, quote or number.
2. Choose one lead item, the one this reader would regret missing. NN/g found readers read the first two words of headlines, so open with the news.
3. Outline: lead, supporting items (3 to 6 is a practitioner norm), one primary call to action, one reply prompt.
4. Write for one reader in short sentences, paragraphs and sections. Handley: "Don't make 1,000 words feel like 1,000 words." Choose the information to entertainment ratio: Morning Brew's daily ran about 60/40, its industry newsletters 75/25 (HubSpot, 2025).
5. Write five subject and preheader pairs and pick one by clarity.
6. Links: one primary call to action; other links say where they go. Each tracked link adds hundreds of characters to the HTML (HubSpot documentation), so cut weak links.
7. QA in two passes. On the draft, verify links, accessible text and footer copy. In the final email-platform render, preview mobile and desktop, light and dark modes, actual segment fields and fallbacks, tracked destinations, the plain-text part and the unsubscribe link. Measure the generated HTML after tracking is applied (Mailchimp documents Gmail clipping above 102 KB). Send tests to designated inboxes only with approval. If the platform or approval is unavailable, report the checks as pending; do not mark the draft send-ready.
8. Approval: show the exact subject, preheader, From name, segment, send time and body, and wait for an explicit yes.
9. After-send review (see Measurement): which item drew clicks and replies, what to change; store it in memory.

### Issue anatomy and length

Length follows the promise; the lead's value sits in the first screen.

```
Curated issue
Subject / preheader
1. Lead: linked headline; what happened, why it matters to this reader, your view
2. Items 2 to 6: linked headline; one sentence on what, one on why it matters
3. From us: one labelled item; the primary call to action
4. Reply prompt: one specific question
Footer: unsubscribe, postal address, why the reader gets this

Essay or update issue
Subject / preheader
1. Opening line: the claim or the change, no warm-up
2. Body: 3 to 5 short sections with subheads; evidence or customer data; for an update: what changed, who it affects, what to do
3. One call to action
4. Reply prompt; footer
```

B2B: a named sender, topics tied to the reader's job, judged on replies and qualified clicks. B2C and e-commerce: offer-led, split by segment, judged on revenue per recipient (click-to-open: business and finance 7.96%, e-commerce 4.01%, MailerLite 2025).

### Subject lines and preheaders

- Attentive (platform data, 91B+ subject lines, 2025; shopper emails): under 25 characters did best for opens and clicks, 25 to 35 for conversions, and campaign subjects without emojis beat those with. Klaviyo (sample not stated) found a first name alone did little for opens, and average subjects run about 7 words. For a subject test, hold the rest fixed and choose the success measure before sending (see Measurement).
- Evidence for editorial newsletters is thin. Keep subjects under about 50 characters (practitioner norm), name the topic, and make the preheader add a fact.

### Rendering and inbox facts

- Gmail clips HTML above 102 KB behind "View entire message", which can hide the call to action (HubSpot documentation). Cut tracked links and unused sections.
- Dark mode: the Gmail iOS app, Outlook 2021 and Office 365 on Windows fully invert colours (Litmus). Check logos on both backgrounds.
- Outlook desktop clients block images by default and most others show them (Litmus). Put the message in live text, give meaningful images alt text, use alt="" on decorative ones (Litmus accessibility guide). One column near 600 px is a practitioner norm.
- Send a plain-text part: Litmus calls HTML-only mail a red flag for spam filters.
- Apple Mail (iOS 18.2 and later) sorts mail into Primary, Transactions, Updates and Promotions; Apple lists newsletters under Updates, marketing under Promotions, and opening one shows that sender's digest view (Apple Support).
- Gmail "Manage subscriptions" (Google, July 2025) lists senders by volume; after a reader unsubscribes there, new mail goes to Spam until the sender processes it. Process unsubscribes immediately.
- Gmail AI Overviews summarise long threads for everyone (Google, Jan 2026); AI Inbox, which summarises topics and to-dos, reached paid Workspace users in the US in Oct 2026. No source measures the effect on newsletters; state the point in the first lines and the preheader (practitioner norm).

### Growth

- Signup page: say what arrives, how often and what an issue looks like. Handley removed a pop-up so the relationship grows the list.
- Welcome issue: send it at once, deliver the promise, give the cadence, ask for a reply (practitioner norm). Lieberman counts a quality subscriber as one who clicks within two weeks.
- Referrals: Morning Brew CEO Austin Rief called the referral programme its biggest growth driver and estimated about 20% of sign-ups came from it; rewards start at three referrals (Press Gazette, 2021).
- Order: Morning Brew grew organically for three years before paid acquisition, and "paid acquisition won't fix" a newsletter people do not want to share (Lieberman).
- Cross-promotion: Rachitsky's first 1,000 subscribers came from guest posts on First Round Review and Andrew Chen's blog. In 2022 Substack reported recommendations drove 20% of new free subscriptions on its platform. Handley: "Call out the good work of others."
- Paid placements: SparkLoop says partners earn $2 to $20 per new subscriber; on beehiiv a $2.50 cost per subscriber pays the recommending newsletter $2 after a 20% fee. PostHog (handbook, 2025) saw Reddit ads cost $50 to $90 per sign-up. Cap the cost per subscriber and compare engagement by source.

### Measurement

- Opens are unreliable: Mail Privacy Protection stops senders knowing when mail is opened (Apple, 2021) and studies cited by Litmus put it at roughly 55 to 60% of opens (Litmus, Oct 2026). Judge by replies, conversions, or unique clicks with bot filtering (Mailchimp, About Bot Activity). Report the denominator and whether filters were available.

MailerLite benchmark (Dec 2024 to Nov 2025, 3.6M campaigns, 181,000 accounts):

| Group | Click rate | Click-to-open | Unsubscribe |
|---|---|---|---|
| All | 2.09% | 6.81% | 0.22% |
| Media | 4.10% | 12.92% | 0.10% |
| Blogger | 3.00% | 8.56% | 0.16% |
| Business and finance | 2.37% | 7.96% | 0.16% |
| E-commerce | 1.07% | 4.01% | 0.18% |

Bloomreach (Jul to Sep 2026, medians, 17 industries): click rate 2.0%, click-to-open 4.7%; entertainment and media 2.7% and 5.4%.

- Complaints: Google asks bulk senders to keep the user-reported spam rate under 0.1% and never reach 0.3% (sender guidelines FAQ). Sending authentication and bulk-sender setup are in the marketing-email skill.
- Unsubscribes: investigate an issue running well above the 0.1 to 0.4% sector range, and check where those subscribers came from.
- Replies: end with one specific question; Handley tracks replies per email sent. Practitioners say replies help inbox placement; no measured source was found, so do not promise it.
- List cleaning: re-engage subscribers who once engaged and do not leave the rest on the list (beehiiv, 2023). No source gives a fixed window.

### Monetization

- Sponsorship models: CPM (price per 1,000 subscribers), flat rate, cost per click or action. beehiiv: CPM $10 to $75; flat rates from $50 under 5,000 subscribers to $10,000+. Paved marketplace averages (2026): CPM about $6.53 general-interest and $23.01 targeted niche; first flat rate 2.5 to 5% of subscriber count in dollars. Ranges conflict: treat them as starting points.
- Paid tiers: Substack keeps 10% of subscription revenue, plus Stripe fees of 2.9% + $0.30 (US cards) and 0.7% for recurring billing (Substack help, Oct 2026).
- Disclosure: the FTC says an ad is deceptive if "not readily identifiable", and disclosures work only if consumers "notice, process, and understand" them. Likely understood: "Ad", "Advertisement", "Paid Advertisement"; "Promoted" is "at best ambiguous" (FTC, Native Advertising: A Guide for Businesses, 2015). Label sponsor blocks "Ad" or "Sponsored Advertising Content" and flag legal review.

### Compliance

CAN-SPAM (FTC guide): a valid physical postal address, opt-outs honored within 10 business days, clear identification of advertising, penalties up to $53,088 per email. EU, UK and Canada generally need prior consent, with narrow exceptions such as the UK soft opt-in for existing customers: verify the recipient's region and flag unclear cases for legal review. Never mail an unconsented list.

## Examples

- Bad: "Write a newsletter": ask nothing, take five links from headlines, subject "Big news inside".
- Good: ask for reader, promise and cadence; read each source; lead with the one item that matters; return the draft with sources, checks run and the approval ask.
- Bad: "Grow the list": buy addresses. Good: a signup page stating the promise, a welcome issue that delivers it, a referral reward, recommendation swaps.

## Output format

- Program brief as newsletter-program.md: reader, promise, format, cadence and slot, names, growth plan, measures.
- Issue draft as issue-<date>.md: subject, preheader, From name, body, links with source and read date, QA results, approval ask.
- After-send review: clicks per link, replies, unsubscribes, complaints, one change.

## Checklist

- [ ] The promise is one sentence and the format fits it.
- [ ] Every curated item was read at its source, dated and credited.
- [ ] One lead item, one primary call to action, one reply prompt.
- [ ] Final platform render checked after personalization and tracking, or outstanding checks marked pending; HTML kept below Gmail's clipping threshold, alt text and plain-text part confirmed.
- [ ] Sponsor blocks labelled "Ad" or "Sponsored Advertising Content".
- [ ] Footer has unsubscribe and postal address; region rules flagged.
- [ ] Benchmarks cite source and year; opens are not a result.
- [ ] Draft marked for approval; nothing was sent.
