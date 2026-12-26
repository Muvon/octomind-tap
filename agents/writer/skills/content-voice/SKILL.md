---
name: content-voice
title: "Writing Voice: Write Like a Human for Your Reader"
description: "Clear writing for your reader: name what they came for, use their words, test each line, keep the author's facts and voice. Use to draft or rewrite prose."
license: Apache-2.0
compatibility: "Text editing and source material; network access for current policy or factual checks."
rules:
  - content(humanize)
  - match((?i)\brewrite\s+(this|the|my)\s+(article|blog|post|copy|content|draft|piece|writing)\b)
  - match((?i)\b(write|writing|draft|drafting|create|produce|deliver)\s+(?:(?:me|us)\s+)?(?:(?:an?|one|the|our|\d+|two|three|four|five|six|seven|ten|several|some|a\s+few|this|long[- ]form|long|short|finished|proper|full|thorough|researched|detailed|comprehensive|in[- ]depth|complete|definitive|seo|pillar|how[- ]to|beginner'?s|ultimate|practical|step-by-step|well-sourced|cited|source-backed|standalone|concise|cohesive|useful|helpful|evergreen|original|unique|new|english|blog|website|reader-first|best[- ]fit|\d[\d,]*[- ]word|(?:series|set|batch|cluster)\s+of)[, ]+(?:and\s+)?){1,10}(articles?|guides?|explainers?|blog\s*posts?|blogs?|posts?|copy|pieces?|essays?|newsletters?)\b)
  - match((?i)\b(make|sounds?)\b.*\b(human|natural|authentic|less\s+ai|less\s+robotic)\b)
  - match((?i)\b(ai|gpt|llm)[-\s]?(generated|sounding|tone|copy|writing|text|prose)\b)
  - match((?i)\bdead\s+vocabulary\b)
  - match((?i)\b(content|copy|article|blog|writing)\s+voice\b)
  - match((?i)\b(tone\s+of\s+voice|brand\s+voice|writing\s+voice)\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|clarify|polish|shorten|edit|give|need)\s+(?:(?:me|us|the|a|an|our|my|this|your|new|some|short|better|clear|clearer|simple|full|main|text|texts|copy|words|wording|content|headlines?|subheadlines?|hero|and|of|for|on)\s+){0,8}(landing|home|pricing|product|about|features?|sign-?up|checkout)[- ]?(us\s+)?page\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|clarify|polish|shorten|edit|give\s+me|need)\b[^.!?\n]{0,60}\b((ui|ux|product|website|app|interface|in-app)\s+(copy|text|texts|strings|wording)|microcopy|empty[- ]states?|button\s+(labels?|text|copy)|error\s+(messages?|text|copy|states?)|tooltips?|(warning|confirmation|onboarding|consent)\s+(messages?|dialogs?|text|copy|screens?))\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|polish|shorten|edit|turn|give\s+me|need)\b[^.!?\n]{0,60}\b((welcome|receipt|reminder|renewal|cancell?ation|password[- ]reset|trial[- ]\w+|service|transactional|confirmation|invoice|price[- ](change|increase|rise))\s+(e-?mails?|messages?|notices?)|(e-?mails?|notes?|letters?|messages?|notices?|announcements?)\b[^.!?\n]{0,40}\b(customers?|users?|subscribers?|members|clients)|help\s+(pages?|articles?|cent(er|re)\s+(pages?|articles?|texts?))|support\s+articles?|faq(\s+(page|answers?))?)\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|polish|shorten)\b[^.!?\n]{0,30}\b(e-?mails?|messages?|texts?|notices?|dialogs?|warnings?|screens?)\b[^.!?\n]{0,30}\b(people|they|users?|customers?|members|visitors|(our|the|my)\s+(app|site|system|product|shop)|we)\s+(get|gets|receive|receives|see|sees|sends?|shows?)\b)
  - match((?i)\b(announce(ment)?|tell(ing)?)\b[^.!?\n]{0,60}\b(price\s+(increase|rise|change)|(rais|chang|increas)(e|es|ing)\s+(our\s+|the\s+)?prices?|outage|downtime|data\s+loss|shut(ting)?\s+down)\b)
  - match((?i)\b(nobody|no\s+one|people|users|customers|visitors)\b[^.!?\n]{0,30}\b(understands?|gets?|confused\s+by)\b[^.!?\n]{0,30}\b(page|site|screen|app|message|email|text|copy)\b)
  - semantic(write this in a more human voice)
  - semantic(make this copy sound natural and authentic)
  - semantic(fix the tone of this writing)
  - semantic(rewrite this article so it does not sound robotic)
  - semantic(remove AI patterns from this draft)
  - semantic(polish this content to read like a real person wrote it)
