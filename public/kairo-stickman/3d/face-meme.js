// "Meme panda" style face for Gấu Kairo — a hand-drawn, grayscale, photo-ish caricature
// (soft shading, squinty creased eyes, deep smile folds, full rows of teeth, "///" blush).
// Original drawing; no real person's face is used.
import { FW, FH, fx, fy } from './kairo3d.js';

const D2R = Math.PI / 180;
const INK = '#1d1d1d', SKIN = '#ececec';

export const MEME_EXPRESSIONS = {
  neutral:    { label: 'Bình thường',     eyes: 'normal',  brows: [0, 0],     mouth: 'flat',      folds: 0.3 },
  smile:      { label: 'Mỉm cười',        eyes: 'squintSoft', brows: [-6, -6], mouth: 'smallSmile', folds: 0.6, blush: true, crow: true },
  happy:      { label: 'Cười tươi',       eyes: 'squint',  brows: [-8, -8],   raise: [3, 3],  mouth: 'grin', folds: 1, blush: true, crow: true, cheeks: true },
  laugh:      { label: 'Cười sặc (meme)',  eyes: 'squint',  brows: [-16, -16], raise: [6, 6],  mouth: 'laugh', folds: 1, blush: true, crow: true, cheeks: true, tears: true, forehead: true },
  smug:       { label: 'Đắc ý (meme)',     eyes: 'smug',    brows: [-12, 12],  raise: [10, 0], mouth: 'smug', folds: 0.75, crow: true, cheeks: true },
  deadpan:    { label: 'Tỉnh bơ (meme)',   eyes: 'side',    brows: [4, 4],     mouth: 'flatLong', folds: 0.25 },
  sideEye:    { label: 'Liếc mắt',        eyes: 'side',    brows: [8, 4],     mouth: 'flat',      folds: 0.4 },
  excited:    { label: 'Hào hứng',        eyes: 'wide',    brows: [-14, -14], raise: [8, 8],  mouth: 'grin', folds: 1, cheeks: true, forehead: true },
  confused:   { label: 'Bối rối',         eyes: 'normal',  brows: [18, -16],  raise: [0, 8],  mouth: 'pout', folds: 0.4, sweat: true },
  thinking:   { label: 'Suy nghĩ',        eyes: 'up',      brows: [-6, 12],   raise: [6, 0],  mouth: 'side', folds: 0.4 },
  tired:      { label: 'Mệt mỏi',         eyes: 'dead',    brows: [-10, -10], mouth: 'flat', folds: 0.5, bags: true, gloom: true },
  deadInside: { label: 'Chán đời',        eyes: 'dead',    brows: [0, 0],     mouth: 'flatLong', folds: 0.6, bags: true, gloom: true },
  shocked:    { label: 'Sốc',             eyes: 'wide',    brows: [-22, -22], raise: [14, 14], mouth: 'O', folds: 0.5, sweat: true, forehead: true },
  angry:      { label: 'Tức giận',        eyes: 'angry',   brows: [28, 28],   raise: [-4, -4], mouth: 'gritted', folds: 0.9, vein: true },
  sad:        { label: 'Khóc ròng',       eyes: 'teary',   brows: [-26, -26], raise: [4, 4],  mouth: 'wail', folds: 0.6, tears: true },
  sleepy:     { label: 'Buồn ngủ',        eyes: 'closed',  brows: [-4, -4],   mouth: 'smallO', folds: 0.3 },
  determined: { label: 'Quyết tâm',       eyes: 'angry',   brows: [16, 16],   mouth: 'flatLong', folds: 0.6 },
};

let grain;
function grainPattern(ctx) {
  if (!grain) {
    const c = document.createElement('canvas'); c.width = c.height = 128;
    const g = c.getContext('2d'), img = g.createImageData(128, 128);
    for (let i = 0; i < img.data.length; i += 4) {
      const v = Math.random() * 255;
      img.data[i] = img.data[i + 1] = img.data[i + 2] = v; img.data[i + 3] = 10;
    }
    g.putImageData(img, 0, 0); grain = c;
  }
  return ctx.createPattern(grain, 'repeat');
}

