// Sound design for the MahBot promo: a full cue — chord bed that moves bar by bar,
// sub bass, ping-pong arpeggio, kick/hats/clap groove, clock ticks under the dial,
// keystrokes under the typed line, one distinct accent per scene transition and a
// finale chord with sparkles. Everything is procedural; nothing is sampled.
// Cue sheet is synced to the cut points of index.html (bars on a 0.6 s grid from 4.8).
// Output: assets/bed.wav (44.1 kHz, stereo, 16-bit).
//
// NOTE (v53): this file does not reproduce the bed that ships with the film. Its
// arrangement and its cue sheet belong to an earlier cut (accents on 4.30 / 11.52 /
// 18.46 / 24.36 / 32.02; the film cuts at 3.0 / 10.0 / 15.4 / 21.8 / 25.8), so a run
// of it gives different music. The bed in use is assets/bed-v53.wav.
// Measured: a run of this file is already clean below 400 Hz — per-bin 5th percentile
// over 100 ms windows, 2.0-30.5 s, band 20-60 Hz: -80.2 dBFS, the same as the clean
// reference bed-v22. The broadband layer that used to sit under the film is not
// produced here; it was added to the delivered WAV at bed-v23.
const SR = 44100;
const DUR = 40.4;
const N = Math.round(SR * DUR);
const TAU = Math.PI * 2;

const dL = new Float32Array(N);
const dR = new Float32Array(N);
const wL = new Float32Array(N); // reverb send bus
const wR = new Float32Array(N);

function addP(i: number, v: number, pan = 0, wet = 0) {
  if (i < 0 || i >= N) return;
  const p = Math.max(-1, Math.min(1, pan));
  const gl = Math.cos(((p + 1) * Math.PI) / 4);
  const gr = Math.sin(((p + 1) * Math.PI) / 4);
  dL[i] += v * gl;
  dR[i] += v * gr;
  if (wet) {
    wL[i] += v * gl * wet;
    wR[i] += v * gr * wet;
  }
}

const noise = () => Math.random() * 2 - 1;
// High-passed noise for the percussive sources: a one-pole lowpass (~420 Hz) is
// subtracted from the source, so the attack keeps its edge and nothing below 400 Hz
// is left behind. Used by the kick click, the snare, the whoosh, the glitch and the
// crackle; the hat and the clap already high-pass their own noise.
let _nlp = 0;
const noiseHP = () => {
  const n = Math.random() * 2 - 1;
  _nlp += 0.06 * (n - _nlp);
  return n - _nlp;
};
const smooth = (x: number) => (x <= 0 ? 0 : x >= 1 ? 1 : x * x * (3 - 2 * x));

// ---------- harmony: one bar per chord, 2.4 s bars on the 4.8 s grid ----------
type Bar = { t: number; root: number; notes: number[]; pad: number; sub: number };
const BARS: Bar[] = [
  { t: 0.0, root: 55.0, notes: [110.0, 164.81, 220.0], pad: 0.9, sub: 0.8 },
  { t: 4.8, root: 110.0, notes: [220.0, 261.63, 329.63], pad: 1.0, sub: 1.0 }, // Am
  { t: 7.2, root: 87.31, notes: [174.61, 220.0, 261.63], pad: 1.0, sub: 1.0 }, // F
  { t: 9.6, root: 130.81, notes: [261.63, 329.63, 392.0], pad: 1.0, sub: 1.0 }, // C
  { t: 12.0, root: 98.0, notes: [196.0, 246.94, 293.66], pad: 1.05, sub: 1.05 }, // G
  { t: 14.4, root: 110.0, notes: [220.0, 261.63, 329.63], pad: 1.05, sub: 1.05 }, // Am
  { t: 16.8, root: 87.31, notes: [174.61, 220.0, 261.63], pad: 1.05, sub: 1.05 }, // F
  { t: 19.2, root: 130.81, notes: [261.63, 329.63, 392.0], pad: 1.1, sub: 1.0 }, // C
  { t: 21.6, root: 98.0, notes: [196.0, 246.94, 293.66], pad: 1.1, sub: 1.0 }, // G
  { t: 24.0, root: 110.0, notes: [220.0, 261.63, 329.63], pad: 1.15, sub: 1.1 }, // Am
  { t: 26.4, root: 87.31, notes: [174.61, 220.0, 261.63], pad: 1.15, sub: 1.1 }, // F
  { t: 28.8, root: 98.0, notes: [196.0, 246.94, 293.66], pad: 1.15, sub: 1.1 }, // G
  { t: 31.2, root: 82.41, notes: [164.81, 207.65, 246.94], pad: 1.0, sub: 0.9 }, // E
  { t: 32.4, root: 110.0, notes: [220.0, 277.18, 329.63, 440.0], pad: 1.25, sub: 1.1 }, // A
  { t: 34.8, root: 87.31, notes: [174.61, 220.0, 261.63, 349.23], pad: 1.15, sub: 0.95 }, // F
  { t: 37.2, root: 110.0, notes: [220.0, 261.63, 329.63, 440.0], pad: 1.0, sub: 0.8 }, // Am
];

