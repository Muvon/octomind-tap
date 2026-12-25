---
name: reader-test
title: "Reader Test: Check a Text on a Fresh Reader"
description: "Test a finished text on a fresh reader who sees only the text: answers the reader's questions with quotes, shows what is missing, wrong or guessed."
license: Apache-2.0
compatibility: "Works best with a separate read-only session for the reader; without one the result is a self-test."
rules:
  - match((?i)\b(test|try|check|run)\b[^.!?\n]{0,50}\b(on|with|by|as)\s+(an?\s+)?((cold|fresh|first[- ]time|new|real|typical)\s+)?(reader|newcomer|stranger)\b)
  - match((?i)\b(will|would|do|can|could)\s+(the\s+|our\s+|a\s+|any)?(readers?|customers?|users?|people|visitors?|newcomers?|strangers?|anyone|somebody|someone)\b[^.!?\n]{0,40}\b(understand|get|follow|make\s+sense\s+of)\s+(this|it|the|our|my)\b)
  - match((?i)\breader\s+test\b)
---

## Overview

Find out whether someone who knows nothing but the text can use it. An audit asks whether a text is well made. This asks whether it works for its reader, and the two find different problems: in a study of one public brochure, 15 technical writers predicted only a small part of what 30 readers stumbled over. Models also judge "sounds like AI" poorly. Whether an answer is in the text can be checked line by line.

## Mental model

The writer knows what the text was meant to say and reads that into it. The reader has only the words. So the reader works from the text alone, and a wrong, guessed or missing answer is a fault in the text, not in the reader.

## Rules

### When to run it

Go down the list; the first line that fits decides.

1. The user wants a quick draft or says to skip checks: no. Say the text is untested.
2. A page, email or message asks its reader to pay, sign, consent, delete or do something else that is hard to undo: yes, even for one person.
3. A feed post, caption, reply, internal note, small fix, story, poem or personal essay: no.
4. A finished page, article, help text, email to a group, or any message a product shows: yes. For product messages use situations instead of questions.
5. Anything else, such as an unfinished draft or an ordinary email to one person: no.

### Prepare

1. Take the reader's need and the 3 to 6 questions written before the draft. If there are none, write them now from the brief, not from the text. Include cost, risk, "what if I do nothing" and "how do I stop" where they apply.
2. Write the expected answer to each from the source. Keep these to yourself.
3. For text nobody reads in a row, turn questions into situations: "You pressed Import and see this. What happened? What do you do?"

### Brief the reader

Start a fresh read-only copy, on another model when one is available. Give it only:

- who the reader is, what just happened to them, their job and their worry;
- the text as the reader sees it, with real values in the placeholders;
- the questions or situations;
- these instructions: read it once. Answer from this text only, and quote the words you used. If the text does not say, answer "not in the text"; don't fill in what is usual. Then say what you would do next, what still worries you, and the first place where you had to read twice or would stop reading.

Open the brief with "You are" and the reader's role. Don't mention a test, an audit or a skill: those words make the copy load editing rules and read like an editor.

Leave out the expected answers, the source, the earlier version, the audit and your own opinion. Any of these turns the reader into a second writer.

### Judge and repair

- Compare each answer with yours. A right answer without a quote that supports it is a guess, and counts as missing.
- Repair the text where the reader looked for the answer. Move or state the fact; don't add a second explanation elsewhere.
- Reject a complaint whose fix would lose a fact, break an approved phrase or make the line flatter.
- After a repair, test the failed questions again with a new reader. Stop after two rounds and report what is still open. More rounds may simplify details away.
- A model reads better than a hurried person and tends to overrate how well a text is understood. Report a pass as "answered by a test reader", never as "users understand it". Feedback from a real reader outranks it.
- With no separate session available, do it yourself after the text is finished and call it a self-test.

### Report

Reader and situation in one line. Then one line per question: right, wrong or missing, with the quote or the gap. Then what was repaired, what is still open, and whether it was a separate reader or a self-test.

## Example

Text: "Your seat is reserved. Payment is due before the event." Question: what happens if I don't pay in time?

- Reader: "I lose the seat, I think." No quote. Counts as missing.
- Source: the event starts on 12 March at 18:00; unpaid seats are released 48 hours before.
- Repair: "Pay by 10 March, 18:00. After that your seat is released."

If the source holds no deadline, the repair is a question to the owner, not a date.

## Checklist

- [ ] The list says this text needs the test.
- [ ] Questions and expected answers were written from the source, before the reader answered.
- [ ] The reader got the text, the role and the questions, and nothing else.
- [ ] Every answer carries a quote; guesses count as missing.
- [ ] Repairs keep all facts; two rounds at most.
- [ ] The report names open questions and does not claim that real users were tested.