---

## Overview

Write text this reader can use, in the author's voice. Start from what the reader came for, say it in words they use, and test each line against that need before you polish style. Use it for drafts and rewrites of articles, pages, emails, posts and scripts. The skill for the format adds its own rules.

## Mental model

Text often sounds machine-made because it holds too little for this reader: it would fit anyone, so it tells nobody anything. Swapping words does not repair that. The missing fact, decision or example does. Natural writing can be formal, technical or brief, without slang, mistakes or drama.

## Rules

### Name the reader's need first

Before the first line, write this down for yourself. It does not go into the copy.

> As <who>, <what just happened>, I need to <know, decide or do>, so that <result>.

- Take the need from evidence: the brief, search queries, support mail, reviews, forum posts, the link that brings them here. With none of these, write down what you assume and say so in the handoff.
- Note how much they know already, what is at stake and how long they will give it. Near money, health, consent, deletion or lost data, be exact and calm, and skip jokes.
- For a page, article, email or help text, list the 3 to 6 questions this reader must be able to answer afterwards. Include the awkward ones: what it costs, what can go wrong, what happens if they do nothing, how to stop. Answer each in the text. If the material holds no answer, name the gap in the handoff.
- For a short post, a reply or a small fix, the sentence is enough. For a story, essay or review, the need can be a feeling, a view or the pleasure of reading, and no question list is needed.
- Two kinds of reader: write for the main one and give the other a section or a link.
- A reader who is choosing or buying has four forces at work: what pushes them away from today's way, what pulls them to this, what worries them, and which habit holds them. Answer the worry and the habit too.

### Use the reader's own words

- For text that persuades or helps, collect how readers describe the problem before you draft: supplied mail, calls and reviews first, then public reviews and forum posts. Keep the phrases as written, with their source, and use the ones several people repeat. Leave product and customer names out of search queries, and don't publish a private message without permission.
- When you hesitate between two wordings, look up how people say it. With no result, take the plainer one and mark it "not grounded" in the handoff.
- Use the reader's standard term over a coined one. If the subject has its own term, map it once to the known one. Define a term before you reuse it. Config keys and class names appear only in code formatting, where the reader needs them to find something.

### Get the author's material

- When the piece rests on the author's experience, decisions or customers and the brief holds little of it, ask before drafting: what happened, what it cost or changed, what they would tell a friend in the same place. Send up to three open questions in one message for a page, article or longer piece, one for a short post. When the material is already there, don't ask.
- When the user cannot be asked, write a shorter piece from what is there and list the details that would improve it. Never fill the gap with an invented test, customer, quote or feeling.
- Follow approved samples for register, terms, humor and level of detail. With no samples, use clear, restrained prose. First person is for experience the speaker supplied. Don't borrow another person's identity or invent a persona.

### Put things in the reader's order

- Lead with the answer, fact, change or decision they came for, then the detail. A feature or story may open on a documented scene when the scene leads to the point.
- Give each section one reader question. Let its heading say the answer or name the task. Merge two sections with the same answer; cut one that answers nobody's question.
- Skim test: read only the title, headings, first sentences, links and buttons. They must already give the point, the cost or main condition, and the next step.
- Put evidence next to the claim it supports, and a limit, price or condition where the reader decides, not at the end.

### Write to one person

Accurate facts in a row still read like a filled-in form. For running text (not labels, errors or steps):

- Picture one reader and write what you would tell them across a table. Say what a fact means for them, then the fact: "You miss one lesson, not the course: the recording stays up for a week." Work out a figure only from numbers in the source, and only for this reader's case. Without their numbers, give the unit price alone; a made-up size reads as a mistake.
- Tie facts together with the reason that connects them: so, because, but, until, which means. When three sentences in a row have the same shape, two of them usually belong together.
- Say each fact once, where the reader needs it. A process told in prose and again as steps is told once too often.
- Break the paragraph where the thought turns. A caveat, an exception or a bad result gets its own paragraph, not the tail of another one. A heading over one or two lines makes a form, so let short texts run as paragraphs.
- Let the person behind the text show where the material has one: who saw the problem, what they decided, what they would do differently. Keep the author's own odd or exact phrases; they are the first thing smoothing removes. Every event, thought and feeling in a first-person text needs a line in the notes. "We argued about it" or "by then it was too late" is an invented fact, even when it sounds likely.

### Test every line

