---
name: outreach-compliance
title: "Email Compliance: CAN-SPAM, GDPR, TCPA, Call Laws"
description: "Cold email and call rules by region: CAN-SPAM, GDPR, PECR, CASL, TCPA, do-not-call, recording consent. Use before contacting leads in a new country."
license: Apache-2.0
compatibility: "Environment-independent. Any OS."
rules:
  - content(compliance) content(outreach)
  - content(gdpr) content(email)
  - content(can-spam)
  - content(unsubscribe) content(cold)
  - content(tcpa)
  - content(call recording)
  - content(do not call)
  - content(casl)
  - content(pecr)
  - match((?i)\bcold\s+(email|emails|outreach|calls?|sequences?)\b)
  - match((?i)\b(germany|german|canada|canadian|uk|france)\b.{0,40}\b(cold|outreach|prospect\w*|leads?)\b)
---

## Overview

Outreach law depends on the recipient's location and whether the message is commercial. This skill gives drafts the right flags and says when to ask counsel. It is a guardrail checklist, not legal advice, and never certifies a campaign as lawful.

Laws change. State the recipient jurisdiction in the plan; confirm with counsel before scaling.

## Mental model

Four questions decide the guardrails: where is the recipient, is the address corporate or personal, is there consent or a recognised basis, and can the recipient opt out easily. Answer per recipient group.

## Rules

### Jurisdiction flags

As of 2026-12. (practitioner) marks a fact from law-firm or vendor summaries, not the statute page.

| Region | Commonly applicable position for B2B cold email | Flag |
|--------|-----------------------------------------------|------|
| US (CAN-SPAM) | Allowed without prior consent if truthful; B2B email is not exempt (FTC guide) | Accurate sender and subject, clear and conspicuous ad disclosure (unless prior affirmative consent), valid postal address, opt-out honoured within 10 business days. Up to USD 53,088 per violating email (no 2026 FTC adjustment) |
| US states (privacy laws) | California's privacy act (CCPA) covers business contact data (B2B exemption ended 2022-12-31). It applies above a threshold, for example revenue over USD 26,625,000 (next adjusted January 2027) or data on 100,000 or more residents | Privacy notice at or before collection; honour opt-outs of sale or sharing. California residents can have all registered brokers delete their data in one request (DROP), so re-check bought or enriched lists before each send |
| Canada (CASL) | Consent required. Implied consent covers a conspicuously published address, or one the person gave you, when the message relates to their business role and no refusal statement is attached | Identification, working unsubscribe honoured within 10 business days, unsubscribe address valid for 60 days after the send (unchecked; confirm with counsel). Private right of action (sections 47 to 51): never in force; check its current status with counsel |
| Germany | UWG 7(2) no. 2: email ads without prior express consent are an unacceptable nuisance, B2B included. 7(3) exception: address from a sale, own similar goods only, no objection, opt-out notice at collection and every use | Do not cold-email without counsel sign-off |
| France | Prior consent is not always required for B2B email related to the person's professional role (CNIL) | Say who you are and why you have the address, give an opt-out, keep tracking pixels out of the first touch (CNIL is silent on pixels; ask counsel) |
| Netherlands, Spain, Italy | Netherlands (Tw 11.7): consent; B2B exception for contact details the recipient designated and published for such messages; narrow further exceptions exist (own similar products to customers; recipients outside the EEA). Spain (LSSI article 21): banned unless requested or expressly authorised; exception only for a prior contract and similar own products. Italy (Codice privacy article 130): the Garante applies the consent rules to companies too | Consent-first; counsel sign-off |
| EU other | Member states set consent rules for emailing companies (ePrivacy Directive Article 13(5)); GDPR applies to every named person | Record lawful basis and data source; counsel confirms the country rule |
| UK (PECR/UK GDPR) | Corporate subscribers (companies, LLPs, government bodies) may be emailed with identification and an opt-out; sole traders and some partnerships count as individuals: consent or soft opt-in | PECR fines up to GBP 17.5 million or 4% of worldwide turnover for conduct from 2026-02-05 (Data (Use and Access) Act 2025); earlier conduct is enforced under the old rules |
| Switzerland | Opt-in for automated mass email advertising; a seller may mail similar products to buyers offered an opt-out at sale | Identify the sender, free easy opt-out in every message |
| Australia | The Spam Act needs consent (express or inferred), sender identification and an unsubscribe facility. A published address gives inferred consent only if conspicuously published for a role, with that person's agreement, no "no unsolicited messages" statement, and a message relating to that role | Withdrawal of consent takes effect after 5 business days (Schedule 2 clause 6); address harvesting is banned |
| New Zealand | The Unsolicited Electronic Messages Act needs consent, accurate sender details and a working unsubscribe | No address-harvesting software |
| Singapore | The Spam Control Act sets unsubscribe and labelling duties | Remove the address within 10 business days of an unsubscribe; the Do Not Call Registry excludes marketing messages sent to an organisation for its own purposes, but covers a call or text to the same person in a personal capacity; confirm with counsel |
| Japan | Opt-in for advertising email under the Act on Regulation of Transmission of Specified Electronic Mail, with exceptions for existing relationships | Hold until counsel confirms the exception |
| Brazil | (practitioner) Legitimate interest (LGPD article 7, IX) is the usual B2B basis, with a documented balancing test; bought lists fit poorly | Document the test, opt out in every message, record the source |
| India | DPDP Rules notified November 2025; most duties, including notice and consent, start about 18 months later (around 2027-05-13; sources differ on some dates) | Plan notices now; check the Gazette notice |

