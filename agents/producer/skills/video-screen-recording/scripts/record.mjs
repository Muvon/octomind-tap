#!/usr/bin/env node
// screen-record: record a scripted product demo of a live web app as an H.264 MP4.
// Playwright screencast frames (cursor and action highlights on) are saved with their
// browser timestamps and encoded by ffmpeg at a constant frame rate, so the video
// is as long as the real run. No npm dependencies of its own.

import { spawn } from 'node:child_process';
import fs from 'node:fs/promises';
import { createRequire } from 'node:module';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const PLAYWRIGHT_DIR =
  process.env.OCTOMIND_PLAYWRIGHT_DIR || path.join(os.homedir(), '.local/share/octomind/playwright');
const PLAYWRIGHT_DEP = 'microsoft/playwright-chromium';

const DEFAULT_SIZE = { width: 1920, height: 1080 };
const DEFAULT_FPS = 30;
const JPEG_QUALITY = 95;
const X264_CRF = 18;
const X264_PRESET = 'medium';
const FIRST_FRAME_TIMEOUT_MS = 15000;
const END_HOLD_MS = 800;
const MIN_FRAME_SECONDS = 0.001;
const ERROR_MESSAGE_LINES = 3;
const USAGE_EXIT_CODE = 2;
const LOGIN_SAVE_INTERVAL_MS = 3000;
const TYPE_DELAY_MS = 80;
const ZOOM_MS = 900;
// Page pixels kept free before the start of a box that is larger than the zoomed view,
// so its text does not touch the edge of the frame.
const ZOOM_EDGE_MARGIN_PX = 24;
const CHAPTER_MS = 2000;
const ACTION_HIGHLIGHT_MS = 500;
const MASK_BLUR_PX = 8;
const MAX_ZOOM_FACTOR = 4;
const SLUG_MAX_LENGTH = 40;
const HIDE_SCROLLBARS_CSS = '::-webkit-scrollbar{display:none!important}html{scrollbar-width:none!important}';
const CURSOR_POINT_STYLE = 'width:36px;height:36px;border-radius:50%;background:rgba(255,59,48,.35)';
// Playwright prints each action's locator code as a title; a viewer should not see it.
const HIDE_ACTION_TITLE_STYLE = 'display:none';
const CURSOR_HIGHLIGHT_STYLE = 'outline:3px solid #ff3b30;border-radius:6px;background:rgba(255,59,48,.10)';

const HELP = `screen-record - record a scripted demo of a live web app as an MP4

Usage
  screen-record run <scenario.mjs> -o <out.mp4> [--size WxH] [--fps N]
                [--storage-state <file>] [--headed] [--check]
  screen-record login <url> --storage-state <file>
  screen-record --help

run
  Runs the scenario in Chromium and records it with Playwright's screencast
  (animated cursor and action highlights on). Frames are saved with their
  browser timestamps and encoded with the system ffmpeg to H.264 (CRF ${X264_CRF},
  yuv420p, BT.709 tags, +faststart) at a constant frame rate, so the video is
  as long as the real run. There is no audio.
  -o, --output <file>       MP4 to write (required).
  --size WxH                Page and video size. Default ${DEFAULT_SIZE.width}x${DEFAULT_SIZE.height}.
  --fps N                   Output frame rate. Default ${DEFAULT_FPS}.
  --storage-state <file>    Start signed in with a session file from "login".
  --headed                  Show the browser window while recording.
  --check                   Run without recording; save a PNG at each chapter
                            to <out>.check/ so the flow can be checked first.
                            Each PNG (and end.png) gets a <name>.aria.yml: the page's
                            roles and names, for writing the next locators.
  Next to the MP4 it writes <out without .mp4>.steps.json: every chapter and
  helper call with its start and end time in seconds from the first frame.
  On a scenario error it exits 1, names the failing step and saves
  <out without .mp4>.error.png and <out without .mp4>.error.aria.yml.
  Sizes must have even width and height (exit 2 otherwise). A typed text is
  logged as its character count only.

login
  Opens a headed browser at <url>. The person signs in and closes the window;
  the session is saved to --storage-state after each page load and every few
  seconds, so the file exists however the window closes. The agent never types
  credentials.
  The file holds login cookies: keep it out of version control.

Scenario file (ES module)
  export const config = { url: 'http://localhost:3000', size: '1920x1080', fps: 30 };
  export default async function ({ page, demo }) { ... }
  page is the Playwright page: use getByRole, getByLabel, getByTestId.
  config.url is opened before recording starts. Flags override config.
  config.chapterCards: false records no title cards: demo.chapter then only marks the
  time in steps.json. Use it when the edit adds its own titles or captions.

demo helpers (each is logged in steps.json)
  await demo.chapter(title, description?)  Title card (${CHAPTER_MS} ms) over the page.
  await demo.pause(ms)                     Hold still; skipped by --check.
  await demo.type(locator, text)           Click, then type at ${TYPE_DELAY_MS} ms per key.
  await demo.zoom(locator, factor)         Smooth zoom towards an element (1 to ${MAX_ZOOM_FACTOR}).
  await demo.zoomOut()                     Smooth return to full view.
  await demo.mask(cssSelector)             Blur elements that hold personal data. A style
                                           rule, so it also covers re-rendered elements and
                                           later pages; call it before the data appears.
  await demo.hide(cssSelector)             Hide banners, chat widgets (kept on later pages).
  Scrollbars are hidden by default.

Environment
  OCTOMIND_PLAYWRIGHT_DIR   Where Playwright is installed.
                            Default ~/.local/share/octomind/playwright (dep ${PLAYWRIGHT_DEP}).
`;