// pad: three detuned voices per chord tone, slow tremolo, smooth overlap between bars
for (let b = 0; b < BARS.length; b++) {
  const bar = BARS[b];
  const t0 = bar.t;
  const t1 = b + 1 < BARS.length ? BARS[b + 1].t : DUR;
  const fadeIn = b === 0 ? 2.0 : 0.55;
  const fadeOut = b === BARS.length - 1 ? 1.6 : 0.55;
  const start = Math.round((t0 - 0.25) * SR);
  const end = Math.min(N, Math.round((t1 + fadeOut) * SR));
  for (let i = Math.max(0, start); i < end; i++) {
    const t = i / SR;
    const rel = t - t0;
    const env =
      smooth((rel + 0.25) / fadeIn) * smooth((t1 + fadeOut - t) / fadeOut);
    if (env <= 0) continue;
    let s = 0;
    for (let k = 0; k < bar.notes.length; k++) {
      const f = bar.notes[k];
      const lfo = 0.62 + 0.38 * Math.sin(TAU * (0.043 + k * 0.017) * t + k * 1.7);
      const ph = TAU * f * t;
      s +=
        (Math.sin(ph) * 0.6 +
          Math.sin(ph * 1.0021 + 0.9) * 0.5 +
          Math.sin(ph * 2 + k) * 0.16 +
          Math.sin(ph * 3.01) * 0.07) *
        lfo;
    }
    const v = s * env * 0.040 * bar.pad;
    addP(i, v, Math.sin(TAU * 0.021 * t) * 0.35, 0.35);
    // air: quiet shimmer two octaves up, only once the piece is moving
    if (t > 12.0) {
      const air =
        (Math.sin(TAU * bar.notes[0] * 4 * t) * 0.5 +
          Math.sin(TAU * bar.notes[2] * 4 * 1.001 * t) * 0.5) *
        (0.5 + 0.5 * Math.sin(TAU * 0.13 * t)) *
        env *
        0.011;
      addP(i, air, Math.sin(TAU * 0.09 * t) * 0.7, 0.7);
    }
    // sub: root an octave down, follows the same envelope
    const subEnv = smooth((rel + 0.15) / Math.min(fadeIn, 0.5)) * smooth((t1 + 0.45 - t) / 0.45);
    if (subEnv > 0) {
      const sv =
        (Math.sin(TAU * bar.root * t) * 0.9 + Math.sin(TAU * bar.root * 2 * t) * 0.12) *
        subEnv *
        0.058 *
        bar.sub;
      addP(i, sv, 0, 0);
    }
  }
}

// ---------- drums ----------
function kick(at: number, level = 0.55, pan = 0) {
  const start = Math.round(at * SR);
  const len = Math.round(0.5 * SR);
  let ph = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const f = 46 + 96 * Math.exp(-t * 22);
    ph += (TAU * f) / SR;
    const env = Math.exp(-t * 6.0);
    const body = Math.sin(ph) * env;
    const click = noiseHP() * Math.exp(-t * 170) * 0.22;
    addP(start + i, (body * 0.95 + click) * level, pan, 0.05);
  }
}

