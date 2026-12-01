// Acting library: gesture/key poses with strong lines of action, registered into the shared POSES.
// Frame poses get (t, lt): global time and time since the pose started (for one-shot moves).
import { POSES } from './kairo3d.js';

const R = (raise, fwd, bend, out = 0, twist = 0) => ({ raise, fwd, bend, out, twist });
const hang = R(14, 4, 10, 4);
const hipHand = R(40, -10, 100, -60);

Object.assign(POSES, {
  // ---- talking gestures (snap in ~0.2 s on stressed words) ----
  gestOpen:   { face: 'smile', spine: { x: -4 }, head: { x: -6, z: 6 }, armL: R(46, 44, 34, 30, -50), armR: R(46, 44, 34, 30, -50), legL: { out: 6 }, legR: { out: 6 } },
  gestPointR: { face: 'smug', spine: { x: -4, z: 5, y: -10 }, head: { y: -24, z: 6, x: -6 }, armR: R(86, 22, 0, 0, -20), armL: hipHand, legL: { out: 7 }, legR: { out: 9, fwd: 8 } },
  gestChest:  { face: 'smug', spine: { x: -8 }, head: { x: -10, z: -6 }, armR: R(26, 58, 118, -36), armL: hang, legL: { out: 5 }, legR: { out: 5 } },
  gestTapHead:{ face: 'smug', spine: { x: -2, z: -4 }, head: { z: -12, x: -4 }, armR: R(70, 34, 150, -52, 20), armL: hipHand, legL: { out: 6 }, legR: { out: 6 } },
  gestWag: { face: 'smug', frame: (t) => ({ spine: { x: -3 }, head: { x: -6, y: Math.sin(t * 14) * 6 },
      armR: R(30, 70, 110, -20 + Math.sin(t * 16) * 22), armL: hipHand, legL: { out: 6 }, legR: { out: 6 } }) },
  gestShrug: { face: 'confused', spine: { x: -2 }, head: { z: 12, x: -6 }, armL: R(48, 20, 60, 82, -30), armR: R(48, 20, 60, 82, -30), legL: { out: 6 }, legR: { out: 6 } },
  // ---- big full-body reactions ----
  laughDoubled: { face: 'happy', frame: (t) => { const b = Math.sin(t * 15); return {
      hips: { y: -0.06 }, spine: { x: 34 + b * 6 }, head: { x: -26 + b * 6, z: Math.sin(t * 7) * 6 },
      armR: R(22, 52 + Math.max(0, b) * 22, 12), armL: R(30, 20, 96, -30), legL: { out: 10, knee: 24, fwd: 10 }, legR: { out: 10, knee: 24, fwd: 10 } }; } },
  laughBack: { face: 'happy', frame: (t) => { const b = Math.sin(t * 14); return {
      spine: { x: -16 + b * 4 }, head: { x: -22 + b * 6 }, armL: R(34, 34, 100, -40), armR: R(34, 34, 100, -40), legL: { out: 8 }, legR: { out: 8 }, root: { y: Math.abs(b) * 0.03 } }; } },
  recoil: { face: 'shocked', spine: { x: -20 }, head: { x: -16 }, hips: { y: -0.05 }, armL: R(62, 64, 70, 40), armR: R(62, 64, 70, 40), legL: { fwd: 22, knee: 16 }, legR: { fwd: -12, knee: 10 } },
  shockJump: { face: 'shocked', frame: (t, lt) => { const j = lt < 0.5 ? Math.sin(Math.min(1, lt / 0.5) * Math.PI) : 0; return {
      root: { y: j * 0.32 }, spine: { x: -10 }, head: { x: -12 },
      armL: R(120, 10, 20, 50), armR: R(120, 10, 20, 50), legL: { out: 14, knee: 10 + j * 30, fwd: j * 14 }, legR: { out: 14, knee: 10 + j * 30, fwd: j * 14 } }; } },
  slumpDeep: { face: 'sad', hips: { y: -0.08 }, spine: { x: 34 }, head: { x: 26 }, armL: R(8, 30, 6, 4), armR: R(8, 30, 6, 4), legL: { knee: 18, fwd: 10, out: 4 }, legR: { knee: 18, fwd: 10, out: 4 } },
  peer: { face: 'confused', spine: { x: 28 }, head: { x: 14 }, armL: R(30, -26, 70, -30), armR: R(30, -26, 70, -30), legL: { fwd: -8 }, legR: { fwd: 10, knee: 8 } },
  leanIn: { face: 'thinking', spine: { x: 22, z: 4 }, head: { x: -12, z: 8 }, armL: R(28, -30, 60, -20), armR: R(70, 30, 150, -50), legL: { fwd: -10 }, legR: { fwd: 12, knee: 6 } },
  fanSelf: { face: 'tired', frame: (t) => ({ spine: { x: -6 }, head: { x: -16, z: 8 },
      armR: R(40, 62, 104, -10 + Math.sin(t * 22) * 26), armL: R(18, 10, 20), legL: { out: 6 }, legR: { out: 6 } }) },
  glareLean: { face: 'angry', spine: { x: 18 }, head: { x: -16 }, armL: R(30, 20, 110, -60), armR: R(30, 20, 110, -60), legL: { fwd: 14, knee: 10, out: 8 }, legR: { fwd: -12, out: 8 } },
  stomp: { face: 'angry', frame: (t) => { const s = Math.sin(t * 9); return {
      hips: { y: -0.03 }, spine: { x: 8 }, head: { x: 4, y: s * 6 },
      armL: R(40, 40, 120, -50 + s * 10), armR: R(40, 40, 120, -50 - s * 10),
      legL: { fwd: Math.max(0, s) * 50, knee: Math.max(0, s) * 70 }, legR: { fwd: Math.max(0, -s) * 50, knee: Math.max(0, -s) * 70 } }; } },
  fidget: { face: 'smile', frame: (t) => ({ spine: { x: 2, y: Math.sin(t * 0.9) * 10 }, head: { y: Math.sin(t * 0.6) * 22, x: -4 },
      armL: R(16, 8, 14), armR: R(16, -14, 60, -30), legL: { out: 5, knee: Math.max(0, Math.sin(t * 1.3)) * 8 }, legR: { out: 5 } }) },
  cheerBig: { face: 'happy', frame: (t) => { const j = Math.max(0, Math.sin(t * 7)); return {
      root: { y: j * 0.26 }, hips: { y: -0.06 * (1 - j) }, spine: { x: -8 }, head: { x: -14 },
      armL: R(130 + j * 10, 6, 10, 30), armR: R(130 + j * 10, 6, 10, 30), legL: { out: 10, knee: (1 - j) * 34 + 10 }, legR: { out: 10, knee: (1 - j) * 34 + 10 } }; } },
  // ---- v5 comedy & prop-holding poses ----
  deadpanCool: { face: 'deadpan', spine: { x: -3, z: -3 }, head: { x: -2, y: 12, z: 5 },
      armL: R(30, 36, 98, -44), armR: R(30, 36, 98, -44), legL: { out: 7 }, legR: { out: 7 } },
  pointLaugh: { face: 'happy', frame: (t) => { const b = Math.sin(t * 16); return {
      hips: { y: -0.04 }, spine: { x: 14 + b * 4, y: -10 }, head: { x: -10 + b * 6, y: 10 },
      armR: R(78, 34, 6, 6 + b * 6), armL: R(28, 36, 100, -40), legL: { out: 9, knee: 14 }, legR: { out: 9, knee: 14 } }; } },
  holdFan: { face: 'tired', frame: (t) => ({ spine: { x: -8 }, head: { x: -18, z: 8 },
      armR: R(56, 48, 86, -12 + Math.sin(t * 24) * 28), armL: hipHand, legL: { out: 8 }, legR: { out: 8 } }) },
  holdLadle: { face: 'sad', frame: (t) => ({ spine: { x: 14 }, head: { x: 14, z: -8 },
      armR: R(46, 56, 42 + Math.sin(t * 4) * 6, 12), armL: R(18, 12, 22), legL: { out: 6, knee: 8 }, legR: { out: 6, knee: 8 } }) },
  sipDisgust: { face: 'neutral', frame: (t, lt) => {
      if (lt < 0.55) return { spine: { x: 6 }, head: { x: 8 }, armR: R(44, 62, 108, -28), armL: hang, legL: { out: 5 }, legR: { out: 5 } };
      return { spine: { x: -18 }, head: { x: -16, z: 14 }, armR: R(56, 48, 22, 34), armL: R(52, 30, 40, 38), legL: { fwd: 14, knee: 14 }, legR: { fwd: -10, knee: 10 } };
    } },
  scoopServe: { face: 'laugh', frame: (t) => { const j = Math.max(0, Math.sin(t * 6.5)); return {
      root: { y: j * 0.14 }, spine: { x: -6, y: Math.sin(t * 3.5) * 6 }, head: { x: -8, z: Math.sin(t * 4) * 5 },
      armR: R(84 + j * 8, 42, 28, 24), armL: R(64, 34, 48, -16), legL: { out: 10 }, legR: { out: 10 } }; } },
  queueEager: { face: 'excited', frame: (t) => { const b = Math.max(0, Math.sin(t * 5.5)); return {
      root: { y: b * 0.08 }, spine: { x: 6, y: Math.sin(t * 2) * 5 }, head: { x: -6 },
      armR: R(68, 46, 26, 10), armL: R(22, 16, 20), legL: { out: 6 }, legR: { out: 6 } }; } },
});

export { POSES };
