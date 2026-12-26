---
name: product-copy
title: "UX Writing and Product Copy: Pages, Errors, Emails"
description: "UX writing and product copy: landing pages, buttons, error messages, empty states, service emails, price-rise and outage notes, and help pages."
license: Apache-2.0
compatibility: "Needs read access to the product's code or a fact sheet; web search helps to find how users describe the problem."
rules:
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|clarify|polish|shorten|edit|give|need)\s+(?:(?:me|us|the|a|an|our|my|this|your|new|some|short|better|clear|clearer|simple|full|main|text|texts|copy|words|wording|content|headlines?|subheadlines?|hero|and|of|for|on)\s+){0,8}(landing|home|pricing|product|about|features?|sign-?up|checkout)[- ]?(us\s+)?page\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|clarify|polish|shorten|edit|give\s+me|need)\b[^.!?\n]{0,60}\b((ui|ux|product|website|app|interface|in-app)\s+(copy|text|texts|strings|wording)|microcopy|empty[- ]states?|button\s+(labels?|text|copy)|error\s+(messages?|text|copy|states?)|tooltips?|(warning|confirmation|onboarding|consent)\s+(messages?|dialogs?|text|copy|screens?))\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|polish|shorten|edit|turn|give\s+me|need)\b[^.!?\n]{0,60}\b((welcome|receipt|reminder|renewal|cancell?ation|password[- ]reset|trial[- ]\w+|service|transactional|confirmation|invoice|price[- ](change|increase|rise))\s+(e-?mails?|messages?|notices?)|(e-?mails?|notes?|letters?|messages?|notices?|announcements?)\b[^.!?\n]{0,40}\b(customers?|users?|subscribers?|members|clients)|help\s+(pages?|articles?|cent(er|re)\s+(pages?|articles?|texts?))|support\s+articles?|faq(\s+(page|answers?))?)\b)
  - match((?i)\b(write|draft|create|rewrite|improve|fix|review|polish|shorten)\b[^.!?\n]{0,30}\b(e-?mails?|messages?|texts?|notices?|dialogs?|warnings?|screens?)\b[^.!?\n]{0,30}\b(people|they|users?|customers?|members|visitors|(our|the|my)\s+(app|site|system|product|shop)|we)\s+(get|gets|receive|receives|see|sees|sends?|shows?)\b)
  - match((?i)\b(announce(ment)?|tell(ing)?)\b[^.!?\n]{0,60}\b(price\s+(increase|rise|change)|(rais|chang|increas)(e|es|ing)\s+(our\s+|the\s+)?prices?|outage|downtime|data\s+loss|shut(ting)?\s+down)\b)
  - match((?i)\b(nobody|no\s+one|people|users|customers|visitors)\b[^.!?\n]{0,30}\b(understands?|gets?|confused\s+by)\b[^.!?\n]{0,30}\b(page|site|screen|app|message|email|text|copy)\b)
---

## Overview

Write the words a product shows or sends: landing, pricing and about pages, screens, buttons, errors, service emails, announcements and help pages. People meet this text in the middle of something else. It works when they can go on: they know what happened, what it means for them and what to do.

## Mental model

A condition decides who sees each text: a failed check, a sign-up, a mailing list. So the text must be true for everyone the condition lets through, not only for the case its author had in mind. The moment decides the content, and the reader's next move decides the last line.

## Rules

### Find the moment first

- Look up what makes the text appear: the check that fails, every place that raises the error, the fallback that catches the rest, the list that gets the email. When one text covers several cases, say what is known, what is not known and where to find out. Don't guess a cause.
- A set of strings has one reader per situation, not one for the file. Group the strings by moment and name the reader's need for each group.
- Read each text with the real values in its placeholders: zero, one, a very long one.
- List what must stay: approved phrases, search terms the page ranks for, legal text, prices, placeholders, keys and link targets.
- When the words are right and the product is wrong (a dead link, a wrong fallback, a raw code on screen), report the fix. Don't write text around a bug.

### What each kind owes the reader