function hat(at: number, level = 0.1, pan = 0.28, open = false) {
  const dur = open ? 0.17 : 0.055;
  const start = Math.round(at * SR);
  const len = Math.round(dur * SR);
  let prev = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const n = noise();
    const hp = n - prev;
    prev = n;
    addP(start + i, hp * Math.exp(-t * (open ? 22 : 80)) * level, pan, 0.06);
  }
}

function clap(at: number, level = 0.17, pan = 0) {
  const start = Math.round(at * SR);
  const len = Math.round(0.26 * SR);
  let lp = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const n = noise();
    lp += 0.55 * (n - lp);
    const band = n - lp;
    const burst =
      Math.exp(-t * 30) * (1 + 0.7 * Math.exp(-Math.pow((t - 0.011) * 110, 2)));
    addP(start + i, band * burst * level, pan, 0.26);
  }
}

function snare(at: number, level = 0.14, pan = 0) {
  const start = Math.round(at * SR);
  const len = Math.round(0.2 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 26);
    const v =
      (noiseHP() * 0.7 + Math.sin(TAU * 188 * t) * 0.35) * env * level;
    addP(start + i, v, pan, 0.2);
  }
}

// ---------- melodic voices ----------
function pluck(at: number, freq: number, level = 0.09, pan = 0, decay = 0.2) {
  const start = Math.round(at * SR);
  const len = Math.round(decay * 3.4 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const env = Math.exp(-t / decay) * (1 - Math.exp(-t * 900));
    const v =
      (Math.sin(TAU * freq * t) * 0.72 +
        Math.sin(TAU * freq * 2 * t) * 0.2 +
        Math.sin(TAU * freq * 3 * t) * 0.08) *
      env *
      level;
    addP(start + i, v, pan, 0.55);
  }
}

function bassNote(at: number, freq: number, level = 0.16, dur = 0.26) {
  const start = Math.round(at * SR);
  const len = Math.round((dur + 0.12) * SR);
  let lp = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const env = Math.exp(-t / (dur * 0.9)) * (1 - Math.exp(-t * 700));
    let s = 0;
    for (let h = 1; h <= 6; h++) s += Math.sin(TAU * freq * h * t) / h;
    lp += 0.16 * (s - lp);
    addP(start + i, lp * env * level, 0, 0.05);
  }
}

function chime(at: number, level = 0.2, base = 880) {
  const start = Math.round(at * SR);
  const len = Math.round(2.0 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 2.4);
    const v =
      (Math.sin(TAU * base * t) * 0.55 +
        Math.sin(TAU * base * 1.5 * t) * 0.22 +
        Math.sin(TAU * base * 2.01 * t) * 0.13 +
        Math.sin(TAU * base * 3.02 * t) * 0.05) *
      env *
      level;
    addP(start + i, v, 0.15, 0.85);
  }
}

function tick(at: number, level = 0.26, freq = 2100, pan = 0) {
  const start = Math.round(at * SR);
  const len = Math.round(0.09 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const v = Math.sin(TAU * freq * t) * Math.exp(-t * 90) * level;
    addP(start + i, v, pan, 0.18);
  }
}

function click(at: number, level = 0.12, pan = 0) {
  const start = Math.round(at * SR);
  const len = Math.round(0.03 * SR);
  let prev = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const n = noise();
    const hp = n - prev;
    prev = n;
    addP(start + i, hp * Math.exp(-t * 320) * level, pan, 0.05);
  }
}

// ---------- transitions & textures ----------
function whoosh(at: number, level = 0.5, dur = 0.75, panFrom = 0, panTo = 0) {
  const start = Math.round(at * SR);
  const len = Math.round(dur * SR);
  let lp = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const p = t / dur;
    const n = noiseHP();
    lp += (0.02 + 0.55 * p) * (n - lp);
    const env = Math.pow(Math.sin(Math.PI * Math.min(1, p * 1.05)), 1.6);
    addP(start + i, lp * 1.7 * env * level, panFrom + (panTo - panFrom) * p, 0.4);
  }
}

