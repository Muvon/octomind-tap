---
name: outreach-deliverability
title: "Cold Email Deliverability: SPF, DKIM, DMARC, Warmup"
description: "Cold email deliverability: SPF, DKIM, DMARC, sending domains, warmup, volume caps, list hygiene. Use when planning outreach setup or fixing spam placement."
license: Apache-2.0
compatibility: "Needs DNS access for the sending domain to apply changes. Any OS."
rules:
  - content(deliverability)
  - content(spam folder) content(email)
  - content(warmup) content(domain)
  - content(spf) content(dkim)
  - match((?i)\b(blocklist\w*|blacklist\w*)\b.{0,40}\b(domains?|emails?|IPs?|sending|mailbox\w*)\b|\b(domains?|IPs?|mailbox\w*)\b.{0,40}\b(blocklist\w*|blacklist\w*|burned)\b|\b(postmaster\s+tools|spamhaus)\b)
---

## Overview

Outreach fails silently when mail lands in spam. Deliverability needs authenticated sending domains, gradual volume, clean lists, and messages readers do not mark as spam. Cold email is unsolicited, so the provider rules below are a floor, not permission. M3AAWG (the anti-abuse industry group) takes the position that using deceptive or misleading delivery methods to send unsolicited email, cold email included, is abusive (M3AAWG Position on Cold Email, Nov 2025). This skill designs and diagnoses; it does not send.

As of 2026-12 (sources checked 2026-12-20): Gmail enforcement has been ramping since November 2025; Outlook.com rejects non-compliant mail at 5,000 or more a day since 2025-05-05 with 550 5.7.515; Postmaster Tools v2 has no reputation dashboards (legacy interface retirement postponed); Validity's Heatwave blocklist of synthetic warming exists since 2026-09-03.

## Mental model

Gmail tracks volume and feedback per domain and per IP address. A cold campaign borrows reputation; a complaint spike spends it. Below, provider rule means a mailbox provider's own page states it; practitioner norm means only sending-tool vendors or operators publish it.

## Rules

### Provider requirements

| Provider | Applies to | Requirement |
|----------|-----------|-------------|
| Google (personal Gmail recipients) | All senders | SPF or DKIM, valid forward and reverse DNS, TLS, RFC 5322 format, spam rate in Postmaster Tools below 0.3% |
| Google | Bulk senders: close to 5,000 messages a day or more to personal Gmail from one primary domain, subdomains counted together, status permanent once reached | SPF and DKIM and DMARC (p=none is enough), From domain aligned with the SPF or the DKIM domain (one is enough), one-click unsubscribe for marketing and subscribed messages |
| Yahoo | All senders | SPF or DKIM, spam rate below 0.3%, valid forward and reverse DNS |
| Yahoo | Bulk senders, no published threshold | SPF and DKIM, DMARC at least p=none and passing, one-click List-Unsubscribe plus a visible link for marketing and subscribed messages, unsubscribes honoured within 2 days |
| Outlook.com consumer addresses (hotmail, live, outlook.com) | Domains sending 5,000 or more a day | SPF pass, DKIM pass, DMARC at least p=none aligned with SPF or DKIM |

- Google's wording on unsubscribe: "Marketing messages and subscribed messages must support one-click unsubscribe". Its FAQ adds that one-click is "required only for marketing and promotional messages" and that recipients decide what a message is. Neither rule names cold outreach, and Yahoo publishes no bulk threshold (Google's is close to 5,000 a day). Unsubscribe and sender-identity duties under CAN-SPAM, CASL and ePrivacy apply at any volume. Add RFC 8058 headers (`List-Unsubscribe` plus `List-Unsubscribe-Post: List-Unsubscribe=One-Click`) and honour opt-outs within 48 hours, since skipped opt-outs become complaints. Google says aligning both SPF and DKIM will likely become required.
- Enforcement: Gmail has been ramping up since November 2025, with temporary and permanent rejections (4.7.x and 5.7.x codes name the failed check). Above a 0.3% spam rate a bulk sender gets no delivery support; eligibility returns after 7 consecutive days below 0.3%. Microsoft rejects non-compliant mail at 5,000 or more a day with "550 5.7.515" since 2025-05-05 (post updated 2025-04-30); its postmaster page still carries older junk-first wording. Safe-sender lists do not bypass it; Microsoft has announced no later date.
- DKIM keys: 1024 bits is the minimum for Gmail and Yahoo; Google recommends 2048.