function soft(ctx, blur, fn) { ctx.save(); ctx.filter = `blur(${blur}px)`; fn(); ctx.restore(); }
// symmetric quadratic curve helper: y at x
function qy(x, x0, x1, yEnd, yCtl) { const t = (x - x0) / (x1 - x0); return (1 - t) * (1 - t) * yEnd + 2 * t * (1 - t) * yCtl + t * t * yEnd; }

export function drawMemeFace(ctx, ex, { blink = 0, mouthOpen = 0 } = {}) {
  const cx = fx(0), eyeY = fy(5), dx = 47, noseY = fy(-10), mY = fy(-26);
  ctx.save();
  ctx.fillStyle = '#ffffff'; ctx.fillRect(0, 0, FW, FH);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';

  // --- "pasted photo" face patch: crisp subtle oval so Kairo harmonizes with 3D toon cast
  soft(ctx, 14, () => {
    ctx.fillStyle = 'rgba(0,0,0,0.042)'; ctx.beginPath(); ctx.ellipse(cx, fy(-6), 108, 122, 0, 0, 7); ctx.fill();
    ctx.fillStyle = 'rgba(0,0,0,0.04)'; ctx.beginPath(); ctx.ellipse(cx, fy(-42), 66, 18, 0, 0, 7); ctx.fill();
  });
  if (ex.gloom) soft(ctx, 3, () => {
    ctx.strokeStyle = 'rgba(70,80,110,0.45)'; ctx.lineWidth = 4;
    for (let i = -4; i <= 4; i++) { ctx.beginPath(); ctx.moveTo(cx + i * 16, fy(40)); ctx.lineTo(cx + i * 16, fy(22)); ctx.stroke(); }
  });
  if (ex.forehead) soft(ctx, 1.2, () => {
    ctx.strokeStyle = 'rgba(40,40,40,0.55)'; ctx.lineWidth = 3;
    for (const k of [0, 1, 2]) {
      const y = fy(27 + k * 5);
      ctx.beginPath(); ctx.moveTo(cx - 52 + k * 8, y + 3); ctx.quadraticCurveTo(cx - 20, y - 5, cx, y + 1); ctx.quadraticCurveTo(cx + 22, y + 6, cx + 50 - k * 8, y - 2); ctx.stroke();
    }
  });

  // --- eye sockets + cheek volume
  soft(ctx, 7, () => {
    ctx.fillStyle = 'rgba(0,0,0,0.17)';
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(cx + s * dx, eyeY - 6, 36, 18, 0, 0, 7); ctx.fill(); }
    if (ex.cheeks) {
      ctx.fillStyle = 'rgba(0,0,0,0.13)';
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(cx + s * 62, fy(-20), 26, 16, 0, 0, 7); ctx.fill(); }
      ctx.fillStyle = 'rgba(255,255,255,0.95)';
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(cx + s * 60, fy(-8), 24, 13, 0, 0, 7); ctx.fill(); }
    }
    if (ex.bags) {
      ctx.fillStyle = 'rgba(0,0,0,0.22)';
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(cx + s * dx, eyeY + 18, 26, 10, 0, 0, 7); ctx.fill(); }
    }
  });

  // --- brows: tapered, hairy
  for (const s of [-1, 1]) {
    const i = s < 0 ? 0 : 1;
    const ang = ex.brows[i] * D2R, raise = (ex.raise ? ex.raise[i] : 0);
    const by = eyeY - 36 - raise, xi = cx + s * 16, xo = cx + s * 82, xm = (xi + xo) / 2;
    const half = 33, yi = by + Math.tan(ang) * half, yo = by - Math.tan(ang) * half, ym = (yi + yo) / 2 - 7;
    soft(ctx, 1, () => {
      ctx.fillStyle = '#2a2a2a';
      ctx.beginPath(); ctx.moveTo(xi, yi - 8); ctx.quadraticCurveTo(xm, ym - 9, xo, yo - 1);
      ctx.lineTo(xo, yo + 3); ctx.quadraticCurveTo(xm, ym + 4, xi, yi + 7); ctx.closePath(); ctx.fill();
      ctx.strokeStyle = 'rgba(30,30,30,0.6)'; ctx.lineWidth = 1.5;
      for (let k = 0; k < 9; k++) {
        const t = k / 9, x = xi + (xo - xi) * t, y = yi + (yo - yi) * t - 4 * Math.sin(Math.PI * t);
        ctx.beginPath(); ctx.moveTo(x, y + 6); ctx.lineTo(x + s * 9, y - 7); ctx.stroke();
      }
    });
  }

  // --- eyes
  let eyes = ex.eyes;
  if (blink > 0.5 && !['closed', 'squint', 'squintSoft'].includes(eyes)) eyes = 'closed';
  for (const s of [-1, 1]) drawEye(ctx, eyes, cx + s * dx, eyeY, s, ex);

  // --- nose (bridge shading, nostrils, wings)
  soft(ctx, 3, () => {
    ctx.strokeStyle = 'rgba(0,0,0,0.18)'; ctx.lineWidth = 5;
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(cx + s * 11, eyeY + 6); ctx.quadraticCurveTo(cx + s * 14, noseY - 10, cx + s * 17, noseY - 4); ctx.stroke(); }
    ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.beginPath(); ctx.ellipse(cx, noseY + 8, 26, 8, 0, 0, 7); ctx.fill();
  });
  soft(ctx, 1.2, () => {
    ctx.fillStyle = '#383838';
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(cx + s * 10, noseY + 3, 7, 4, s * 0.35, 0, 7); ctx.fill(); }
    ctx.strokeStyle = '#4a4a4a'; ctx.lineWidth = 3.5;
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(cx + s * 15, noseY, 9, s > 0 ? -0.6 * Math.PI : 0.6 * Math.PI, s > 0 ? 0.55 * Math.PI : 1.45 * Math.PI, s < 0); ctx.stroke(); }
  });
  soft(ctx, 3, () => { ctx.fillStyle = 'rgba(255,255,255,0.9)'; ctx.beginPath(); ctx.ellipse(cx - 2, noseY - 5, 6, 4, 0, 0, 7); ctx.fill(); });

  // --- smile folds (nasolabial)
  let mouth = ex.mouth;
  if (mouthOpen > 0.5) mouth = ['laugh', 'O', 'wail', 'grin'].includes(mouth) ? mouth : 'talk';
  const wide = ['grin', 'laugh', 'smug', 'gritted', 'wail'].includes(mouth);
  const mh = wide ? 60 : 40;
  if (ex.folds > 0) soft(ctx, 2, () => {
    ctx.strokeStyle = `rgba(30,30,30,${0.2 + 0.55 * ex.folds})`; ctx.lineWidth = 3 + 3 * ex.folds;
    for (const s of [-1, 1]) {
      ctx.beginPath(); ctx.moveTo(cx + s * 25, noseY - 2);
      ctx.quadraticCurveTo(cx + s * (mh + 14), noseY + 12, cx + s * (mh + 8), mY + 10 + (wide ? 4 : 0)); ctx.stroke();
    }
  });

  drawMouth(ctx, mouth, cx, mY);

  // --- extras
  if (ex.blush) {
    ctx.strokeStyle = 'rgba(232,96,96,0.85)'; ctx.lineWidth = 4;
    for (const s of [-1, 1]) for (let k = 0; k < 4; k++) {
      const x = cx + s * 72 + (k - 1.5) * 10, y = fy(-12);
      ctx.beginPath(); ctx.moveTo(x - 5, y + 9); ctx.lineTo(x + 5, y - 9); ctx.stroke();
    }
  }
  if (ex.tears) soft(ctx, 1, () => {
    ctx.fillStyle = 'rgba(120,195,245,0.9)';
    for (const s of [-1, 1]) {
      const x = cx + s * (dx + 22);
      ctx.beginPath(); ctx.moveTo(x - 8, eyeY + 4); ctx.quadraticCurveTo(x - 12, fy(-25), x - 4 + s * 4, fy(-48));
      ctx.lineTo(x + 8 + s * 4, fy(-48)); ctx.quadraticCurveTo(x + 10, fy(-25), x + 8, eyeY + 4); ctx.fill();
    }
  });
  if (ex.sweat) {
    const x = cx + 104, y = fy(20);
    ctx.fillStyle = '#9fd6ff'; ctx.strokeStyle = '#3f8fc4'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x, y - 20); ctx.quadraticCurveTo(x + 15, y + 3, x, y + 10); ctx.quadraticCurveTo(x - 15, y + 3, x, y - 20); ctx.fill(); ctx.stroke();
  }
  if (ex.vein) {
    const x = cx + 86, y = fy(28);
    ctx.strokeStyle = '#E4442E'; ctx.lineWidth = 7;
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
      ctx.beginPath(); ctx.moveTo(x + a * 6, y + b * 19); ctx.quadraticCurveTo(x + a * 6, y + b * 6, x + a * 19, y + b * 6); ctx.stroke();
    }
  }

  // --- film grain over the face only (the "low-res meme" feel)
  ctx.save();
  ctx.beginPath(); ctx.ellipse(cx, fy(-6), 120, 136, 0, 0, 7); ctx.clip();
  ctx.fillStyle = grainPattern(ctx); ctx.fillRect(cx - 130, fy(-6) - 140, 260, 280);
  ctx.restore();
  ctx.restore();
}