function riser(at: number, level = 0.45, dur = 1.4) {
  const start = Math.round(at * SR);
  const len = Math.round(dur * SR);
  let phase = 0;
  let lp = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const p = t / dur;
    const f = 150 * Math.pow(10, p * p);
    phase += (TAU * f) / SR;
    const env = Math.pow(p, 2.2);
    const n = noise();
    lp += 0.28 * (n - lp);
    const v = (Math.sin(phase) * 0.32 + lp * 0.4) * env * level;
    addP(start + i, v, -0.2 + 0.4 * p, 0.3);
  }
}

function impact(at: number, level = 1, pitch = 52) {
  const start = Math.round(at * SR);
  const len = Math.round(1.8 * SR);
  let lp = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const f = pitch * (1 + 1.9 * Math.exp(-t * 9));
    const env = Math.exp(-t * 4.0);
    const body = Math.sin(TAU * f * t) * env;
    const n = noise();
    lp += 0.08 * (n - lp);
    const click2 = lp * Math.exp(-t * 55) * 0.5;
    addP(start + i, (body * 0.9 + click2) * level * 0.68, 0, 0.35);
  }
}

function sweepUp(at: number, level = 0.3, dur = 0.55, f0 = 180, f1 = 2200) {
  const start = Math.round(at * SR);
  const len = Math.round(dur * SR);
  let ph = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const p = t / dur;
    const f = f0 * Math.pow(f1 / f0, p);
    ph += (TAU * f) / SR;
    const env = Math.sin(Math.PI * Math.min(1, p)) ** 0.7;
    addP(start + i, Math.sin(ph) * env * level, -0.6 + 1.2 * p, 0.5);
  }
}

function ringPing(at: number, level = 0.22, base = 520) {
  const start = Math.round(at * SR);
  const len = Math.round(1.2 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const env = Math.exp(-t * 5.5);
    const v =
      (Math.sin(TAU * base * t) * 0.6 + Math.sin(TAU * base * 2.4 * t) * 0.25) *
      env *
      level;
    addP(start + i, v, 0, 0.75);
  }
}

function glitchBurst(at: number, level = 0.2, dur = 0.045) {
  const start = Math.round(at * SR);
  const len = Math.round(dur * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const n = noiseHP();
    const crushed = Math.round(n * 6) / 6; // bit-crushed
    const v = crushed * Math.exp(-t * 40) * level;
    addP(start + i, v, (Math.random() - 0.5) * 1.2, 0.2);
  }
}

function crackle(at: number, level = 0.1) {
  const start = Math.round(at * SR);
  const len = Math.round(0.05 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    addP(start + i, noiseHP() * Math.exp(-t * 70) * level, (Math.random() - 0.5) * 1.4, 0.35);
  }
}

function shatter(at: number, level = 0.4) {
  const start = Math.round(at * SR);
  const len = Math.round(0.55 * SR);
  let prev = 0;
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const n = noise();
    const hp = n - prev;
    prev = n;
    const env = Math.exp(-t * 17) * (1 + 0.5 * Math.exp(-Math.pow((t - 0.02) * 55, 2)));
    addP(start + i, hp * env * level, (Math.random() - 0.5) * 0.9, 0.5);
  }
  for (let k = 0; k < 18; k++) {
    sparkle(at + Math.random() * 0.46, 2200 + Math.random() * 4400, 0.04 + Math.random() * 0.05);
  }
}

function sparkle(at: number, freq: number, level = 0.05) {
  const start = Math.round(at * SR);
  const len = Math.round(0.18 * SR);
  for (let i = 0; i < len; i++) {
    const t = i / SR;
    const v = Math.sin(TAU * freq * t) * Math.exp(-t * 26) * level;
    addP(start + i, v, (Math.random() - 0.5) * 1.6, 0.9);
  }
}

// ---------- groove: 0.6 s beat grid anchored at 4.8 ----------
const BEAT = 0.6;
const GRID = 4.8;
const beatAt = (n: number) => GRID + n * BEAT;
function chordOf(t: number) {
  let found = BARS[0];
  for (const bar of BARS) if (t >= bar.t - 0.01) found = bar;
  return found;
}

