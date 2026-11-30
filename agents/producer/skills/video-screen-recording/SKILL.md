---
name: video-screen-recording
title: "Record a Product Demo Video of a Web App"
description: "Record a product demo video of a live web app from a script: visible cursor, chapter cards, zooms, MP4 plus a timeline. Also VHS terminal demos."
license: Apache-2.0
compatibility: "Requires: Node.js 20+, ffmpeg, Playwright with Chromium (installed with the capability). Optional: vhs and ttyd for terminal demos. macOS/Linux."
capabilities: browser shell screen-recording image-view
rules:
  - match((?i)\b(record|capture)\b.{0,50}\b(product|app|saas|software|dashboard|web ?site|signup|onboarding|checkout|ui)\b.{0,40}\b(demo|walk-?through|flow|tour)\b)
  - match((?i)\bscreen[- ]?(recording|capture|cast)s?\b.{0,40}\b(of|for)\b.{0,40}\b(app|dashboard|web ?site|product|flow|ui|page)\b)
  - match((?i)\b(product|app|ui|web ?app)\s+(walk-?through|tour)\s+(video|recording)\b)
  - match((?i)\b(saas|app|software|product)\s+(demo|walk-?through)\s+videos?\b)
  - match((?i)\b(terminal|cli|command[- ]line)\s+(demo|recording|gif)\b|\bvhs\b.{0,30}\btape\b)
  - semantic(record a demo video of our web app with a visible cursor and chapter titles, 0.72)
  - semantic(make a screen recording of the signup flow on our site that we can re-record after a redesign, 0.72)
---

## Overview

This skill records a product demo of a live web app without a person at the screen. The agent walks the app with browser tools, writes a short scenario script, and the `screen-record` command turns the script into an MP4 with a visible cursor, highlights on each click, chapter cards, smooth zooms and blurred personal data. Next to the video it writes a timeline file (`steps.json`) with the start time of every chapter and step, so voiceover and captions can be aligned to it.

It replaces a hand recording of the screen, which cannot be repeated when the interface changes. It covers a live web interface and, with `vhs`, a terminal. It does not make motion graphics or fake interfaces (`video-motion-graphics`), and the video has no audio.

## Mental model

Why a script and not a hand recording: when the UI or the copy changes, the same scenario is run again and the take is replaced in minutes. Nothing is re-shot by hand.

```
confirm app, demo account, seed data
  -> person signs in once (session file)
  -> agent walks the flow with browser tools, learns each locator
  -> scenario.mjs: one chapter per beat
  -> --check: one PNG per chapter, look at them
  -> record: MP4 + steps.json
  -> verify frames -> hand off to the next phase
```

The recorder captures the page with Playwright's screencast, which delivers frames only when the screen changes, each with a timestamp. The frames are encoded at a constant frame rate from those timestamps, so the video is as long as the real run.

## Rules

### Method