function fail(message, code = 1) {
  console.error(`screen-record: ${message}`);
  process.exit(code);
}

function parseSize(text) {
  const match = /^(\d{2,5})x(\d{2,5})$/.exec(text ?? '');
  if (!match) fail(`bad size "${text}", expected WxH such as 1920x1080`, USAGE_EXIT_CODE);
  const size = { width: Number(match[1]), height: Number(match[2]) };
  // libx264 with yuv420p cannot encode odd dimensions; fail now, not after the take.
  if (size.width % 2 || size.height % 2) fail(`size ${text} has an odd side; use even width and height`, USAGE_EXIT_CODE);
  return size;
}

// ARIA snapshot: a YAML list of roles and names, so locators can be written without
// the browser tools (which do not have the saved login session).
async function saveAriaSnapshot(page, pngFile) {
  const yaml = await page.locator('body').ariaSnapshot();
  await fs.writeFile(pngFile.replace(/\.png$/, '.aria.yml'), `${yaml}\n`);
}

function parseArgs(argv) {
  const options = { positional: [], headed: false, check: false };
  const valueFlags = {
    '-o': 'output',
    '--output': 'output',
    '--size': 'size',
    '--fps': 'fps',
    '--storage-state': 'storageState',
  };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === '--help' || arg === '-h') options.help = true;
    else if (arg === '--headed') options.headed = true;
    else if (arg === '--check') options.check = true;
    else if (valueFlags[arg]) {
      if (i + 1 >= argv.length) fail(`${arg} needs a value`);
      options[valueFlags[arg]] = argv[++i];
    } else if (arg.startsWith('-')) fail(`unknown option ${arg}; see --help`);
    else options.positional.push(arg);
  }
  return options;
}

function loadPlaywright() {
  try {
    return createRequire(path.join(PLAYWRIGHT_DIR, 'resolve.js'))('playwright');
  } catch {
    return fail(`Playwright not found in ${PLAYWRIGHT_DIR}; install the dep ${PLAYWRIGHT_DEP}`);
  }
}

function slugify(text) {
  const slug = text.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
  return slug.slice(0, SLUG_MAX_LENGTH) || 'chapter';
}

// Hides scrollbars and CSS-selected elements on every page of the context, including
// pages loaded later. The style element is added as soon as the document has a root.
function stylePageScript(css) {
  const add = () => {
    const style = document.createElement('style');
    style.textContent = css;
    (document.head || document.documentElement).appendChild(style);
  };
  if (document.documentElement) add();
  else document.addEventListener('readystatechange', add, { once: true });
}