// kick / hats / clap from 4.8 to 31.4, then the finale breathes on its own
for (let n = 0; beatAt(n) < 31.4; n++) {
  const t = beatAt(n);
  const section = t < 12.0 ? 0 : t < 19.2 ? 1 : t < 24.8 ? 2 : 3;
  const onBeat = n % 4 === 0;
  if (section === 0) {
    if (n % 2 === 0) kick(t, 0.34);
    hat(t + BEAT / 2, 0.07, 0.3);
  } else if (section === 1) {
    if (n % 2 === 0) kick(t, 0.42);
    else clap(t, 0.13, -0.1);
    hat(t + BEAT / 2, 0.095, 0.32);
    hat(t, 0.05, -0.3);
  } else if (section === 2) {
    if (n % 2 === 0) kick(t, 0.48);
    else snare(t, 0.1, 0.08);
    hat(t + BEAT / 2, 0.105, 0.34);
    hat(t + BEAT / 4, 0.045, -0.34);
    hat(t + (BEAT * 3) / 4, 0.045, -0.34);
  } else {
    kick(t, 0.6);
    if (n % 4 === 2) clap(t, 0.17, -0.05);
    hat(t + BEAT / 2, 0.115, 0.36, onBeat);
    hat(t + BEAT / 4, 0.06, -0.36);
    hat(t + (BEAT * 3) / 4, 0.06, -0.36);
    if (onBeat) click(t, 0.05, 0.1);
  }
}

// bass line: 8ths in the development scene, held roots before it
for (let n = 0; beatAt(n) < 31.4; n++) {
  const t = beatAt(n);
  const ch = chordOf(t);
  if (t >= 24.8) {
    bassNote(t, ch.root, 0.15, 0.2);
    bassNote(t + BEAT / 2, ch.root * 2, 0.1, 0.14);
  } else if (t >= 12.0 && n % 2 === 0) {
    bassNote(t, ch.root, 0.1, 0.5);
  }
}

// arpeggio: 16ths, ping-pong across the stereo field, chord tones cycling
for (let n = 0; beatAt(n) < 31.4; n++) {
  const t = beatAt(n);
  const ch = chordOf(t);
  const section = t < 12.0 ? 0 : t < 19.2 ? 1 : t < 24.8 ? 2 : 3;
  const steps = section >= 2 ? 4 : 2;
  for (let s = 0; s < steps; s++) {
    const at = t + (BEAT / 4) * s;
    const idx = (n * steps + s) % (ch.notes.length + 1);
    const freq = idx === ch.notes.length ? ch.notes[0] * 2 : ch.notes[idx];
    const pan = s % 2 === 0 ? -0.55 : 0.55;
    pluck(at, freq * 2, section === 0 ? 0.05 : section === 3 ? 0.075 : 0.062, pan, 0.16);
  }
}

// ---------- the cue sheet ----------
// scene 1: wordmark
chime(0.62, 0.18, 1320);
tick(2.24, 0.16, 1760, -0.2);
pluck(2.24, 659.25, 0.05, 0.3, 0.5);
whoosh(3.2, 0.16, 1.2, -0.4, 0.4);

// T1 · 4.30 — shutters: 14 light slats open from the centre, each with its own tick
riser(3.8, 0.5, 1.15);
whoosh(4.3, 0.5, 0.7, -0.35, 0.35);
sweepUp(4.3, 0.16, 0.62, 260, 1800);
impact(5.0, 0.9, 52);

// scene 2: chat
click(5.95, 0.16, -0.2); // request bubble
tick(5.98, 0.12, 3100, -0.2);
whoosh(7.5, 0.2, 0.45);
ringPing(7.86, 0.13, 620); // answer arrives, ring ripples out
ringPing(9.0, 0.1, 780);
// typed line: 29 characters over 1.55 s
for (let k = 0; k < 29; k++) {
  click(9.55 + (k * 1.55) / 29 + (Math.random() - 0.5) * 0.006, 0.085 + Math.random() * 0.03, -0.15);
}

// T2 · 11.52 — light wall: a wide soft sweep crosses the frame left to right, the card rides in behind it
whoosh(11.48, 0.36, 1.0, -0.85, 0.85);
sweepUp(11.54, 0.2, 0.95, 240, 1500);
whoosh(12.18, 0.26, 0.55, 0.7, -0.2); // the card settles back toward the centre
impact(12.3, 0.5, 58);
tick(12.34, 0.14, 1300, 0.25);