1. Confirm with the user: the app URL, a demo account (never a real customer's), seed data that looks believable, and what each beat must show. No real customer data on screen. Mask what cannot be removed.
2. If the flow needs a login, ask the person to run `screen-record login <url> --storage-state <dir>/session.json`, sign in in the window that opens, and close it. The agent never types credentials. Keep the session file out of version control.
3. Learn each locator. A public or locally served app is walked once with the browser tools: `browser_snapshot`, then click and type by ref. A flow behind a login cannot be walked that way, because the browser tools do not have the saved session. Instead write the scenario one chapter at a time and run `screen-record run scenario.mjs -o raw/demo.mp4 --check --storage-state session.json`; read the chapter PNG and its `.aria.yml` (the roles and names on the page) to get the next control. Use role-and-name locators (`getByRole('button', { name: 'Add order' })`, `getByLabel`, `getByTestId`) and avoid long CSS chains.
4. Write `scenario.mjs` with one `demo.chapter` per beat (below).
5. Run `screen-record run scenario.mjs -o raw/demo.mp4 --check`. It runs the flow without recording and saves a PNG and an `.aria.yml` at each chapter and at the end. Open the PNGs and look: right page, right state, no personal data, no banner in the way. Fix the scenario and repeat. On a scenario error the command also writes `demo.error.aria.yml` next to the error screenshot.
6. Record: the same command without `--check`. On a scenario error the command exits 1, names the failing step and saves a screenshot; fix the step and run again, and do not patch a bad take.
7. Verify. `ffprobe -v error -show_entries stream=codec_name,pix_fmt,width,height,r_frame_rate:format=duration raw/demo.mp4` should show h264, yuv420p, the size asked for and a duration close to the last time in `steps.json`. Extract frames at chapter times (`ffmpeg -ss 5.0 -i raw/demo.mp4 -frames:v 1 check-5.0.png`) and look: text readable, cursor visible, chapter card on screen (when cards are on), nothing private.
8. Hand off the MP4 and `steps.json`: `video-explainers` for cutaways inside an explainer, `video-editing` for trims and the mix, `video-captions` once the voiceover is final. Use the times in `steps.json` to place voiceover lines.

Stop and report, never bypass: a site that needs a login the person has not done, a CAPTCHA, a payment, or a page that asks for a real person's data.

### Polish defaults

The command applies these; the scenario sets the rest.

- Pace: Playwright's own recording tooling holds 800 ms between actions with the cursor on, shows action highlights for 500 ms and chapter cards for 2000 ms. Add `demo.pause` of 500 to 1500 ms after a result appears so the viewer can read it.
- Typing at human speed: `demo.type` types 80 ms per key (the speed is this tool's choice, not a measured standard). Never paste a long text in one frame.
- Chapter cards are on by default, for a recording that is delivered as it is. When the take goes into an edit that has its own titles or captions, set `chapterCards: false` in `config`: `demo.chapter` then only marks the time in `steps.json`, and no card has to be cut out later.
- One zoom per beat, and only to show a detail the full view makes too small. Zoom out before the next chapter.
- Hide cookie banners and chat widgets with `demo.hide`; scrollbars are hidden for you.
- Mask personal data with `demo.mask('<css selector>')`; it blurs the matching elements, also after they are re-rendered or on a later page. Call it before the data first appears, because the video shows everything from the first frame.
- Earn the first seconds: Wistia advises a strong opening because a steep drop in the first 10 to 15 seconds is the warning sign. Start on the result or the problem, not a logo or a loading page.
- Few chapters. Vendors of click-through demos report where completion is best: Arcade 9 to 12 steps, Storylane 8 to 12, Guideflow 1 to 6. These are click-through demos, not video, so use them only as a guide to the number of chapters.

### Size and frame rate

Measured with Playwright 1.65.1 and headless Chromium.

- Frames come at the requested size above 800 px: 1920x1080 works. The frame size equals the viewport size.
- `deviceScaleFactor: 2` is ignored: the frames were byte-identical to 1x. To make the interface look larger in the video, use a smaller `--size` (for example 1280x720) and let the video be that size, or use `demo.zoom`.
- The screencast sends a frame only when the screen changes, at a rate that varies with the content: measured from about 13 to 60 frames per second during typing and animations such as zooms, and almost none on a still page. The encoder repeats frames to keep the frame rate constant, and the video length matches the real run to within a frame.
- The first frame arrives within about 15 ms of starting on a local page. The command waits for it before running the scenario and fails after 15 seconds.

### Limits

- Capture runs in real time. A loaded machine drops frames, and the motion looks choppy. Close heavy apps, record at 30 fps, and re-record instead of repairing a bad take.
- There is no audio. Voiceover and music are added later.
- This is for a live interface. Animated explainer graphics belong to `video-motion-graphics`.

### Terminal demos

Check `command -v vhs`. If it is installed, write a `.tape` file and render it:

```
Output demo.mp4
Set FontSize 28
Set Width 1600
Set Height 900
Set Padding 24
Set WindowBar Colorful
Set Framerate 30
Type "npm test"
Sleep 500ms
Enter
Sleep 4s
Screenshot final.png
```

Run `vhs demo.tape`, then check the MP4 and the PNG as for a web demo. `Hide` and `Show` keep setup commands off screen. If `vhs` is not installed, say so and give the user the command to run: on macOS `brew install vhs`; elsewhere the VHS README lists the install steps (it needs ttyd and ffmpeg).

### Output location

```
./video-out/<slug>/screen-cap/
  scenario.mjs
  raw/            demo.mp4, demo.steps.json
  raw/demo.check/ chapter PNGs from --check
```

## Examples

Bad: the user is asked to record the screen, and the take cannot be repeated.

```
Please record the dashboard for 30 seconds, hover over the chart, then click Export.
```

Good: a scenario that is re-run after any UI change.

```js
export const config = { url: 'http://localhost:3000', size: '1920x1080', fps: 30 };

export default async function ({ page, demo }) {
  await demo.hide('#cookie-banner');
  await demo.mask('.customer-email');
  await demo.chapter('Add an order', 'Fill the form and submit');
  await demo.type(page.getByLabel('Customer name'), 'Anna Smith');
  await demo.type(page.getByLabel('Email'), 'anna.smith@example.com');
  await page.getByRole('button', { name: 'Add order' }).click();
  await demo.pause(800);
  await demo.chapter('Read the chart');
  await demo.zoom(page.locator('#chart'), 1.8);
  await demo.pause(1500);
  await demo.zoomOut();
  await demo.pause(1000);
}
```

`steps.json` then holds, for each chapter, entries such as `{ "type": "chapter", "title": "Add an order", "start_s": 0.03, "end_s": 2.35 }`.

## Checklist

- [ ] App URL, demo account and seed data confirmed; no real customer data on screen.
- [ ] Person signed in with `screen-record login`; the agent typed no credentials.
- [ ] Every locator found by walking the flow with browser tools or from the `--check` `.aria.yml` files, not guessed.
- [ ] One chapter per beat; one zoom per beat at most.
- [ ] `--check` PNGs opened and looked at.
- [ ] `ffprobe` shows h264, yuv420p, the right size and a duration matching `steps.json`.
- [ ] Frames at chapter times extracted and looked at: text readable, cursor visible, chapter card visible when cards are on.
- [ ] MP4 and `steps.json` saved under `./video-out/<slug>/screen-cap/raw/`.
- [ ] Blocked flow (login, CAPTCHA, payment) reported, not bypassed.

## Composition / References

- `video-explainers` — the explainer workflow that uses the recording as cutaways.
- `video-editing` — trims, mix and final encode.
- `video-captions` — captions after the voiceover is final.
- `video-motion-graphics` — animated graphics that a recording cannot show.
- [Playwright screencast API](https://playwright.dev/docs/api/class-screencast)
- [Wistia: engagement graph learnings](https://wistia.com/learn/marketing/engagement-graph-learnings)
- [VHS tape reference](https://github.com/charmbracelet/vhs)