function jpegSize(buffer) {
  let i = 2;
  while (i + 9 < buffer.length) {
    if (buffer[i] !== 0xff) return null;
    const marker = buffer[i + 1];
    if (marker >= 0xc0 && marker <= 0xc3) {
      return { height: buffer.readUInt16BE(i + 5), width: buffer.readUInt16BE(i + 7) };
    }
    i += 2 + buffer.readUInt16BE(i + 2);
  }
  return null;
}

function runFfmpeg(args) {
  return new Promise((resolve, reject) => {
    const child = spawn('ffmpeg', args, { stdio: ['ignore', 'ignore', 'pipe'] });
    let stderr = '';
    child.stderr.on('data', (chunk) => (stderr += chunk));
    child.on('error', () => reject(new Error('ffmpeg not found on PATH; install the dep ffmpeg/ffmpeg')));
    child.on('close', (code) => (code === 0 ? resolve() : reject(new Error(`ffmpeg failed:\n${stderr.trim()}`))));
  });
}

// Recorder: saves each screencast frame to a temp dir with its browser timestamp.
// The timestamps, not a wall-clock timer, set how long each frame is shown.
function createFrameSink(tempDir) {
  const frames = [];
  let size = null;
  let resolveFirst;
  const firstFrame = new Promise((resolve) => (resolveFirst = resolve));
  const onFrame = async ({ data, timestamp }) => {
    if (!size) size = jpegSize(data);
    const file = path.join(tempDir, `f${String(frames.length).padStart(6, '0')}.jpg`);
    frames.push({ file, timestamp });
    // Awaiting the write is the backpressure: Playwright waits for this promise.
    await fs.writeFile(file, data);
    resolveFirst(timestamp);
  };
  return { frames, onFrame, firstFrame, getSize: () => size };
}

async function encode({ frames, endTimestamp, listFile, out, size, fps }) {
  const lines = ['ffconcat version 1.0'];
  frames.forEach((frame, index) => {
    const next = index + 1 < frames.length ? frames[index + 1].timestamp : endTimestamp;
    lines.push(`file '${frame.file}'`, `duration ${Math.max((next - frame.timestamp) / 1000, MIN_FRAME_SECONDS).toFixed(4)}`);
  });
  // The concat demuxer drops the last duration unless the last file is repeated; the
  // repeat then runs on, so -t below cuts the video at the real end of the run.
  lines.push(`file '${frames[frames.length - 1].file}'`);
  await fs.writeFile(listFile, `${lines.join('\n')}\n`);
  const filter =
    `fps=${fps},scale=${size.width}:${size.height}:flags=lanczos` +
    ':in_range=pc:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' +
    ',setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv';
  await runFfmpeg([
    '-y', '-hide_banner', '-loglevel', 'error',
    '-f', 'concat', '-safe', '0', '-i', listFile,
    '-vf', filter,
    '-r', String(fps), '-t', ((endTimestamp - frames[0].timestamp) / 1000).toFixed(3),
    '-c:v', 'libx264', '-preset', X264_PRESET, '-crf', String(X264_CRF),
    '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
    '-movflags', '+faststart',
    out,
  ]);
}

// A locator passed where a CSS selector is expected would become a rule that matches
// nothing, and personal data would be recorded unmasked.
function requireCssSelector(helper, value) {
  if (typeof value !== 'string' || value.trim() === '') {
    throw new Error(`${helper} takes a CSS selector string, for example ${helper}('.email')`);
  }
}

