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
//
// selectors.json is timings.json's "dom" list: [{"selector": "#draft", ...}].

import { spawn } from 'node:child_process';
import { mkdtempSync, globSync, readFileSync, writeFileSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join, resolve } from 'node:path';

const [composition, selectorsPath, outPath, stepArg] = process.argv.slice(2);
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

const selectors = JSON.parse(readFileSync(selectorsPath, 'utf8'));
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
const list = JSON.stringify(selectors.map(s => s.selector));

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
      const boxes = els.map(el => {
        const r = el.getBoundingClientRect();
        const st = getComputedStyle(el);
        if (r.width < 1 || r.height < 1 || Number(st.opacity) < 0.02 || st.visibility === 'hidden' || st.display === 'none') return null;
        return [Math.round(r.x), Math.round(r.y), Math.round(r.x + r.width), Math.round(r.y + r.height)];
      }).filter(Boolean);
      out[sel] = boxes;
    }
    return JSON.stringify(out);
  })()`);
  frames.push({ frame: n, t: Number(t.toFixed(4)), boxes: JSON.parse(json) });
}

writeFileSync(outPath, JSON.stringify({ fps, duration, step, frames }));
console.log(`wrote ${outPath}: ${frames.length} frames, ${selectors.length} selectors`);
proc.kill('SIGKILL');
ws.close();