| Kind | First line | Also in the text | Ends with |
|---|---|---|---|
| Landing page | the result they end up with, and for whom | what it does step by step, the price, what it can't do, proof you hold | one next step and what it includes |
| Pricing page | the price and what is in it | when the card is charged, what follows a trial, how to stop | start or compare |
| About page | what you make and for whom, in a sentence they could repeat | who is behind it and why they know the work, where it is used, what a customer pays | how to try it and how to reach a person |
| Screen, empty state | what this place is, or why it is empty | what will appear, how long it takes, whether anything was lost | a button that names the action |
| Error, warning | what happened, in their terms | what was saved and what was not, what trying again will do | the fix |
| Service email | why it was sent, in the subject and the first line | amounts, dates, what happens if they do nothing | one action |
| Price rise, other bad news | the change: old figure, new figure, date | who it applies to and when for each group, the reason, how to avoid it and by when, how to leave | who to ask |
| Outage, lost data | what failed, from when to when, for whom | whether their data is safe and how they can tell, the cause, what has already changed, compensation and whether it is automatic | who to ask |
| Help page | what they can do after this page, and who is allowed to | each step in order, how long it takes, where the result goes, what to do when a step is blocked | the next task |

A fact the reader needs and the material lacks goes into the handoff as a question, not into the text as a guess.

### Details that decide

- Errors: name the thing that is wrong and the change that fixes it. If part of the work went through, say which part, because that decides whether they can safely repeat it. If the outcome is unknown, say so and point to the place that shows it. Skip "oops", "invalid", "please" and blame. Keep a code only for support, at the end.
- Buttons and links: a verb and its object. The label says what the press does, so a button that opens a form does not say "Done". The same action has the same label everywhere. A link stands with the step that needs it.
- After an action: say first that it worked, or what is still open. Then give what is new since the dialog and any deadline still running, such as the last day to restore; don't repeat the rest. A warning names the thing that is about to go.
- Money: beside the button, say what the step includes, what they pay after it, from when, and how to stop. A later charge never appears only in small print or on the next page. Add no discount, deadline or scarcity the source does not hold. Changing the offer is the owner's decision.
- Worry: put the sentence that answers it next to the line that causes it.
- Bad news: the change comes before the reason, the thanks and the history. No "exciting", no "to serve you better". When the figures allow it, work out what a typical reader pays or loses.
- Outages: give the times and counts you have instead of "briefly" or "some users". Say plainly what can't be restored. Apologize once, and spend the rest on the cause, the repair and what you did about it.
- Help pages: use the task as the title, in the words a user would type. Say who can do it before step 1. Give one action per step, the place before the action, and any limit at the step where it stops them.
- Timing and certainty: unreleased things stay in the future tense. A default is called a default, not a promise. Advice that follows from the facts is welcome ("add the missing column"). A statement about what the product does next needs the source: that a retry is safe, that a new link will come, that nothing is lost. The same goes for contacts: write "reply to this email" only when the source says replies are read. Otherwise name the contact as a gap in the handoff.
- Images: when an image or chart carries information, put its point or values in the text or the text alternative. A decorative one gets an empty alternative.
- Length: these texts are short on purpose, but a missing consequence costs more than an extra sentence. Cut adjectives first, conditions last.

## Examples

Upload of a photo album stopped after 12 of 30 photos. The "Upload the rest" button sends the others, and nothing is uploaded twice.

- Before: Oops! Something went wrong. Please try again later.
- After: 12 of 30 photos were uploaded. Press "Upload the rest" to send the other 18. Nothing is uploaded twice.

A domain renews on 3 May for EUR 14, charged to the card ending in 4410; renewal can be turned off under Domains > Settings until 2 May.

- Before: Important information about your account. We value you as a customer.
- After: Subject: Your domain renews on 3 May for EUR 14. We will charge the card ending in 4410. To let the domain go instead, turn off renewal under Domains > Settings by 2 May.

Landing page headline for a tool where customers of a bike workshop pick a repair time online and the workshop sees all bikes of the week on one page.

- Before: The smarter way to manage your workshop.
- After: Customers book their own repair slot, and you see the week's bikes on one page.

## Checklist

- [ ] For each text you know what makes it appear, and it is true for everyone who sees it.
- [ ] The first line gives what the table asks for; the last one gives the next step.
- [ ] Amounts, dates, limits and "what if I do nothing" are in the text, beside the decision they affect.
- [ ] Each button says what the press does.
- [ ] Nothing promises, dates or explains more than the source.
- [ ] Bugs, missing facts and open decisions are in the handoff.