// Helpers the scenario calls. Each call is logged with its start and end time.
function createDemo({ page, context, check, now, log, onChapter, chapterCards }) {
  const step = async (type, detail, action) => {
    const entry = { n: log.length + 1, type, ...detail, start_s: now() };
    log.push(entry);
    try {
      await action();
    } finally {
      entry.end_s = now();
    }
  };

  return {
    chapter: (title, description) =>
      step('chapter', { title, ...(description ? { description } : {}) }, async () => {
        if (check) await onChapter(title);
        else if (chapterCards) await page.screencast.showChapter(title, { description, duration: CHAPTER_MS });
      }),

    pause: (ms) =>
      step('pause', { ms }, async () => {
        if (!check) await page.waitForTimeout(ms);
      }),

    type: (locator, text) =>
      // Only the length is logged: typed text can be a password or personal data.
      step('type', { chars: text.length }, async () => {
        await locator.click();
        await locator.pressSequentially(text, { delay: check ? 0 : TYPE_DELAY_MS });
      }),

    zoom: (locator, factor) =>
      step('zoom', { factor }, async () => {
        if (!(factor > 1 && factor <= MAX_ZOOM_FACTOR)) throw new Error(`zoom factor must be above 1 and at most ${MAX_ZOOM_FACTOR}`);
        await locator.scrollIntoViewIfNeeded();
        await locator.evaluate(
          (element, { factor, ms, edgeMargin }) => {
            const root = document.documentElement;
            // Measure the target without the current zoom, then put the zoom back
            // before the next paint, so a second zoom pans to the new target.
            const previous = { transform: root.style.transform, transition: root.style.transition };
            root.style.transition = 'none';
            root.style.transform = 'none';
            const box = element.getBoundingClientRect();
            root.style.transform = previous.transform;
            void root.offsetWidth;
            root.style.transition = previous.transition;
            const scrollX = window.scrollX;
            const scrollY = window.scrollY;
            const viewW = window.innerWidth;
            const viewH = window.innerHeight;
            // Focus point in page coordinates, kept far enough from the edges that
            // the zoomed view never shows past the page. A box larger than the zoomed
            // view is shown from its start, where left-aligned content sits, with a
            // margin before it.
            const clamp = (value, half, total) => Math.min(Math.max(value, half), Math.max(total - half, half));
            const visibleW = viewW / factor;
            const visibleH = viewH / factor;
            const centreOf = (start, size, visible) =>
              size > visible ? start - edgeMargin + visible / 2 : start + size / 2;
            const targetX = centreOf(box.x, box.width, visibleW);
            const targetY = centreOf(box.y, box.height, visibleH);
            const focusX = clamp(targetX + scrollX, visibleW / 2, Math.max(root.scrollWidth, viewW));
            const focusY = clamp(targetY + scrollY, visibleH / 2, Math.max(root.scrollHeight, viewH));
            const moveX = viewW / 2 - factor * focusX + scrollX;
            const moveY = viewH / 2 - factor * focusY + scrollY;
            root.style.transformOrigin = '0 0';
            root.style.transition = `transform ${ms}ms ease-in-out`;
            void root.offsetWidth;
            root.style.transform = `translate(${moveX}px, ${moveY}px) scale(${factor})`;
          },
          { factor, ms: ZOOM_MS, edgeMargin: ZOOM_EDGE_MARGIN_PX },
        );
        if (!check) await page.waitForTimeout(ZOOM_MS);
      }),

    zoomOut: () =>
      step('zoomOut', {}, async () => {
        await page.evaluate(
          (ms) => {
            const root = document.documentElement;
            root.style.transition = `transform ${ms}ms ease-in-out`;
            root.style.transform = 'none';
          },
          ZOOM_MS,
        );
        if (!check) await page.waitForTimeout(ZOOM_MS);
      }),

    // A style rule, not an inline style: it also covers elements that are re-rendered
    // or loaded on later pages. Call it before the data first appears.
    mask: (cssSelector) =>
      step('mask', { selector: cssSelector }, async () => {
        requireCssSelector('demo.mask', cssSelector);
        const css = `${cssSelector}{filter:blur(${MASK_BLUR_PX}px)!important}`;
        await context.addInitScript(stylePageScript, css);
        await page.addStyleTag({ content: css });
      }),

    hide: (cssSelector) =>
      step('hide', { selector: cssSelector }, async () => {
        requireCssSelector('demo.hide', cssSelector);
        const css = `${cssSelector}{display:none!important}`;
        await context.addInitScript(stylePageScript, css);
        await page.addStyleTag({ content: css });
      }),
  };
}

async function loadScenario(file) {
  const resolved = path.resolve(file);
  await fs.access(resolved).catch(() => fail(`scenario not found: ${file}`));
  const scenario = await import(pathToFileURL(resolved).href);
  if (typeof scenario.default !== 'function') fail(`${file} must export default an async function ({ page, demo })`);
  return { run: scenario.default, config: scenario.config ?? {}, resolved };
}