Limits come from Spam Control Act 2007 Second Schedule 2(7) and Spam Act 2003 Schedule 2 clause 6; read the current text.

For any other region, or when a row says counsel, ask counsel in that country.

When the contact's data was not collected from them, GDPR Article 14 requires telling them who you are, why you hold the data and where it came from: at the first contact if you use it to contact them, and within one month at the latest.

### Calls and texts

Calls and texts follow separate rules from email. Check the registry before any call list or automated text.

United States:

- US calls and texts fall under the Telephone Consumer Protection Act (TCPA) and the National Do Not Call Registry. Screen every list against the registry and your opt-out list. Federal rules bar residential solicitations before 8 a.m. or after 9 p.m. at the called party's location (47 CFR 64.1200(c)(1)); some states are narrower.
- A generated voice counts as an artificial voice (FCC ruling of 2024-02-08), so AI calls need the prior consent prerecorded calls need. An FCC proposal to require an AI disclosure at call start (FCC 24-84): no final rule found; check the current status (practitioner).
- The FCC's one-to-one consent rule (consent naming one seller) was vacated by the Eleventh Circuit on 2025-01-24; it never took effect.
- Consent can be revoked by any reasonable means; honour it promptly. FCC order 26-67 took effect 2026-11-25: an informational opt-out can be limited to that category; a telemarketing opt-out still ends all telemarketing from that caller; a caller may name an exclusive revocation method (key-press, standardized reply words, or a named website or number) if it discloses the method on each call or text. A text may disclose only STOP, but honour any standardized word (stop, quit, end, revoke, opt out, cancel, unsubscribe). A pending proposal would shorten the 10-business-day deadline.
- Since McLaughlin Chiropractic v. McKesson (Supreme Court, 2025-06-20; practitioner), courts are not bound by FCC readings of the TCPA, so case law differs by circuit.
- State mini-TCPA laws can be stricter; apply the strictest rule covering the recipient's state. Florida (Stat. 501.059): written consent, which a checked box can satisfy; for texts the person replies STOP and the sender has 15 days to stop; USD 500 or actual damages, up to triple if willful. Texas (SB 140, from 2025-09-01): texts and images count as telephone solicitations, enforceable under deceptive-trade-practices law, including private suits; the Attorney General says consent-based texting needs no registration (practitioner). Oklahoma (15 O.S. 775C): USD 500 or actual damages, trebled if willful; three calls in 24 hours per subject (practitioner; confirm with counsel). Washington (RCW 19.190.070): a commercial text needs clear, affirmative advance consent. Maryland: three calls a day (practitioner; whether texts count is unsettled). Check the state's statute.