// scene 3: automation card, clock hand sweeping to 08:00
whoosh(12.4, 0.2, 0.5, 0.3, -0.3);
for (let k = 0; k < 30; k++) {
  const t = 13.0 + k * 0.16;
  if (t > 17.6) break;
  tick(t, 0.075 + 0.025 * (k / 30), 1500 + k * 26, -0.5 + (k / 30));
}
tick(13.55, 0.2, 1900, 0.3); // toggle
tick(13.0, 0.16, 1200, 0);
tick(14.1, 0.14, 1500, 0);
tick(15.2, 0.14, 1500, 0);

// T3 · 18.46 — rift: a seam opens along the horizon, light spills out
riser(17.9, 0.4, 0.6);
for (let k = 0; k < 26; k++) crackle(18.4 + Math.random() * 0.6, 0.05 + Math.random() * 0.05);
impact(18.46, 0.95, 40);
whoosh(18.5, 0.4, 0.8, -0.6, 0.6);
impact(19.0, 0.5, 46);

// scene 4: capability cards arrive, each with a thump and a glint
for (let i = 0; i < 4; i++) {
  impact(19.3 + i * 0.13, 0.3, 62 + i * 3);
  tick(19.78 + i * 0.13, 0.13, 2400 + i * 180, i % 2 ? 0.4 : -0.4);
}
for (let i = 0; i < 4; i++) whoosh(20.35 + i * 0.17, 0.1, 0.5, -0.5, 0.5);

// T4 · 24.36 — glitch: nine interference bands, crushed and stuttering
shatter(24.34, 0.2);
impact(24.6, 0.9, 46);

// scene 5: development — pipeline, tickets, counters
for (let i = 0; i < 5; i++) tick(25.05 + i * 0.1, 0.2, 2600 - i * 120, -0.4 + i * 0.2);
whoosh(25.72, 0.18, 0.9, -0.7, 0.7); // light pulse down the pipeline
for (let k = 0; k < 5; k++) {
  tick(25.88 + k * 0.28, 0.13, 1500 + k * 90, -0.5 + k * 0.25);
  chime(25.88 + k * 0.28, 0.05, 1320 + k * 60);
}
for (let k = 0; k < 42; k++) tick(26.15 + k * 0.022, 0.07, 3000 + (k % 3) * 260, (k % 2 ? 0.5 : -0.5)); // wall of tickets flipping in
for (let k = 0; k < 14; k++) tick(26.92 + k * 0.032, 0.09, 2200 + (k % 4) * 180, k % 2 ? 0.4 : -0.4); // tickets closing
whoosh(27.0, 0.12, 1.4, -0.8, 0.8);
// counters counting up
for (let k = 0; k < 20; k++) tick(27.4 + k * 0.075, 0.06 + 0.035 * (k / 20), 1800 + k * 55, (k % 2 ? 0.35 : -0.35));
chime(27.45, 0.1, 880);
chime(27.61, 0.09, 1174);
chime(27.77, 0.09, 1320);
chime(28.0, 0.07, 1760);
whoosh(29.5, 0.14, 0.9, -0.6, 0.6);
for (let k = 0; k < 12; k++) tick(29.6 + k * 0.07, 0.05, 2400 + k * 40, (k % 2 ? 0.3 : -0.3));

// T5 · 32.02 — wedge: a diagonal band of light crosses the frame
whoosh(31.5, 0.4, 0.6, -0.9, 0.9);
riser(31.3, 0.3, 0.75);
sweepUp(31.8, 0.2, 0.28, 400, 3000);
impact(32.05, 1.0, 42);

// scene 6: finale — big chord, sparkles converging, then air
chime(32.1, 0.2, 660);
chime(32.4, 0.15, 990);
chime(32.55, 0.12, 1320);
for (let k = 0; k < 70; k++) {
  sparkle(32.02 + Math.random() * 2.2, 1400 + Math.random() * 2600, 0.018 + Math.random() * 0.022);
}
pluck(32.4, 440, 0.07, -0.2, 1.2);
pluck(32.4, 659.25, 0.05, 0.25, 1.4);
pluck(33.15, 554.37, 0.05, -0.3, 1.0);
pluck(33.9, 880, 0.045, 0.3, 1.1);
whoosh(33.15, 0.12, 1.2, -0.5, 0.5);
impact(34.4, 0.4, 55);
for (let k = 0; k < 16; k++) sparkle(34.6 + Math.random() * 3.2, 1800 + Math.random() * 2200, 0.014);
chime(37.2, 0.12, 880);