function describeFailure(error, log, scenarioPath) {
  const last = log[log.length - 1];
  const lastChapter = [...log].reverse().find((entry) => entry.type === 'chapter');
  const where = new RegExp(`${scenarioPath.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}:(\\d+)`).exec(error.stack ?? '');
  // The first lines of a Playwright error name the action and the locator it waited for.
  const parts = [`scenario failed: ${error.message.split('\n').slice(0, ERROR_MESSAGE_LINES).map((line) => line.trim()).join(' ')}`];
  if (where) parts.push(`  at scenario line ${where[1]}`);
  if (last) parts.push(`  last helper call: #${last.n} ${last.type}${last.title ? ` "${last.title}"` : ''}`);
  if (lastChapter) parts.push(`  chapter: "${lastChapter.title}"`);
  return parts.join('\n');
}

async function runCommand(options) {
  const [scenarioFile] = options.positional;
  if (!scenarioFile) fail('run needs a scenario file; see --help');
  if (!options.output) fail('run needs -o <out.mp4>');
  const { run, config, resolved } = await loadScenario(scenarioFile);

  const size = options.size ? parseSize(options.size) : config.size ? parseSize(config.size) : DEFAULT_SIZE;
  const fps = Number(options.fps ?? config.fps ?? DEFAULT_FPS);
  if (!Number.isFinite(fps) || fps < 1 || fps > 60) fail('fps must be between 1 and 60');
  const chapterCards = config.chapterCards ?? true;
  if (typeof chapterCards !== 'boolean') fail('config.chapterCards must be true or false');
  const out = path.resolve(options.output);
  const outBase = out.replace(/\.mp4$/i, '');
  const check = options.check;
  await fs.mkdir(path.dirname(out), { recursive: true });

  const { chromium } = loadPlaywright();
  const tempDir = await fs.mkdtemp(path.join(os.tmpdir(), 'screen-record-'));
  const browser = await chromium.launch({ headless: !options.headed });
  const log = [];
  let failure = null;
  let page;
  try {
    const context = await browser.newContext({
      viewport: size,
      ...(options.storageState ? { storageState: path.resolve(options.storageState) } : {}),
    });
    await context.addInitScript(stylePageScript, HIDE_SCROLLBARS_CSS);
    page = await context.newPage();
    if (config.url) await page.goto(config.url, { waitUntil: 'load' });

    let sink = null;
    let firstTimestamp = null;
    // The first frame's timestamp can be a millisecond ahead of this process's clock.
    const now = () => (firstTimestamp === null ? 0 : Math.max(0, Number(((Date.now() - firstTimestamp) / 1000).toFixed(3))));

    const checkDir = `${outBase}.check`;
    if (check) await fs.mkdir(checkDir, { recursive: true });
    const onChapter = async (title) => {
      const number = log.filter((entry) => entry.type === 'chapter').length;
      const file = path.join(checkDir, `${String(number).padStart(2, '0')}-${slugify(title)}.png`);
      await page.screenshot({ path: file });
      await saveAriaSnapshot(page, file);
    };

    if (!check) {
      sink = createFrameSink(tempDir);
      await page.screencast.start({ onFrame: sink.onFrame, size, quality: JPEG_QUALITY });
      firstTimestamp = await Promise.race([
        sink.firstFrame,
        new Promise((_, reject) =>
          setTimeout(() => reject(new Error(`no frame within ${FIRST_FRAME_TIMEOUT_MS} ms of starting the screencast`)), FIRST_FRAME_TIMEOUT_MS),
        ),
      ]);
      await page.screencast.showActions({
        cursor: 'pointer',
        duration: ACTION_HIGHLIGHT_MS,
        style: { point: CURSOR_POINT_STYLE, highlight: CURSOR_HIGHLIGHT_STYLE, title: HIDE_ACTION_TITLE_STYLE },
      });
    }

    const demo = createDemo({ page, context, check, now, log, onChapter, chapterCards });
    try {
      await run({ page, demo });
      if (check) {
        const endFile = path.join(checkDir, 'end.png');
        await page.screenshot({ path: endFile });
        await saveAriaSnapshot(page, endFile);
      } else await page.waitForTimeout(END_HOLD_MS);
    } catch (error) {
      failure = describeFailure(error, log, resolved);
      await page.screenshot({ path: `${outBase}.error.png` }).catch(() => {});
      await saveAriaSnapshot(page, `${outBase}.error.png`).catch(() => {});
    }

    if (!check) {
      const endTimestamp = Date.now();
      await page.screencast.stop();
      if (failure) {
        // A failed take is not kept: re-record after fixing the scenario.
      } else {
        const frameSize = sink.getSize();
        if (frameSize && (frameSize.width !== size.width || frameSize.height !== size.height)) {
          console.error(`warning: frames are ${frameSize.width}x${frameSize.height}, scaled to ${size.width}x${size.height}`);
        }
        try {
          await encode({ frames: sink.frames, endTimestamp, listFile: path.join(tempDir, 'frames.ffconcat'), out, size, fps });
        } catch (error) {
          await fs.rm(out, { force: true });
          throw error;
        }
        const duration = Number(((endTimestamp - firstTimestamp) / 1000).toFixed(3));
        const stepsFile = `${outBase}.steps.json`;
        await fs.writeFile(
          stepsFile,
          `${JSON.stringify({ video: path.basename(out), width: size.width, height: size.height, fps, duration_s: duration, steps: log }, null, 2)}\n`,
        );
        const received = (sink.frames.length / duration).toFixed(1);
        console.log(`wrote ${out} (${size.width}x${size.height}, ${fps} fps, ${duration} s; ${sink.frames.length} source frames, ${received}/s)`);
        console.log(`wrote ${stepsFile}`);
      }
    } else if (!failure) {
      console.log(`check passed: ${log.filter((entry) => entry.type === 'chapter').length} chapter PNGs in ${checkDir}`);
    }
  } finally {
    await browser.close().catch(() => {});
    await fs.rm(tempDir, { recursive: true, force: true });
  }
  if (failure) fail(`${failure}\n  screenshot: ${outBase}.error.png`);
}

