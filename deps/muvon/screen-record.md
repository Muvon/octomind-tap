# muvon/screen-record

screen-record — the tap's recorder for product demos of a live web app. The agent writes a short scenario script (an ES module that drives a Playwright page); the recorder runs it in Chromium, captures frames with Playwright's screencast (cursor and action highlights on), and encodes them with ffmpeg to H.264 MP4 using the frame timestamps, so the video is as long as the real run. Chapter cards, smooth zooms, blurred personal data (`demo.mask('<css selector>')`, a style rule that also covers re-rendered elements and later pages) and hidden banners are helpers in the scenario. Typed text is logged as a character count only. `--check` also writes each page's ARIA snapshot (roles and names) next to the chapter PNGs, so locators can be written for flows behind a login. Next to the MP4 it writes `<out>.steps.json`, the time of every chapter and helper call, for voiceover and caption alignment. There is no audio. The installer links the `video-screen-recording` skill's bundled `scripts/record.mjs` onto PATH. Node.js 20+, no npm packages of its own; it uses the Playwright install from `microsoft/playwright-chromium` and the system ffmpeg.

## Key Commands

| Command | Description |
|---------|-------------|
| `screen-record run scenario.mjs -o demo.mp4` | Run the scenario and record it (1920x1080, 30 fps by default) |
| `screen-record run scenario.mjs -o demo.mp4 --check` | Run without recording; save a PNG at each chapter, so the flow can be checked first |
| `screen-record run scenario.mjs -o demo.mp4 --size 1280x720 --fps 24` | Override the scenario's size and frame rate |
| `screen-record run scenario.mjs -o demo.mp4 --storage-state session.json` | Start from a saved signed-in session |
| `screen-record login https://app.example.com --storage-state session.json` | Open a headed browser; the person signs in and closes the window; the session file is saved after each page load and every few seconds |
| `screen-record --help` | All options and the scenario format |

## Common Usage

```bash
screen-record login https://app.example.com --storage-state video-out/demo/screen-cap/session.json
screen-record run video-out/demo/screen-cap/scenario.mjs -o video-out/demo/screen-cap/raw/demo.mp4 \
  --storage-state video-out/demo/screen-cap/session.json --check
screen-record run video-out/demo/screen-cap/scenario.mjs -o video-out/demo/screen-cap/raw/demo.mp4 \
  --storage-state video-out/demo/screen-cap/session.json
```

Capture runs in real time: a busy machine drops frames. The session file holds the person's login cookies; keep it out of version control.

## Links

- [Homepage](https://github.com/muvon/octomind-tap)
- [Playwright screencast API](https://playwright.dev/docs/api/class-screencast)
- [ffmpeg H.264 encoding guide](https://trac.ffmpeg.org/wiki/Encode/H.264)