| Test | Fails | Passes |
|---|---|---|
| Need: does it help with what they came for? | We are thrilled to share some news. | Your plan renews on 4 May. |
| Outcome: does it say what they end up with? | A robust sync engine. | Your phone and laptop show the same list. |
| Swap: could a competitor print it unchanged? | Work the way you want. | Reads the PDF timetable your school sends. |
| Picture: can they see it happen? | Fewer interruptions. | It rings only for calls from your list. |
| Say it: would you say it aloud to this person? | Utilization of the feature is optional. | You don't have to use it. |
| Pointer: is it clear what "it" and "this" mean? | Set it once and it handles that. | Set the time once; the backup runs every night. |
| Term: does this reader know the word? | Idempotent retries. | Sending it twice won't charge you twice. |

- Repair a failing line with the missing fact from the material, or cut it. Another adjective is not a repair, and neither is a detail you made up.
- Outcome and Swap are for text that has to persuade. Labels, errors, steps and table cells are short on purpose: they pass when they are true, clear and tell the reader what to do. In stories and essays, use Picture and Say it only. Even a short, plain line fails if it says nothing.
- Then compare the lines with each other. These are faults: a price, limit or promise said two ways, one thing under two names, a heading that promises more than the text holds.

### Keep the facts and the author

- Preserve numbers, names, quotations, dates, technical terms, conditions and uncertainty. A smoother sentence must not make a claim stronger, and an edit must not turn the author's position into a balanced one.
- State an evidenced position plainly. "In this sample" and "under these conditions" stay when the claim depends on them.
- A comparison names the alternative and the measure, with the same machine, model or input. Without both in the source, it goes.
- Name the members of a set when the source does ("PostgreSQL, MySQL and SQLite", not "major databases") and mark a partial list as partial. Call the product by its name.
- A headline makes sense to a stranger. Wordplay can sit beside a literal line, not replace it.
- Keep one word for one thing. "Users", "customers" and "buyers" may be different people.

### Rhythm and signs of machine text

- Read it aloud. Split a sentence that holds two ideas, usually past 25 words, join choppy ones and correct accidental errors. Set no quotas for contractions, fragments, sentence length or punctuation, and never add typos, slang or an invented "I" as camouflage.
- Prefer verbs and named actors. Use the passive when the actor is unknown or does not matter.
- Cut words that claim ease, speed or weight without a measure: easily, simply, just, very, seamless, powerful, crucial. Literal and technical uses are fine.
- Look again at these; one alone proves nothing: "not X, but Y", threes for rhythm, a trailing "-ing" comment (", making it easier to"), "experts say", "serves as" or "boasts" for "is" or "has", padded adjective lists, buzzword compounds ("-grade", "-first"), stacks of one-line paragraphs, a dash before a punchline, a sentence that announces the next one, self-declared candour, title-case headings, emoji bullets, a bold label on every bullet, chatbot residue ("I hope this helps"), a "challenges and outlook" ending, a closing line that repeats the point as a slogan or asks "Agree?". Several together mean the passage says too little: go back to the facts.
- End after the point, a next step or an open question that belongs to the subject. Headings, lists and tables are for finding and comparing, not decoration.

## Examples

Source: the app exports CSV; import is not supported. The reader is about to move their data.

- Before: This revolutionary update unlocks seamless data freedom.
- After: You can export your data as CSV. You can't import CSV.

"You can't import CSV yet" would promise a feature the source does not mention.

Source: a 1M-row import took 40 s; on the same laptop, Tool B took 95 s.

- Before: Blazing-fast imports that leave the competition behind.
- After: Imports 1M rows in 40 s on a laptop. Tool B takes 95 s on the same machine.

Source: the pool is closed from 3 to 14 June; the gym and classes stay open. The reader swims on Tuesdays.

- Before: As part of our ongoing commitment to excellence, we are enhancing our aquatic facilities.
- After: The pool is closed from 3 to 14 June. The gym and classes stay open.

## Checklist

- [ ] The reader's need was written down before the draft, and the opening serves it.
- [ ] Each question on the list has an answer in the text, or the gap is named in the handoff.
- [ ] Headings, first sentences and links alone give the point, the main condition and the next step.
- [ ] Every line passes the tests that fit it, repaired with facts from the material.
- [ ] Running text tells one person what the facts mean for them, connects them, and says each once.
- [ ] Facts, conditions, uncertainty and the author's position are unchanged; every experience and quote belongs to the named speaker.
- [ ] Assumptions, gaps and "not grounded" wordings are in the handoff, not in the copy.