async function loginCommand(options) {
  const [url] = options.positional;
  if (!url) fail('login needs a URL; see --help');
  if (!options.storageState) fail('login needs --storage-state <file>');
  const target = path.resolve(options.storageState);
  await fs.mkdir(path.dirname(target), { recursive: true });

  const { chromium } = loadPlaywright();
  const browser = await chromium.launch({ headless: false });
  const context = await browser.newContext({ viewport: null });
  const page = await context.newPage();
  await page.goto(url);
  console.log('Sign in in the browser window, then close the window. The session is saved when you do.');

  // Save while the window is open, not only when it closes: closing the last window
  // can end the browser before a final save runs.
  let saveChain = Promise.resolve();
  const save = () => {
    saveChain = saveChain.then(() => context.storageState({ path: target })).catch(() => {});
    return saveChain;
  };
  const watch = (opened) => opened.on('framenavigated', (frame) => frame === opened.mainFrame() && save());
  context.pages().forEach(watch);
  context.on('page', watch);
  const timer = setInterval(save, LOGIN_SAVE_INTERVAL_MS);
  const closed = new Promise((resolve) => {
    browser.on('disconnected', resolve);
    const onPageClosed = async () => {
      if (context.pages().length > 0) return;
      await save();
      resolve();
    };
    context.on('page', (opened) => opened.on('close', onPageClosed));
    page.on('close', onPageClosed);
  });
  await save();
  await closed;
  clearInterval(timer);
  await browser.close().catch(() => {});
  console.log(`session saved to ${target}`);
}

async function main() {
  const [command, ...rest] = process.argv.slice(2);
  if (!command || command === '--help' || command === '-h') {
    console.log(HELP);
    return;
  }
  const options = parseArgs(rest);
  if (options.help) {
    console.log(HELP);
    return;
  }
  if (command === 'run') await runCommand(options);
  else if (command === 'login') await loginCommand(options);
  else fail(`unknown command "${command}"; see --help`);
}

main().catch((error) => fail(error.message));
