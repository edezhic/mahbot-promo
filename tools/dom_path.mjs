#!/usr/bin/env node
// Measures the film's overlay boxes, frame by frame, from the composition itself.
//
// The overlap diagnostic needs the path a card or a line of text takes across the
// frame, and that path lives in the composition's timeline: reading it from the
// rendered page is the only way it cannot drift from the film. Seeks the
// composition's timeline with the product's own headless Chrome and reports each
// selector's client rect per frame.
//
//   node tools/dom_path.mjs <composition.html> <selectors.json> <out.json> [step]
//   node tools/dom_path.mjs <composition.html> --text <out.json> [step]
//
// selectors.json is timings.json's "dom" list: [{"selector": "#draft", ...}].
// --text replaces it with every line of text in the page - each element whose
// own child is a text node and which has no element children - so a block that
// renders on more lines than the DOM lays out can be found without a list of
// selectors to keep. In that mode a box is reported only while the line is
// actually on screen: opacity is multiplied down the ancestor chain, not read
// off the element alone, because a line inside a hidden scene is not visible
// just because it is opaque itself.

import { spawn } from 'node:child_process';
import { mkdtempSync, globSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

const [composition, selectorsPath, outPath, stepArg] = process.argv.slice(2);
const textMode = selectorsPath === '--text';
if (!composition || !selectorsPath || !outPath) {
  console.error('usage: dom_path.mjs <composition.html> <selectors.json> <out.json> [step]');
  process.exit(2);
}
const step = Number(stepArg || 1);

const chrome = globSync(join(process.env.HOME, '.mahbot/chrome-headless-shell/*/chrome-headless-shell-*/chrome-headless-shell'))[0];
if (!chrome) {
  console.error('no chrome-headless-shell under ~/.mahbot');
  process.exit(2);
}

const selectors = textMode ? [] : JSON.parse(readFileSync(selectorsPath, 'utf8'));
const port = 9300 + Math.floor(Math.random() * 400);
const dir = mkdtempSync(join(tmpdir(), 'dom-path-'));
const proc = spawn(chrome, [
  `--remote-debugging-port=${port}`, `--user-data-dir=${dir}`, '--headless',
  '--hide-scrollbars', '--mute-audio', '--allow-file-access-from-files',
  '--window-size=1920,1920', '--force-device-scale-factor=1', 'about:blank',
], { stdio: ['ignore', 'ignore', 'pipe'] });

let ws;
for (let i = 0; i < 100 && !ws; i++) {
  try {
    const list = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json();
    const page = list.find(t => t.type === 'page');
    if (page) ws = new WebSocket(page.webSocketDebuggerUrl);
  } catch {}
  if (!ws) await new Promise(r => setTimeout(r, 100));
}
await new Promise((res, rej) => { ws.onopen = res; ws.onerror = rej; });

let id = 0;
const pending = new Map();
ws.onmessage = ev => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { res, rej } = pending.get(msg.id);
    pending.delete(msg.id);
    msg.error ? rej(new Error(JSON.stringify(msg.error))) : res(msg.result);
  }
};
const send = (method, params = {}) => new Promise((res, rej) => {
  const i = ++id;
  pending.set(i, { res, rej });
  ws.send(JSON.stringify({ id: i, method, params }));
});
const evaluate = async expr => {
  const r = await send('Runtime.evaluate', { expression: expr, awaitPromise: true, returnByValue: true });
  if (r.exceptionDetails) throw new Error(r.exceptionDetails.exception?.description || 'evaluate failed');
  return r.result.value;
};

await send('Page.enable');
await send('Runtime.enable');
await send('Page.addScriptToEvaluateOnNewDocument', { source: 'window.__timelines = window.__timelines || {};' });
await send('Page.navigate', { url: 'file://' + resolve(composition) });

let ready = false;
for (let i = 0; i < 300 && !ready; i++) {
  ready = await evaluate('!!(window.__timelines && window.__timelines.promo && window.gsap)');
  if (!ready) await new Promise(r => setTimeout(r, 100));
}
if (!ready) {
  console.error('the composition never registered a timeline');
  proc.kill('SIGKILL');
  process.exit(1);
}

const root = await evaluate('JSON.stringify({duration: Number(document.getElementById("root").dataset.duration), fps: Number(document.getElementById("root").dataset.fps)})');
const { duration, fps } = JSON.parse(root);
// Every line of text, tagged so the frame loop can ask for it by selector, with
// the window of the scene it belongs to. A scene outside its window is still in
// the page - hyperframes is what stops drawing it - so the window has to be
// carried here or a line that is not on screen is measured as if it were.
const textEntries = textMode ? JSON.parse(await evaluate(`(() => {
  const out = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.children.length) continue;
    if (![...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) continue;
    el.dataset.domPath = 'n' + out.length;
    let clip = el.closest('[data-start]');
    const start = clip ? Number(clip.dataset.start) : 0;
    const span = clip ? Number(clip.dataset.duration) : Infinity;
    out.push({ selector: '[data-dom-path="n' + out.length + '"]', start, end: start + span });
  }
  return JSON.stringify(out);
})()`)) : null;
const list = JSON.stringify(textMode ? textEntries.map(e => e.selector)
                                     : selectors.map(s => s.selector));

const frames = [];
for (let n = 0; n * (1 / fps) < duration; n += step) {
  const t = n / fps;
  const json = await evaluate(`(() => {
    const tl = window.__timelines.promo;
    tl.pause();
    tl.seek(${t});
    const out = {};
    for (const sel of ${list}) {
      const els = [...document.querySelectorAll(sel)];
      const visible = el => {
        if (${textMode}) {
          let o = 1;
          for (let n = el; n && n.nodeType === 1; n = n.parentElement) {
            const s = getComputedStyle(n);
            if (s.display === 'none' || s.visibility === 'hidden') return false;
            o *= Number(s.opacity);
          }
          return o >= 0.05;
        }
        const st = getComputedStyle(el);
        return !(Number(st.opacity) < 0.02 || st.visibility === 'hidden' || st.display === 'none');
      };
      const boxes = els.map(el => {
        const r = el.getBoundingClientRect();
        if (r.width < 1 || r.height < 1 || !visible(el)) return null;
        return [Math.round(r.x), Math.round(r.y), Math.round(r.x + r.width), Math.round(r.y + r.height)];
      }).filter(Boolean);
      out[sel] = boxes;
    }
    return JSON.stringify(out);
  })()`);
  frames.push({ frame: n, t: Number(t.toFixed(4)), boxes: JSON.parse(json) });
}

writeFileSync(outPath, JSON.stringify(textMode
  ? { fps, duration, step, frames, lines: textEntries }
  : { fps, duration, step, frames }));
console.log(`wrote ${outPath}: ${frames.length} frames, ${textMode ? 'every line of text' : selectors.length + ' selectors'}`);
proc.kill('SIGKILL');
ws.close();