function almond(ctx, ex0, ey, w, up, down) {
  ctx.beginPath(); ctx.moveTo(ex0 - w, ey); ctx.quadraticCurveTo(ex0, ey - up, ex0 + w, ey); ctx.quadraticCurveTo(ex0, ey + down, ex0 - w, ey); ctx.closePath();
}
function iris(ctx, x, y, r) {
  ctx.fillStyle = '#4a4a4a'; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
  ctx.fillStyle = '#111'; ctx.beginPath(); ctx.arc(x, y, r * 0.45, 0, 7); ctx.fill();
  ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.arc(x - r * 0.35, y - r * 0.4, Math.max(2, r * 0.28), 0, 7); ctx.fill();
}
function crowFeet(ctx, x, y, s) {
  ctx.strokeStyle = 'rgba(40,40,40,0.7)'; ctx.lineWidth = 2.5;
  for (const a of [-28, -5, 20]) {
    const r = a * D2R;
    ctx.beginPath(); ctx.moveTo(x + s * 4, y); ctx.lineTo(x + s * (4 + 14 * Math.cos(r)), y + 14 * Math.sin(r)); ctx.stroke();
  }
}

function drawEye(ctx, type, x, y, s, ex) {
  ctx.save();
  ctx.lineCap = 'round';
  const lid = (w = 5) => { ctx.strokeStyle = INK; ctx.lineWidth = w; };
  switch (type) {
    case 'squint':
    case 'squintSoft': {
      const k = type === 'squint' ? 1 : 0.7;
      soft(ctx, 0.8, () => {
        lid(7 * k + 1);
        ctx.beginPath(); ctx.moveTo(x - 27, y + 6); ctx.quadraticCurveTo(x, y - 16 * k, x + 27, y + 6); ctx.stroke();
        ctx.strokeStyle = 'rgba(40,40,40,0.55)'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(x - 22, y + 14); ctx.quadraticCurveTo(x, y + 24, x + 22, y + 14); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x - 20, y - 14 * k - 4); ctx.quadraticCurveTo(x, y - 24 * k - 4, x + 20, y - 14 * k - 4); ctx.stroke();
      });
      if (ex.crow) crowFeet(ctx, x + s * 28, y + 4, s);
      break;
    }
    case 'closed':
      soft(ctx, 0.8, () => {
        lid(6); ctx.beginPath(); ctx.moveTo(x - 26, y - 2); ctx.quadraticCurveTo(x, y + 11, x + 26, y - 2); ctx.stroke();
        ctx.lineWidth = 2.5;
        for (const t of [-14, 0, 14]) { ctx.beginPath(); ctx.moveTo(x + t, y + 6); ctx.lineTo(x + t * 1.2, y + 13); ctx.stroke(); }
      });
      break;
    case 'wide':
      ctx.fillStyle = '#fff'; ctx.beginPath(); ctx.ellipse(x, y - 2, 25, 20, 0, 0, 7); ctx.fill();
      iris(ctx, x, y - 1, 7);
      soft(ctx, 0.8, () => { lid(4); ctx.beginPath(); ctx.ellipse(x, y - 2, 25, 20, 0, 0, 7); ctx.stroke();
        ctx.strokeStyle = 'rgba(40,40,40,0.5)'; ctx.lineWidth = 2.5; ctx.beginPath(); ctx.arc(x, y + 6, 30, 1.2 * Math.PI, 1.8 * Math.PI); ctx.stroke(); });
      break;
    default: {
      // almond-shaped eye with lids; variants cover part of it
      ctx.save(); almond(ctx, x, y, 28, 20, 13); ctx.fillStyle = '#fff'; ctx.fill(); ctx.clip();
      let ix = 0, iy = 2, r = 12;
      if (type === 'up') { ix = 3; iy = -7; }
      if (type === 'side') { ix = 13; iy = 3; r = 11; }
      if (type === 'smug') { ix = 8; iy = 4; r = 11; }
      if (type === 'dead') { iy = 4; r = 8; }
      if (type === 'angry') { ix = -s * 2; r = 9; }
      if (type === 'teary') { r = 13; }
      iris(ctx, x + ix, y + iy, r);
      if (type === 'teary') { ctx.fillStyle = 'rgba(255,255,255,0.85)'; ctx.beginPath(); ctx.arc(x + 4, y + 7, 4, 0, 7); ctx.fill(); }
      // heavy lids
      ctx.fillStyle = SKIN;
      if (type === 'smug' || type === 'side') ctx.fillRect(x - 30, y - 22, 60, 19);
      if (type === 'dead') ctx.fillRect(x - 30, y - 22, 60, 20);
      if (type === 'angry') { ctx.beginPath(); ctx.moveTo(x - s * 30, y + 3); ctx.lineTo(x + s * 30, y - 9); ctx.lineTo(x + s * 30, y - 30); ctx.lineTo(x - s * 30, y - 30); ctx.fill(); }
      ctx.restore();
      soft(ctx, 0.8, () => {
        lid(5);
        if (type === 'smug' || type === 'side') { ctx.beginPath(); ctx.moveTo(x - 29, y - 1); ctx.quadraticCurveTo(x, y - 6, x + 29, y - 2); ctx.stroke(); }
        else if (type === 'dead') { ctx.beginPath(); ctx.moveTo(x - 29, y + 1); ctx.lineTo(x + 29, y - 1); ctx.stroke(); }
        else if (type === 'angry') { ctx.lineWidth = 6; ctx.beginPath(); ctx.moveTo(x - s * 29, y + 3); ctx.lineTo(x + s * 29, y - 9); ctx.stroke(); }
        else { ctx.beginPath(); ctx.moveTo(x - 29, y + 1); ctx.quadraticCurveTo(x, y - 21, x + 29, y - 1); ctx.stroke(); }
        ctx.strokeStyle = 'rgba(40,40,40,0.5)'; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(x - 22, y + 9); ctx.quadraticCurveTo(x, y + 15, x + 22, y + 8); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x - 22, y - 22); ctx.quadraticCurveTo(x, y - 30, x + 24, y - 19); ctx.stroke();
      });
      if ((type === 'smug') && ex.crow) crowFeet(ctx, x + s * 28, y + 2, s);
    }
  }
  ctx.restore();
}