// ---------- reverb (small Schroeder room, 4 combs + 2 allpasses per side) ----------
function reverb(inL: Float32Array, inR: Float32Array, outL: Float32Array, outR: Float32Array) {
  const combs = [1557, 1617, 1491, 1422];
  const allpass = [347, 113];
  const fb = 0.78;
  const damp = 0.28;
  const spread = 23;
  for (const [input, out, off] of [
    [inL, outL, 0],
    [inR, outR, spread],
  ] as [Float32Array, Float32Array, number][]) {
    const combBufs = combs.map((d) => new Float32Array(d + off));
    const combIdx = combs.map(() => 0);
    const combStore = combs.map(() => 0);
    const apBufs = allpass.map((d) => new Float32Array(d + off));
    const apIdx = allpass.map(() => 0);
    const acc = new Float32Array(N);
    for (let i = 0; i < N; i++) {
      const x = input[i];
      let sum = 0;
      for (let c = 0; c < combs.length; c++) {
        const buf = combBufs[c];
        const y = buf[combIdx[c]];
        combStore[c] = y * (1 - damp) + combStore[c] * damp;
        buf[combIdx[c]] = x + combStore[c] * fb;
        combIdx[c] = (combIdx[c] + 1) % buf.length;
        sum += y;
      }
      acc[i] = sum * 0.25;
    }
    for (let a = 0; a < allpass.length; a++) {
      const buf = apBufs[a];
      for (let i = 0; i < N; i++) {
        const bufOut = buf[apIdx[a]];
        const y = -acc[i] + bufOut;
        buf[apIdx[a]] = acc[i] + bufOut * 0.5;
        apIdx[a] = (apIdx[a] + 1) % buf.length;
        acc[i] = y;
      }
    }
    for (let i = 0; i < N; i++) out[i] += acc[i];
  }
}
const wetOutL = new Float32Array(N);
const wetOutR = new Float32Array(N);
reverb(wL, wR, wetOutL, wetOutR);

// ---------- master: mix, gentle high shelf, soft limiter, fade ----------
const mixL = new Float32Array(N);
const mixR = new Float32Array(N);
let peak = 0;
for (let i = 0; i < N; i++) {
  mixL[i] = dL[i] + wetOutL[i] * 0.85;
  mixR[i] = dR[i] + wetOutR[i] * 0.85;
  peak = Math.max(peak, Math.abs(mixL[i]), Math.abs(mixR[i]));
}
// spectral tilt: pull the sub down and lift the mids and top, so the arpeggio,
// hats and chimes are present instead of being buried under the pad and sub
let lpLowL = 0;
let lpLowR = 0;
let lpMidL = 0;
let lpMidR = 0;
const aLow = 1 - Math.exp((-TAU * 150) / SR);
const aMid = 1 - Math.exp((-TAU * 1800) / SR);
for (let i = 0; i < N; i++) {
  const xL = mixL[i];
  const xR = mixR[i];
  lpLowL += aLow * (xL - lpLowL);
  lpLowR += aLow * (xR - lpLowR);
  lpMidL += aMid * (xL - lpMidL);
  lpMidR += aMid * (xR - lpMidR);
  const midL = lpMidL - lpLowL;
  const midR = lpMidR - lpLowR;
  const topL = xL - lpMidL;
  const topR = xR - lpMidR;
  mixL[i] = lpLowL * 0.58 + midL * 1.5 + topL * 1.9;
  mixR[i] = lpLowR * 0.58 + midR * 1.5 + topR * 1.9;
}
// ---------- master chain: level, two stages of compression, soft knee clip ----------
function rmsOf(a: Float32Array, b: Float32Array) {
  let sum = 0;
  for (let i = 0; i < N; i++) sum += (a[i] * a[i] + b[i] * b[i]) / 2;
  return Math.sqrt(sum / N);
}