### Infrastructure

- Separate sending domains for outreach, never the primary company domain. Google counts subdomains together and practitioners say they partly inherit reputation, so register separate domains. Use variants of your own brand with the real company name, signature and website, not throwaway domains. M3AAWG names lookalike domains and multiple sending accounts used to avoid spam filters as deceptive.
- SPF: one record per domain, at most 10 DNS lookups (RFC 7208; more gives a permanent error). DKIM: 2048-bit where the host supports it. DMARC: publish `p=none` with an `rua` reporting address, aligned with the From domain. Google's path: p=none for about a week, quarantine on 1 to 10% of mail, raise it, then reject. Outreach-only domains meet provider rules at p=none.
- If the sending tool uses its own return-path domain, SPF aligns to the tool, so DKIM on your domain carries DMARC alignment. A custom tracking domain keeps link reputation yours but does not itself improve inboxing; plain text with tracking off avoids tracking links (practitioner norm).
- MX records on the sending domain so replies arrive (practitioner norm). No provider page checked publishes a minimum domain age or website requirement; Google recommends authenticating the domain that hosts your public website.
- Mailboxes per domain: 3 to 5 (Smartlead FAQ, 2026), each with a real name and signature. Workspace and Microsoft 365 mailboxes send from the vendor's IPs, so the domain is what you control (inference).
- Keep outreach mailboxes in a tenant separate from the company's real mail (practitioner norm, inferred from Google's spam policy reserves the right to suspend a single user and, when the problem is domain-wide, "the entire account" with admin access to all Workspace services). Separate domains and mailboxes are for risk isolation and capacity, with the real brand visible, never to hide the sender or dodge a limit.

### Mailbox vendor limits

- Google Workspace per user per day: 2,000 messages (1,500 mail merge, 500 trial), 10,000 total recipients, 3,000 external, 2,000 unique external. After a limit, sending stops for up to 24 hours; limits can change.
- Exchange Online per mailbox: 10,000 recipients a day, 30 messages a minute, plus a tenant external-recipient limit that scales with licences (5,000 a day for trials). Microsoft says bulk email "isn't a supported use of the service, and is permitted only on a best-effort basis", and blocks accounts over undisclosed limits.
- Google's Cloud acceptable use policy bars facilitating "unsolicited mass email... ('spam')", with suspension or termination as the consequence.

### Warmup and volume