function teethRow(ctx, x0, x1, yEnd, yCtl, h, step = 14) {
  // white band under a symmetric curve + gaps between teeth
  ctx.fillStyle = '#f8f8f8';
  ctx.beginPath(); ctx.moveTo(x0, yEnd); ctx.quadraticCurveTo((x0 + x1) / 2, yCtl, x1, yEnd);
  ctx.lineTo(x1, yEnd + h); ctx.quadraticCurveTo((x0 + x1) / 2, yCtl + h, x0, yEnd + h); ctx.closePath(); ctx.fill();
  ctx.strokeStyle = 'rgba(60,60,60,0.55)'; ctx.lineWidth = 2;
  for (let x = (x0 + x1) / 2 - Math.floor(((x1 - x0) / 2) / step) * step; x <= x1; x += step) {
    const y = qy(x, x0, x1, yEnd, yCtl);
    ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, y + h * 0.9); ctx.stroke();
  }
}

function drawMouth(ctx, type, cx, mY) {
  ctx.save();
  const dark = '#2a2a2a';
  const open = (W, yTop, ctlTop, ctlBot, upperTeeth, lowerTeeth, tongue) => {
    const x0 = cx - W / 2, x1 = cx + W / 2;
    ctx.beginPath(); ctx.moveTo(x0, yTop); ctx.quadraticCurveTo(cx, ctlTop, x1, yTop); ctx.quadraticCurveTo(cx, ctlBot, x0, yTop); ctx.closePath();
    ctx.fillStyle = dark; ctx.fill();
    ctx.save(); ctx.clip();
    if (tongue) { ctx.fillStyle = '#6a6a6a'; ctx.beginPath(); ctx.ellipse(cx, (yTop + ctlBot) / 2 + (ctlBot - yTop) * 0.22, W * 0.26, (ctlBot - yTop) * 0.16, 0, 0, 7); ctx.fill(); }
    if (upperTeeth) teethRow(ctx, x0 - 4, x1 + 4, yTop - 2, ctlTop - 2, upperTeeth);
    if (lowerTeeth) {
      const yb = (yTop + ctlBot) / 2 + (ctlBot - yTop) * 0.02;
      ctx.fillStyle = '#d4d4d4'; ctx.beginPath(); ctx.ellipse(cx, yb + lowerTeeth * 0.9, W * 0.36, lowerTeeth, 0, Math.PI, 2 * Math.PI); ctx.fill();
    }
    ctx.restore();
    soft(ctx, 0.8, () => {
      ctx.strokeStyle = INK; ctx.lineWidth = 4;
      ctx.beginPath(); ctx.moveTo(x0, yTop); ctx.quadraticCurveTo(cx, ctlTop, x1, yTop); ctx.quadraticCurveTo(cx, ctlBot, x0, yTop); ctx.stroke();
      // corner creases + lower lip shadow
      ctx.strokeStyle = 'rgba(40,40,40,0.6)'; ctx.lineWidth = 3;
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.arc(cx + s * (W / 2 + 4), yTop - 2, 7, s > 0 ? -0.5 * Math.PI : 0.5 * Math.PI, s > 0 ? 0.5 * Math.PI : 1.5 * Math.PI, s < 0); ctx.stroke(); }
    });
    soft(ctx, 4, () => { ctx.fillStyle = 'rgba(0,0,0,0.13)'; ctx.beginPath(); ctx.ellipse(cx, (yTop + ctlBot) / 2 + (ctlBot - yTop) * 0.42 + 8, W * 0.32, 7, 0, 0, 7); ctx.fill(); });
  };
  const line = (pts, w = 5) => soft(ctx, 0.8, () => {
    ctx.strokeStyle = INK; ctx.lineWidth = w; ctx.beginPath(); ctx.moveTo(...pts[0]);
    if (pts.length === 3) ctx.quadraticCurveTo(...pts[1], ...pts[2]); else ctx.lineTo(...pts[1]);
    ctx.stroke();
  });
  const lowerLip = (W) => soft(ctx, 3, () => { ctx.fillStyle = 'rgba(0,0,0,0.12)'; ctx.beginPath(); ctx.ellipse(cx, mY + 12, W * 0.35, 6, 0, 0, 7); ctx.fill(); });

  switch (type) {
    case 'grin': open(120, mY - 8, mY + 4, mY + 58, 18, 0, false); break;
    case 'laugh': open(136, mY - 14, mY - 4, mY + 96, 20, 12, true); break;
    case 'talk': open(62, mY - 2, mY - 6, mY + 38, 10, 0, true); break;
    case 'O': open(50, mY + 4, mY - 30, mY + 52, 8, 0, false); break;
    case 'wail': {
      const W = 104, x0 = cx - W / 2, x1 = cx + W / 2, yT = mY + 10;
      ctx.beginPath(); ctx.moveTo(x0, yT); ctx.quadraticCurveTo(cx, mY - 30, x1, yT); ctx.quadraticCurveTo(cx, mY + 34, x0, yT); ctx.closePath();
      ctx.fillStyle = dark; ctx.fill(); ctx.save(); ctx.clip();
      ctx.fillStyle = '#f0f0f0'; ctx.beginPath(); ctx.ellipse(cx, mY + 24, W * 0.42, 10, 0, Math.PI, 2 * Math.PI); ctx.fill(); ctx.restore();
      soft(ctx, 0.8, () => { ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.beginPath(); ctx.moveTo(x0, yT); ctx.quadraticCurveTo(cx, mY - 30, x1, yT); ctx.quadraticCurveTo(cx, mY + 34, x0, yT); ctx.stroke(); });
      break;
    }
    case 'smug': {
      // closed, lopsided grin with a sliver of teeth and deep dimples
      const x0 = cx - 60, x1 = cx + 66;
      ctx.beginPath(); ctx.moveTo(x0, mY - 4); ctx.quadraticCurveTo(cx, mY + 6, x1, mY - 18); ctx.quadraticCurveTo(cx + 6, mY + 22, x0, mY - 4); ctx.closePath();
      ctx.fillStyle = dark; ctx.fill(); ctx.save(); ctx.clip();
      ctx.fillStyle = '#f6f6f6'; ctx.beginPath(); ctx.moveTo(x0, mY - 6); ctx.quadraticCurveTo(cx, mY + 4, x1, mY - 20);
      ctx.lineTo(x1, mY - 12); ctx.quadraticCurveTo(cx, mY + 12, x0, mY + 2); ctx.fill(); ctx.restore();
      soft(ctx, 0.8, () => {
        ctx.strokeStyle = INK; ctx.lineWidth = 4.5;
        ctx.beginPath(); ctx.moveTo(x0, mY - 4); ctx.quadraticCurveTo(cx, mY + 6, x1, mY - 18); ctx.quadraticCurveTo(cx + 6, mY + 22, x0, mY - 4); ctx.stroke();
        ctx.strokeStyle = 'rgba(40,40,40,0.65)'; ctx.lineWidth = 3.5;
        ctx.beginPath(); ctx.arc(x0 - 6, mY - 6, 9, 0.5 * Math.PI, 1.4 * Math.PI); ctx.stroke();
        ctx.beginPath(); ctx.arc(x1 + 6, mY - 20, 10, -0.6 * Math.PI, 0.5 * Math.PI); ctx.stroke();
      });
      lowerLip(110);
      break;
    }
    case 'gritted': {
      const x0 = cx - 58, y0 = mY - 14, w = 116, h = 30;
      ctx.fillStyle = '#f6f6f6'; ctx.beginPath(); ctx.roundRect(x0, y0, w, h, 10); ctx.fill();
      ctx.strokeStyle = 'rgba(60,60,60,0.6)'; ctx.lineWidth = 2;
      ctx.beginPath(); ctx.moveTo(x0 + 4, y0 + h / 2); ctx.lineTo(x0 + w - 4, y0 + h / 2);
      for (let x = x0 + 14; x < x0 + w; x += 14) { ctx.moveTo(x, y0 + 2); ctx.lineTo(x, y0 + h - 2); }
      ctx.stroke();
      soft(ctx, 0.8, () => { ctx.strokeStyle = INK; ctx.lineWidth = 4; ctx.beginPath(); ctx.roundRect(x0, y0, w, h, 10); ctx.stroke(); });
      soft(ctx, 2, () => { ctx.strokeStyle = 'rgba(30,30,30,0.5)'; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(x0 + 6, y0 - 8); ctx.quadraticCurveTo(cx, y0 - 16, x0 + w - 6, y0 - 8); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(x0 + 10, y0 + h + 9); ctx.quadraticCurveTo(cx, y0 + h + 16, x0 + w - 10, y0 + h + 9); ctx.stroke(); });
      break;
    }
    case 'smallSmile': line([[cx - 36, mY - 2], [cx, mY + 16], [cx + 36, mY - 2]]); lowerLip(70); break;
    case 'pout': line([[cx - 26, mY + 6], [cx, mY - 6], [cx + 26, mY + 6]]); lowerLip(50); break;
    case 'side': line([[cx - 10, mY + 6], [cx + 34, mY - 4]]); lowerLip(50); break;
    case 'smallO': open(20, mY, mY - 12, mY + 14, 0, 0, false); break;
    case 'flatLong': line([[cx - 40, mY], [cx + 40, mY]]); lowerLip(80); break;
    default: line([[cx - 26, mY], [cx, mY + 2], [cx + 26, mY]]); lowerLip(54);
  }
  ctx.restore();
}