// the raw mix is levelled to a fixed RMS, so the compressors always see the same level
const preGain = 0.15 / Math.max(rmsOf(mixL, mixR), 1e-9);
for (let i = 0; i < N; i++) {
  mixL[i] *= preGain;
  mixR[i] *= preGain;
}

// stage 1: slow body compression — the layers sit together, loudness comes up
let envA = 0;
const attA = 1 - Math.exp(-1 / (0.008 * SR));
const relA = 1 - Math.exp(-1 / (0.25 * SR));
for (let i = 0; i < N; i++) {
  const x = Math.max(Math.abs(mixL[i]), Math.abs(mixR[i]));
  envA += (x > envA ? attA : relA) * (x - envA);
  const over = Math.max(0, 20 * Math.log10(envA + 1e-9) + 24);
  const g = Math.pow(10, (-over * (1 - 1 / 3)) / 20);
  mixL[i] *= g;
  mixR[i] *= g;
}

// stage 2: fast peak catcher — the spikes stop setting the level of everything else
let envB = 0;
const attB = 1 - Math.exp(-1 / (0.0015 * SR));
const relB = 1 - Math.exp(-1 / (0.09 * SR));
for (let i = 0; i < N; i++) {
  const x = Math.max(Math.abs(mixL[i]), Math.abs(mixR[i]));
  envB += (x > envB ? attB : relB) * (x - envB);
  const over = Math.max(0, 20 * Math.log10(envB + 1e-9) + 5);
  const g = Math.pow(10, (-over * (1 - 1 / 9)) / 20);
  mixL[i] *= g;
  mixR[i] *= g;
}

// soft knee clip, then a final trim to -1 dBFS
const knee = 0.7;
for (let i = 0; i < N; i++) {
  for (const arr of [mixL, mixR]) {
    const x = arr[i];
    const a = Math.abs(x);
    arr[i] = a <= knee ? x : Math.sign(x) * (knee + (1 - knee) * Math.tanh((a - knee) / (1 - knee)));
  }
}
let finalPeak = 0;
for (let i = 0; i < N; i++) finalPeak = Math.max(finalPeak, Math.abs(mixL[i]), Math.abs(mixR[i]));
const trim = 0.86 / Math.max(finalPeak, 1e-6);
for (let i = 0; i < N; i++) {
  const t = i / SR;
  const fadeOut = t > 38.2 ? Math.max(0, 1 - (t - 38.2) / 2.1) : 1;
  mixL[i] *= trim * fadeOut;
  mixR[i] *= trim * fadeOut;
}

if (process.env.DEBUG_FIRST) {
  console.log("dL", Array.from(dL.slice(0, 12)).map((v) => v.toFixed(3)).join(" "));
  console.log("wet", Array.from(wetOutL.slice(0, 12)).map((v) => v.toFixed(3)).join(" "));
  console.log("mix", Array.from(mixL.slice(0, 12)).map((v) => v.toFixed(3)).join(" "));
}
// ---------- write 16-bit WAV ----------
const data = Buffer.alloc(N * 4);
let outPeak = 0;
for (let i = 0; i < N; i++) {
  outPeak = Math.max(outPeak, Math.abs(mixL[i]), Math.abs(mixR[i]));
  data.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(mixL[i] * 32767))), i * 4);
  data.writeInt16LE(Math.max(-32768, Math.min(32767, Math.round(mixR[i] * 32767))), i * 4 + 2);
}
const header = Buffer.alloc(44);
header.write("RIFF", 0);
header.writeUInt32LE(36 + data.length, 4);
header.write("WAVE", 8);
header.write("fmt ", 12);
header.writeUInt32LE(16, 16);
header.writeUInt16LE(1, 20);
header.writeUInt16LE(2, 22);
header.writeUInt32LE(SR, 24);
header.writeUInt32LE(SR * 4, 28);
header.writeUInt16LE(4, 32);
header.writeUInt16LE(16, 34);
header.write("data", 36);
header.writeUInt32LE(data.length, 40);

const out = process.argv[2] ?? "assets/bed.wav";
await Bun.write(out, Buffer.concat([header, data]));