- Provider rule (Google): raise volume slowly, send at a consistent rate, start with engaged recipients, never double volume suddenly, and cut volume when bounces or deferrals appear. On Google's 4.7.28 quota error, stop for 10 minutes, then resume from one connection.
- Automated warmup pools are the risky part. In late 2022 Google told Gmail API warmup vendors to disable warming by 2023-02-13 under its API policy against using multiple accounts to circumvent filters. M3AAWG calls simulated subscriber engagement unacceptable. On 2026-09-03 Validity launched Heatwave, a domain blocklist of synthetic warming, over 1 million domains at launch; Spamhaus and SURBL use or evaluate it, and warming listings do not expire. Validity's line: real, permissioned recipients are legitimate; automated mailboxes in a closed pool are deceptive. The effect of a listing on placement has not been independently measured (Warmy, 2026). Do not enrol outreach domains in warmup pools.
- Manual ramp, practitioner norm: 2 weeks of real one-to-one mail only (no vendor figure; Smartlead's 14 days are automated warmup, which this skill rules out), then cold mail at 10 to 15 a day per mailbox, adding about 5 a week (lemlist).
- Vendor ceilings per mailbox: Smartlead 25 to 30 cold a day; lemlist 25 to 30, with campaign plus warmup at most 50; Woodpecker 25 to 35, never above 50. Smartlead's median mailbox sent 14 a day (Smartlead, 2026 H1, 850M emails). No mailbox provider publishes a figure.

### Hygiene

- Verify addresses before sending. Hard bounces under 2% are healthy; Amazon SES reviews accounts at 5% and may pause at 10%; Smartlead says pause above 5%. Even a freshly verified list bounces around 1% (Smartlead).
- Catch-all domains accept any address, so verification cannot confirm the person. Send them in small batches, away from new mailboxes; stop if bounces pass 2% (practitioner norm).
- M3AAWG lists spam-trap hits, blocklisting, high unknown-user bounces and high complaint rates as the signs of cold email. No purchased or scraped lists. Google tells senders not to buy addresses or mail people who never signed up.
- Remove hard bounces, unsubscribes and complaints immediately and permanently. Never re-contact someone who opted out, on any domain or sequence.

### Content

- Plain text, one link, no attachments, no tracking pixel on first touch (practitioner norm).
- Google's formatting rules: only actual senders and recipients in the From and To headers, no "Re:" or "Fwd:" subject prefix unless real, no misleading display names, no hidden HTML content. No misleading subjects.
- Individual copy: identical bodies at scale are easier to cluster and filter. Spam words are a weak signal; authentication, complaints and engagement matter more.
- Google does not track open rates and cannot verify third-party ones, so opens are not a deliverability measure.

### Targets and thresholds

| Metric | Working target |
|--------|----------------|
| Spam complaint rate | Under 0.1% (Google's target), hard ceiling 0.3% (Google, Yahoo) |
| Bounce rate | Under 2% |
| Replies and meetings | The success measure |

### Monitoring

- Google Postmaster Tools v2: Compliance status, Spam rate, Feedback loop (needs a Feedback-ID header), Authentication, Encryption, Delivery errors. The Domain and IP Reputation dashboards are absent from v2; Google has postponed deprecating the legacy interface, which may still show them. Data needs enough daily Gmail volume and lags about 24 hours, so low-volume domains often show nothing.
- Microsoft SNDS reports on individual IP addresses you control, so it likely helps little on Workspace or Microsoft 365 mailboxes (inference).
- Blocklists that matter: Spamhaus DBL (removal only through its checker) and Validity Heatwave (lookup is exact-match, and "not listed" is no certification).
- Seed tests are an indicator, not a prediction: seed mailboxes have no history with you and results shift a few percent per run (Smartlead). Re-test and compare trends.

### Diagnostic order

When mail is not landing, check in this order and change one thing at a time:

1. Authentication: SPF, DKIM, DMARC pass and align.
2. Domain age and warmup state, including any warmup pool.
3. List quality and bounce rate.
4. Volume and sending pattern.
5. Copy: spam words, links, tracking, length.
6. Complaints and blocklists.

### Recovery after a sending restriction

1. Pause the affected campaign across domains, accounts, and mailboxes. Keep all suppression records active.
2. Find the cause with the diagnostic order: bounce codes, spam rate, blocklist lookups.
3. Fix the cause first: list, authentication, volume, any warmup pool.
4. Request removal where listed. A Heatwave warming listing is not removed by stopping; Validity reviews only claims of misattribution, 2 to 5 business days.
5. Do not resume while the restriction or its underlying cause remains. Recheck the provider's status and policies, the recipient eligibility and suppression records, and the bounce and complaint evidence before resuming permitted mail. Do not switch domains or accounts to bypass a restriction.

### Shared rules

Before any send, verify that the sending service permits the proposed use and that each recipient is eligible under the applicable consent, opt-out and sender-identity rules. Gmail's Program Policies prohibit using Gmail to distribute unsolicited commercial mail. A working address or successful delivery check does not establish permission. Permission for phone marketing does not carry over to email.

## Examples

Bad: "Send 500 a day from our main domain tomorrow, with a warmup pool."

Good: "The provider flagged the campaign, so pause it, keep opt-outs suppressed, and request review after fixing the cause. A verified address does not override the sending policy or the recipient's eligibility."

## Checklist

- [ ] Outreach sent from separate domains in a separate tenant, not the primary one?
- [ ] SPF within 10 lookups, DKIM signing, DMARC with a reporting address, alignment confirmed?
- [ ] No warmup pool; manual ramp with real recipients?
- [ ] Per-mailbox volume within vendor ranges and rising gradually?
- [ ] Lists verified, bounces under 2%, catch-alls limited, opt-outs suppressed permanently?
- [ ] One-click unsubscribe headers and 48-hour opt-out handling in place?
- [ ] Complaint and bounce kill rules defined?
- [ ] Sending-service policy and recipient eligibility confirmed? Restrictions resolved, not bypassed?

## Scope

This skill covers email only. LinkedIn automation violates its User Agreement; keep those touches manual.