United Kingdom: screen call lists against the Telephone Preference Service (TPS) for individuals and the Corporate TPS (CTPS) for companies. Calling a registered number needs explicit consent. Show the caller's number.

Elsewhere: send call and text plans to counsel in that country.

### AI voices, AI agents and AI-written outreach

- EU AI Act Article 50 applies from 2026-08-02 (Regulation 2026/1744); systems already on the market get a four-month transition for machine-readable output marking only, so check the current text for its end date. A chatbot or voice agent talking to a prospect must be designed so people are told it is AI, unless that is obvious to a reasonably well-informed person, and a deployer labels a deep fake such as a cloned voice. Text needs a label only when published to inform the public, and not under human editorial control, so a one-to-one email needs none under Article 50; check national rules. Say when a bot writes or speaks.

### Recording calls and using AI notetakers

Recording is a separate consent question from calling.

- Federal law and most US states need one party's consent, but about a dozen states need every participant, including others beyond this list. A January 2026 law-firm survey names California, Florida, Illinois, Maryland, Massachusetts, Montana, New Hampshire, Pennsylvania and Washington as every-party states; check the state. Statutes checked: California Penal Code 632 (all parties to a confidential communication; section 637.2 damages of USD 5,000 or triple actual damages, not re-checked), Florida 934.03 and Maryland 10-402 (all parties give prior consent), Washington RCW 9.73.030 (a recorded announcement counts), Montana 45-8-213 (no hidden-device recording without all parties' knowledge). Illinois, Massachusetts, New Hampshire and Pennsylvania are unchecked.
- An AI notetaker bot that joins a meeting is a recording. In In re Otter.AI Privacy Litigation (Northern District of California, 2026) the court let wiretap claims go on and dismissed other claims, many with leave to amend; the case is not decided.
- Rule: at the start of every call or meeting, say it will be recorded or transcribed and get a spoken yes from each person before the recorder or bot starts. If anyone declines, stop recording.
- Across borders, apply the strictest rule among the participants' locations.
- For recipients in the EU or UK, record the lawful basis and give a privacy notice for the recording as well.

### Always in every commercial message

- Truthful sender identity and subject, a working free opt-out that is honoured, a postal address where required.
- Suppression: opted-out addresses never re-enter any list or sequence.

### Personal data

Record each contact's source and your reason for contacting them. Collect only what the message needs. Do not scrape private data. Handle access and deletion requests promptly. For EU or UK data, note the lawful basis and send the Article 14 notice.

### Platform rules

LinkedIn's User Agreement bans automation of invites and messages; keep those touches manual. Respect each platform's terms in any scripted flow.

### Sector flags

Investor outreach, health, finance and political messages carry extra rules; counsel first. For paid creator relationships, require a clear disclosure with the endorsement.

### When to stop and escalate

Escalate to counsel for Germany, the Netherlands, Spain, Italy, Canada without clear implied consent, Switzerland, Japan, India, personal addresses, a regulated sector, any list of unclear origin, or a plan that uses automated dialling, AI voices, AI chat or voice agents, or recording.

## Examples

Bad: "It's B2B, so send to the whole list."

Good: "List split by country. US and UK corporate addresses: identification and opt-out. Canada: published addresses with a relevant role only. Germany held for counsel."

## Checklist

- [ ] Recipient jurisdiction identified per group?
- [ ] Sender identity, address, and opt-out present in the draft?
- [ ] Opt-out suppression defined and permanent?
- [ ] Contact source and reason recorded?
- [ ] Platform terms respected, no LinkedIn automation?
- [ ] Regulated or uncertain groups sent to counsel?
- [ ] AI voice, AI agent or recorder disclosed, with consent where needed?
