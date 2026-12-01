// Kairo Spark — 3D mascot ("Sticky-Note Exec") for three.js
// Usage: import { createKairo } from './kairo3d.js';
//   const kairo = createKairo({ torso: 'stick' | 'shirt' });
//   scene.add(kairo.root); kairo.setPose('idea'); kairo.setExpression('excited');
//   each frame: kairo.update(dtSeconds)
// Units: head diameter = 1.0. Feet touch y = 0. Character faces +Z.
import * as THREE from 'three';

export const KAIRO_SPEC = {
  headRadius: 0.5,
  neck: 0.06,
  torso: 0.78,
  upperArm: 0.42,
  foreArm: 0.40,
  thigh: 0.58,
  shin: 0.58,
  ankle: 0.06,
  limbRadius: 0.034,
  legRadius: 0.038,
  handRadius: 0.058,
  get height() {
    return this.ankle + this.thigh + this.shin + this.torso + this.neck + this.headRadius * 2;
  },
  colors: {
    head: '#FFFFFF',
    ink: '#151515',
    tie: '#E4442E',
    tieDark: '#B8321F',
    note: '#FFE600',
    shirtWhite: '#F2F5F9',
    shirtBlue: '#CFE0F2',
    suit: '#3A4150',
  },
};

const S = KAIRO_SPEC;
const D2R = Math.PI / 180;

// ---------- materials ----------
let _gradient;
function toonGradient() {
  if (_gradient) return _gradient;
  const data = new Uint8Array([120, 120, 120, 255, 200, 200, 200, 255, 255, 255, 255, 255]);
  _gradient = new THREE.DataTexture(data, 3, 1, THREE.RGBAFormat);
  _gradient.minFilter = _gradient.magFilter = THREE.NearestFilter;
  _gradient.needsUpdate = true;
  return _gradient;
}
export function toon(color, extra = {}) {
  return new THREE.MeshToonMaterial({ color, gradientMap: toonGradient(), ...extra });
}
const _outlineCache = new Map();
export function outlineMaterial(width, color = S.colors.ink) {
  const key = width + color;
  if (_outlineCache.has(key)) return _outlineCache.get(key);
  const m = new THREE.MeshBasicMaterial({ color, side: THREE.BackSide });
  m.onBeforeCompile = (sh) => {
    sh.vertexShader = sh.vertexShader.replace(
      '#include <begin_vertex>',
      `vec3 transformed = position + normal * ${width.toFixed(4)};`
    );
  };
  m.customProgramCacheKey = () => 'outline' + width;
  _outlineCache.set(key, m);
  return m;
}
export function withOutline(mesh, width = 0.018) {
  const o = new THREE.Mesh(mesh.geometry, outlineMaterial(width));
  o.userData.outline = true;
  o.castShadow = false;
  mesh.add(o);
  mesh.castShadow = true;
  return mesh;
}

// ---------- face (drawn on an equirectangular canvas mapped onto the head sphere) ----------
export const FW = 1024, FH = 512, PX = FW / 360; // px per degree
export const fx = (lon) => FW * 0.25 + lon * PX; // u = 0.25 is the +Z (front) of a THREE.SphereGeometry
export const fy = (lat) => FH * 0.5 - lat * PX;

export const EXPRESSIONS = {
  neutral:    { label: 'Bình thường',   eyes: 'dot',    brows: [0, 0],     mouth: 'flat' },
  smile:      { label: 'Mỉm cười',      eyes: 'dot',    brows: [-4, -4],   mouth: 'smile' },
  happy:      { label: 'Vui (cười to)',  eyes: 'happy',  brows: [-8, -8],   mouth: 'open' },
  excited:    { label: 'Hào hứng',      eyes: 'wide',   brows: [-14, -14], mouth: 'open' },
  confused:   { label: 'Bối rối',       eyes: 'dot',    brows: [14, -12],  mouth: 'wavy' },
  thinking:   { label: 'Suy nghĩ',      eyes: 'up',     brows: [-6, 10],   mouth: 'side' },
  tired:      { label: 'Mệt mỏi',       eyes: 'tired',  brows: [-10, -10], mouth: 'frownOpen', bags: true },
  shocked:    { label: 'Sốc',           eyes: 'wide',   brows: [-18, -18], mouth: 'o' },
  smug:       { label: 'Đắc ý',         eyes: 'lidded', brows: [8, -10],   mouth: 'smirk' },
  angry:      { label: 'Tức giận',      eyes: 'dot',    brows: [22, 22],   mouth: 'teeth' },
  sad:        { label: 'Buồn',          eyes: 'dot',    brows: [-20, -20], mouth: 'frown' },
  sleepy:     { label: 'Buồn ngủ',      eyes: 'closed', brows: [-4, -4],   mouth: 'smallO' },
  determined: { label: 'Quyết tâm',     eyes: 'dot',    brows: [16, 16],   mouth: 'flatWide' },
  deadpan:    { label: 'Tỉnh bơ',       eyes: 'lidded', brows: [2, 2],     mouth: 'flat' },
  disgust:    { label: 'Gớm ghiếc',     eyes: 'closed', brows: [20, 20],   mouth: 'wavy' },
};

function drawFace(ctx, ex, { blink = 0, mouthOpen = 0 } = {}) {
  ctx.fillStyle = S.colors.head;
  ctx.fillRect(0, 0, FW, FH);
  ctx.strokeStyle = ctx.fillStyle = S.colors.ink;
  ctx.lineCap = 'round';
  ctx.lineJoin = 'round';

  const eyeLon = 14, eyeLat = -2;
  const eyes = blink > 0.5 && ex.eyes !== 'closed' && ex.eyes !== 'happy' ? 'closed' : ex.eyes;
  for (const side of [-1, 1]) {
    const x = fx(side * eyeLon), y = fy(eyeLat);
    ctx.lineWidth = 7;
    switch (eyes) {
      case 'wide':
        ctx.fillStyle = '#fff';
        ctx.beginPath(); ctx.ellipse(x, y, 17, 20, 0, 0, 7); ctx.fill(); ctx.stroke();
        ctx.fillStyle = S.colors.ink;
        ctx.beginPath(); ctx.ellipse(x, y + 2, 7, 8, 0, 0, 7); ctx.fill();
        break;
      case 'up':
        ctx.fillStyle = '#fff';
        ctx.beginPath(); ctx.ellipse(x, y, 15, 17, 0, 0, 7); ctx.fill(); ctx.stroke();
        ctx.fillStyle = S.colors.ink;
        ctx.beginPath(); ctx.ellipse(x + 4, y - 7, 6, 7, 0, 0, 7); ctx.fill();
        break;
      case 'closed':
        ctx.beginPath(); ctx.arc(x, y - 4, 12, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke();
        break;
      case 'happy':
        ctx.beginPath(); ctx.arc(x, y + 6, 12, 1.15 * Math.PI, 1.85 * Math.PI); ctx.stroke();
        break;
      case 'tired':
      case 'lidded': {
        ctx.fillStyle = '#fff';
        ctx.beginPath(); ctx.ellipse(x, y, 14, 15, 0, 0, 7); ctx.fill(); ctx.stroke();
        ctx.fillStyle = S.colors.ink;
        ctx.beginPath(); ctx.ellipse(x, y + 5, 6, 6, 0, 0, 7); ctx.fill();
        // heavy eyelid
        ctx.fillStyle = eyes === 'tired' ? '#D9D9D9' : '#FFFFFF';
        ctx.beginPath(); ctx.ellipse(x, y, 14, 15, 0, Math.PI, 2 * Math.PI); ctx.fill();
        ctx.beginPath(); ctx.moveTo(x - 15, y + 1); ctx.lineTo(x + 15, y + 1); ctx.stroke();
        ctx.fillStyle = S.colors.ink;
        break;
      }
      default: // dot
        ctx.beginPath(); ctx.ellipse(x, y, 8, 11, 0, 0, 7); ctx.fill();
    }
    if (ex.bags) {
      ctx.lineWidth = 4; ctx.strokeStyle = '#8A8A8A';
      ctx.beginPath(); ctx.arc(x, y + 8, 14, 0.2 * Math.PI, 0.8 * Math.PI); ctx.stroke();
      ctx.strokeStyle = S.colors.ink;
    }
    // brows: angle > 0 = inner end down (angry), < 0 = inner end up (worried/surprised)
    const ang = ex.brows[side < 0 ? 0 : 1] * D2R;
    const bx = x, by = fy(eyeLat + 9) - (eyes === 'wide' ? 10 : 0);
    const half = 16;
    const inner = -side; // inner end points to the face centre
    ctx.lineWidth = 8;
    ctx.beginPath();
    const dy = Math.tan(ang) * half;
    ctx.moveTo(bx - inner * half, by - dy);
    ctx.lineTo(bx + inner * half, by + dy);
    ctx.stroke();
  }

  // mouth
  const mx = fx(0), my = fy(-20);
  ctx.lineWidth = 7;
  let mouth = ex.mouth;
  if (mouthOpen > 0.5) mouth = mouth === 'o' || mouth === 'smallO' ? 'o' : 'talk';
  ctx.beginPath();
  switch (mouth) {
    case 'smile': ctx.arc(mx, my - 18, 24, 0.22 * Math.PI, 0.78 * Math.PI); ctx.stroke(); break;
    case 'open':
      ctx.moveTo(mx - 26, my - 6); ctx.quadraticCurveTo(mx, my - 4, mx + 26, my - 6);
      ctx.quadraticCurveTo(mx + 20, my + 26, mx, my + 26); ctx.quadraticCurveTo(mx - 20, my + 26, mx - 26, my - 6);
      ctx.fill();
      ctx.fillStyle = '#E86A6A';
      ctx.beginPath(); ctx.ellipse(mx, my + 17, 11, 6, 0, 0, 7); ctx.fill();
      ctx.fillStyle = S.colors.ink;
      break;
    case 'talk':
      ctx.ellipse(mx, my + 2, 16, 13, 0, 0, 7); ctx.fill();
      ctx.fillStyle = '#E86A6A'; ctx.beginPath(); ctx.ellipse(mx, my + 8, 8, 4, 0, 0, 7); ctx.fill();
      ctx.fillStyle = S.colors.ink;
      break;
    case 'o': ctx.ellipse(mx, my + 4, 11, 15, 0, 0, 7); ctx.fill(); break;
    case 'smallO': ctx.ellipse(mx, my, 7, 8, 0, 0, 7); ctx.fill(); break;
    case 'frown': ctx.arc(mx, my + 18, 20, 1.2 * Math.PI, 1.8 * Math.PI); ctx.stroke(); break;
    case 'frownOpen':
      ctx.moveTo(mx - 16, my + 8); ctx.quadraticCurveTo(mx, my - 12, mx + 16, my + 8); ctx.closePath(); ctx.fill(); break;
    case 'wavy':
      ctx.moveTo(mx - 22, my); ctx.bezierCurveTo(mx - 10, my - 10, mx - 4, my + 10, mx + 6, my);
      ctx.quadraticCurveTo(mx + 14, my - 7, mx + 22, my + 2); ctx.stroke(); break;
    case 'side': ctx.moveTo(mx - 6, my + 2); ctx.lineTo(mx + 18, my - 3); ctx.stroke(); break;
    case 'smirk': ctx.moveTo(mx - 18, my + 2); ctx.quadraticCurveTo(mx + 8, my + 6, mx + 22, my - 8); ctx.stroke(); break;
    case 'teeth':
      ctx.fillStyle = '#fff';
      ctx.rect(mx - 24, my - 9, 48, 18); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(mx - 24, my); ctx.lineTo(mx + 24, my);
      for (const t of [-12, 0, 12]) { ctx.moveTo(mx + t, my - 9); ctx.lineTo(mx + t, my + 9); }
      ctx.lineWidth = 4; ctx.stroke(); ctx.fillStyle = S.colors.ink; break;
    case 'flatWide': ctx.moveTo(mx - 22, my); ctx.lineTo(mx + 22, my); ctx.stroke(); break;
    default: ctx.moveTo(mx - 14, my); ctx.lineTo(mx + 14, my); ctx.stroke();
  }
}

// ---------- sticky note ----------
export const NOTE_SYMBOLS = ['?', '!', '?!', 'zzz', 'X', ''];
export function drawNote(ctx, sym) {
  const W = 256;
  ctx.clearRect(0, 0, W, W);
  ctx.fillStyle = S.colors.note;
  ctx.fillRect(10, 10, W - 20, W - 20);
  const g = ctx.createLinearGradient(0, W * 0.7, 0, W);
  g.addColorStop(0, 'rgba(0,0,0,0)'); g.addColorStop(1, 'rgba(160,120,0,0.18)');
  ctx.fillStyle = g; ctx.fillRect(10, 10, W - 20, W - 20);
  ctx.strokeStyle = S.colors.ink; ctx.lineWidth = 12; ctx.lineJoin = 'round';
  ctx.strokeRect(10, 10, W - 20, W - 20);
  if (!sym) return;
  ctx.fillStyle = S.colors.ink;
  ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
  const size = sym.length >= 3 ? 92 : sym.length === 2 ? 130 : 170;
  ctx.font = `900 ${size}px "Arial Rounded MT Bold", "Arial Black", Arial, sans-serif`;
  ctx.fillText(sym, W / 2, W / 2 + 8);
}

export function makeNoteMesh(R) {
  const size = 0.24, seg = 12;
  const geo = new THREE.PlaneGeometry(size, size, seg, seg);
  const pos = geo.attributes.position;
  const Rn = R + 0.006;
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i);
    let z = Math.sqrt(Math.max(Rn * Rn - x * x - y * y, 0)) - Rn;
    // tiny paper curl on the bottom-right corner
    const cx = Math.max(0, (x / size + 0.5 - 0.65) / 0.35), cy = Math.max(0, (0.35 - (y / size + 0.5)) / 0.35);
    z += 0.02 * Math.pow(Math.min(cx, cy), 2);
    pos.setZ(i, z);
  }
  geo.computeVertexNormals();
  const canvas = document.createElement('canvas');
  canvas.width = canvas.height = 256;
  const tex = new THREE.CanvasTexture(canvas);
  tex.colorSpace = THREE.SRGBColorSpace;
  tex.anisotropy = 4;
  const mesh = new THREE.Mesh(geo, toon('#ffffff', { map: tex, side: THREE.DoubleSide, transparent: true }));
  mesh.castShadow = true;
  return { mesh, canvas, tex };
}

// ---------- tie ----------
export function makeTie() {
  const g = new THREE.Group();
  const knotShape = new THREE.Shape();
  knotShape.moveTo(-0.042, 0); knotShape.lineTo(0.042, 0); knotShape.lineTo(0.028, -0.065); knotShape.lineTo(-0.028, -0.065); knotShape.closePath();
  const knot = new THREE.Mesh(
    new THREE.ExtrudeGeometry(knotShape, { depth: 0.035, bevelEnabled: true, bevelSize: 0.006, bevelThickness: 0.006, bevelSegments: 2 }),
    toon(S.colors.tieDark)
  );
  knot.position.z = -0.012;
  g.add(withOutline(knot, 0.009));
  const blade = new THREE.Shape();
  blade.moveTo(-0.03, -0.055); blade.lineTo(0.03, -0.055); blade.lineTo(0.068, -0.37); blade.lineTo(0, -0.45); blade.lineTo(-0.068, -0.37); blade.closePath();
  const bladeMesh = new THREE.Mesh(
    new THREE.ExtrudeGeometry(blade, { depth: 0.016, bevelEnabled: true, bevelSize: 0.005, bevelThickness: 0.005, bevelSegments: 2 }),
    toon(S.colors.tie)
  );
  g.add(withOutline(bladeMesh, 0.009));
  return g;
}

// ---------- body parts ----------
export function limb(len, r, mat) {
  const geo = new THREE.CapsuleGeometry(r, len, 6, 12);
  geo.translate(0, -len / 2, 0);
  const m = new THREE.Mesh(geo, mat);
  m.castShadow = true;
  return m;
}

function makeShirt(color) {
  const pts = [
    [0.0, -0.04], [0.17, -0.03], [0.245, 0.06], [0.27, 0.24], [0.262, 0.44], [0.235, 0.6], [0.18, 0.72], [0.09, 0.79], [0.0, 0.8],
  ].map(([x, y]) => new THREE.Vector2(x, y));
  const geo = new THREE.LatheGeometry(pts, 40);
  geo.scale(1, 1, 0.8);
  geo.computeVertexNormals();
  const shirt = new THREE.Mesh(geo, toon(color));
  withOutline(shirt, 0.016);
  const g = new THREE.Group();
  g.add(shirt);
  // collar wings (mirrored triangles lying on the upper chest)
  const cs = new THREE.Shape();
  cs.moveTo(0, 0); cs.lineTo(0.1, 0.0); cs.lineTo(0.025, -0.095); cs.closePath();
  const cgeo = new THREE.ExtrudeGeometry(cs, { depth: 0.01, bevelEnabled: false });
  for (const side of [-1, 1]) {
    const c = new THREE.Mesh(cgeo, toon(color));
    withOutline(c, 0.006);
    c.position.set(side * 0.012, 0.775, 0.115);
    c.rotation.x = -0.6;
    c.scale.x = side;
    g.add(c);
  }
  // buttons below the tie
  for (const y of [0.07, 0.17, 0.27]) {
    const b = new THREE.Mesh(new THREE.SphereGeometry(0.014, 10, 8), toon('#ffffff'));
    b.position.set(0, y, 0.207);
    g.add(withOutline(b, 0.005));
  }
  return g;
}

// ---------- the character ----------
export function createKairo(opts = {}) {
  return attachController(buildStick(opts));
}

function buildStick(opts = {}) {
  const torsoType = opts.torso || 'stick';
  const shirtColor = opts.shirtColor || S.colors.shirtWhite;
  const ink = toon(S.colors.ink);

  const root = new THREE.Group();
  root.name = 'Kairo';
  const hipY = S.ankle + S.thigh + S.shin;
  const hips = new THREE.Group(); hips.name = 'hips'; hips.position.y = hipY; root.add(hips);
  const spine = new THREE.Group(); spine.name = 'spine'; hips.add(spine);

  const isShirt = torsoType === 'shirt';
  const torsoParts = new THREE.Group(); spine.add(torsoParts);
  if (isShirt) {
    torsoParts.add(makeShirt(shirtColor));
  } else {
    const spineMesh = limb(S.torso, 0.036, ink);
    spineMesh.position.y = S.torso;
    torsoParts.add(spineMesh);
  }

  // tie
  const tie = makeTie();
  if (isShirt) { tie.position.set(0, S.torso - 0.02, 0.15); tie.rotation.x = -0.17; }
  else { tie.position.set(0, S.torso - 0.01, 0.045); }
  tie.name = 'tie';
  spine.add(tie);

  // neck + head (extended cleanly into both torso and head bottom so zero black gap ever shows!)
  const neck = new THREE.Group(); neck.name = 'neck'; neck.position.y = S.torso; spine.add(neck);
  const neckMesh = limb(S.neck + 0.16, 0.044, ink); neckMesh.position.y = S.neck + 0.10; neck.add(neckMesh);
  const head = new THREE.Group(); head.name = 'head'; head.position.y = S.neck; neck.add(head);

  const faceCanvas = document.createElement('canvas');
  faceCanvas.width = FW; faceCanvas.height = FH;
  const faceCtx = faceCanvas.getContext('2d');
  const faceTex = new THREE.CanvasTexture(faceCanvas);
  faceTex.colorSpace = THREE.SRGBColorSpace;
  faceTex.anisotropy = 8;
  const headMesh = new THREE.Mesh(new THREE.SphereGeometry(S.headRadius, 64, 48), toon('#ffffff', { map: faceTex }));
  headMesh.position.y = S.headRadius;
  headMesh.name = 'headMesh';
  withOutline(headMesh, 0.02);
  head.add(headMesh);

  const note = makeNoteMesh(S.headRadius);
  const noteCtx = note.canvas.getContext('2d');
  const lat = 34 * D2R, lon = 5 * D2R;
  const dir = new THREE.Vector3(Math.sin(lon) * Math.cos(lat), Math.sin(lat), Math.cos(lon) * Math.cos(lat));
  note.mesh.position.copy(dir).multiplyScalar(S.headRadius + 0.006);
  note.mesh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), dir);
  note.mesh.rotateZ(-7 * D2R);
  note.mesh.name = 'stickyNote';
  headMesh.add(note.mesh);

  // arms
  const shoulderY = isShirt ? S.torso - 0.17 : S.torso - 0.06;
  const shoulderX = isShirt ? 0.215 : 0.0;
  const joints = {};
  const sockets = { head };
  for (const [name, side] of [['L', 1], ['R', -1]]) {
    const sh = new THREE.Group(); sh.name = 'arm' + name; sh.position.set(side * shoulderX, shoulderY, 0);
    sh.rotation.order = 'ZXY';
    sh.add(limb(S.upperArm, S.limbRadius, ink));
    const el = new THREE.Group(); el.name = 'elbow' + name; el.position.y = -S.upperArm; el.rotation.order = 'ZXY';
    el.add(limb(S.foreArm, S.limbRadius, ink));
    const hand = new THREE.Mesh(new THREE.SphereGeometry(S.handRadius, 16, 12), ink);
    hand.scale.set(1, 1.1, 0.85); hand.position.y = -S.foreArm - 0.02; hand.castShadow = true;
    el.add(hand);
    // True rig hand-socket parented at exact hand sphere center (Rule 1: ZERO floating world-space props!)
    const sock = new THREE.Group(); sock.name = 'handSocket' + name; sock.position.set(0, -S.foreArm - 0.02, 0);
    el.add(sock); sockets['hand' + name] = sock;
    sh.add(el); spine.add(sh);
    joints['arm' + name] = sh; joints['elbow' + name] = el;
  }
  // legs
  const legX = isShirt ? 0.11 : 0.03;
  for (const [name, side] of [['L', 1], ['R', -1]]) {
    const hp = new THREE.Group(); hp.name = 'leg' + name; hp.position.set(side * legX, 0, 0); hp.rotation.order = 'ZXY';
    hp.add(limb(S.thigh, S.legRadius, ink));
    const kn = new THREE.Group(); kn.name = 'knee' + name; kn.position.y = -S.thigh;
    kn.add(limb(S.shin, S.legRadius, ink));
    const an = new THREE.Group(); an.name = 'ankle' + name; an.position.y = -S.shin;
    const foot = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 12), ink);
    foot.scale.set(0.07, 0.042, 0.125); foot.position.set(side * 0.012, -0.03, 0.06); foot.castShadow = true;
    an.add(foot);
    kn.add(an); hp.add(kn); hips.add(hp);
    joints['leg' + name] = hp; joints['knee' + name] = kn; joints['ankle' + name] = an;
  }
  Object.assign(joints, { hips, spine, neck, head });

  return { root, joints, sockets, hips, hipY, faceCtx, faceTex, note, noteCtx, exprSet: EXPRESSIONS, drawFaceFn: drawFace, headMesh, headRadius: S.headRadius, tie };
}

function mergePose(base, ov) {
  if (!ov) return base;
  const merge = (b) => {
    const out = { ...b };
    for (const k in ov) out[k] = typeof ov[k] === 'object' && !Array.isArray(ov[k]) ? { ...(b[k] || {}), ...ov[k] } : ov[k];
    return out;
  };
  if (base.frame) return { ...base, frame: (t, lt) => merge(base.frame(t, lt)) };
  return merge(base);
}

// Shared pose/face controller for every mascot body (stick, shirt, bear...)
export function attachController({ root, joints, sockets = {}, hips, hipY, faceCtx, faceTex, note, noteCtx, exprSet, drawFaceFn, poseOverrides = {}, exprFallback = {}, armRaiseMin = 0, headMesh = null, headRadius = 0.5, tie = null }) {
  const EXPRESSIONS = exprSet;
  const drawFace = drawFaceFn;
  const faceCanvas = faceCtx.canvas;
  // ----- state -----
  let expr = EXPRESSIONS.neutral, exprName = 'neutral';
  let noteSym = '?';
  let pose = POSES.idle, poseName = 'idle';
  let t = 0, blinkTimer = 2 + Math.random() * 2, blink = 0;
  const phase = Math.random() * 6.28;
  let talking = false, mouthOpen = 0, mouthTimer = 0;
  let lastFaceKey = '';
  const curQ = {}; // current quaternions for blending
  for (const k in joints) curQ[k] = joints[k].quaternion.clone();
  let curHipDrop = 0, curRootY = 0;
  // pose transition with overshoot (anticipation/settle) instead of a linear glide
  let poseT0 = 0;
  let trans = null; // { t0, dur, from: {joint: Quaternion}, hip, rootY }
  // additive acting layer: short decaying impulses on top of the pose
  const accents = []; // { t0, dur, spineX, spineZ, headX, headY, headZ, hipsZ, squash, freq }
  let squashNow = 0, squashVel = 0;

  function redrawFace(force) {
    const key = exprName + '|' + (blink > 0.5 ? 1 : 0) + '|' + (mouthOpen > 0.5 ? 1 : 0);
    if (!force && key === lastFaceKey) return;
    lastFaceKey = key;
    drawFace(faceCtx, expr, { blink, mouthOpen });
    faceTex.needsUpdate = true;
  }
  function setExpression(name) {
    if (!EXPRESSIONS[name]) name = exprFallback[name];
    if (!EXPRESSIONS[name]) return;
    expr = EXPRESSIONS[name]; exprName = name; redrawFace(true);
  }
  function setNote(sym) {
    if (root.userData.noNote) sym = null; // side characters never wear the sticky note
    noteSym = sym; drawNote(noteCtx, sym); note.tex.needsUpdate = true; note.mesh.visible = sym !== null;
  }
  function setPose(name, { snap = false, applyFace = true, dur = 0, overshoot } = {}) {
    if (!POSES[name]) return;
    pose = mergePose(POSES[name], poseOverrides[name]); poseName = name; poseT0 = t;
    if (applyFace) {
      if (pose.face) setExpression(pose.face);
      if (pose.note !== undefined) setNote(pose.note);
    }
    talking = !!pose.talk;
    root.userData.prop = pose.prop || null;
    if (snap) { trans = null; applyPose(1); }
    else {
      const from = {}; for (const k in joints) from[k] = curQ[k].clone();
      trans = { t0: t, dur: dur || (pose.frame ? 0.18 : 0.26), from, hip: curHipDrop, rootY: curRootY, overshoot: overshoot ?? 1.2 };
    }
  }
  // accent presets: nod, shake, recoil, slump, bounce, pop (squash/stretch), lean
  const ACCENTS = {
    nod:    { dur: 0.35, headX: 12, freq: 1 },
    shake:  { dur: 0.6, headY: 14, freq: 3 },
    recoil: { dur: 0.5, spineX: -14, headX: -10, squash: -0.08, freq: 0.5 },
    slump:  { dur: 0.6, spineX: 12, headX: 14, squash: 0.08, freq: 0.5 },
    bounce: { dur: 0.45, squash: 0.12, freq: 1.5 },
    pop:    { dur: 0.35, squash: -0.1, headX: -6, freq: 1 },
    lean:   { dur: 0.7, spineX: 10, headX: -6, freq: 0.5 },
    giggle: { dur: 0.9, spineX: 6, headZ: 8, freq: 4 },
  };
  function accent(name, gain = 1) { const a = ACCENTS[name]; if (a) accents.push({ ...a, t0: t, gain }); }

  const e = new THREE.Euler(), q = new THREE.Quaternion();
  function targetFor(p) {
    const out = {};
    const v = (o, k) => (o && o[k]) || 0;
    const sp = p.spine, hd = p.head, hp = p.hips;
    out.hips = q.setFromEuler(e.set(v(hp, 'x') * D2R, v(hp, 'ry') * D2R, v(hp, 'z') * D2R)).clone();
    out.spine = q.setFromEuler(e.set(v(sp, 'x') * D2R, v(sp, 'y') * D2R, v(sp, 'z') * D2R)).clone();
    out.neck = new THREE.Quaternion();
    out.head = q.setFromEuler(e.set(v(hd, 'x') * D2R, v(hd, 'y') * D2R, v(hd, 'z') * D2R)).clone();
    for (const [n, side] of [['L', 1], ['R', -1]]) {
      const a = p['arm' + n] || {};
      out['arm' + n] = q.setFromEuler(e.set(-v(a, 'fwd') * D2R, side * v(a, 'twist') * D2R, side * Math.max(v(a, 'raise'), armRaiseMin) * D2R, 'ZXY')).clone();
      out['elbow' + n] = q.setFromEuler(e.set(-v(a, 'bend') * D2R, side * v(a, 'bendTwist') * D2R, side * v(a, 'out') * D2R, 'ZXY')).clone();
      const l = p['leg' + n] || {};
      out['leg' + n] = q.setFromEuler(e.set(-v(l, 'fwd') * D2R, side * v(l, 'twist') * D2R, side * v(l, 'out') * D2R, 'ZXY')).clone();
      out['knee' + n] = q.setFromEuler(e.set(v(l, 'knee') * D2R, 0, 0)).clone();
      out['ankle' + n] = q.setFromEuler(e.set(v(l, 'ankle') * D2R, 0, 0)).clone();
    }
    out._hipDrop = v(hp, 'y');
    out._rootY = v(p.root, 'y');
    out._rootRy = v(p.root, 'ry');
    return out;
  }

  function addAngles(p) {
    const ad = { spineX: 0, spineZ: 0, headX: 0, headY: 0, headZ: 0, hipsZ: 0 };
    // Subtle grounded micro-life on held poses (<=30% sway so characters hold crisp silhouettes, never floaty)
    const life = root.userData.life ?? 1;
    ad.hipsZ += Math.sin(t * 1.1 + phase) * 0.7 * life; ad.spineZ -= Math.sin(t * 1.1 + phase) * 0.5 * life;
    ad.headZ += Math.sin(t * 0.7 + phase * 2) * 0.8 * life; ad.headY += Math.sin(t * 0.45 + phase) * 1.2 * life;
    // speech: snappy head nods and turns that follow the voice envelope
    const lv = root.userData.talkLevel || 0;
    ad.headX += -lv * 8 + Math.sin(t * 8.2) * lv * 4.5; ad.headY += Math.sin(t * 3.4) * lv * 8; ad.spineX += -lv * 2.5;
    for (let i = accents.length - 1; i >= 0; i--) {
      const a = accents[i], e = (t - a.t0) / a.dur;
      if (e >= 1) { accents.splice(i, 1); continue; }
      const w1 = Math.sin(Math.PI * e) * a.gain;
      const ww = a.freq > 1 ? Math.sin(e * a.freq * Math.PI * 2) * (1 - e) * a.gain : w1;
      for (const k of ['spineX', 'spineZ', 'headX', 'headY', 'headZ', 'hipsZ']) if (a[k]) ad[k] += a[k] * ww;
      if (a.squash) squashVel += a.squash * (a.freq > 1 ? Math.sin(e * a.freq * Math.PI * 2) : w1) * 0.9;
    }
    const sp = p.spine || {}, hd = p.head || {}, hp = p.hips || {};
    return { ...p,
      spine: { ...sp, x: (sp.x || 0) + ad.spineX, z: (sp.z || 0) + ad.spineZ },
      head: { ...hd, x: (hd.x || 0) + ad.headX, y: (hd.y || 0) + ad.headY, z: (hd.z || 0) + ad.headZ },
      hips: { ...hp, z: (hp.z || 0) + ad.hipsZ } };
  }
  function resolvePose() { return addAngles(resolveBase()); }
  function resolveBase() {
    const base = pose.frame ? pose.frame(t + phase * 0.37, t - poseT0) : pose; // phase: crowds never move in sync
    if (!pose.frame) {
      const b = Math.sin(t * 2.2) * 0.45;
      return { ...base, spine: { ...(base.spine || {}), x: ((base.spine && base.spine.x) || 0) + b * 0.35 }, head: { ...(base.head || {}), x: ((base.head && base.head.x) || 0) - b * 0.5 } };
    }
    return base;
  }

  // Anticipation dip (-10% at start) -> snappy rise -> overshoot settle (crisp pose-to-pose feel!)
  const easeOutBack = (x, s) => 1 + (s + 1) * Math.pow(x - 1, 3) + s * Math.pow(x - 1, 2);
  const snapEase = (x, s) => {
    if (x <= 0) return 0;
    if (x >= 1) return 1;
    if (x < 0.16) return -0.09 * Math.sin((x / 0.16) * Math.PI); // crisp 2-frame anticipation!
    return easeOutBack((x - 0.16) / 0.84, s);
  };
  let prevRootY = 0;
  function applyPose(k) {
    const tgt = targetFor(resolvePose());
    if (trans) {
      const e = Math.min(1, (t - trans.t0) / trans.dur);
      const kkBody = snapEase(e, trans.overshoot);
      // 2-frame overlapping drag on arms & elbows so limbs follow core naturally (no robotic twinning!)
      const eArm = Math.max(0, Math.min(1, (e - 0.11) / 0.89));
      const kkArm = easeOutBack(eArm, trans.overshoot * 1.15);
      for (const name in joints) {
        if (!tgt[name]) continue;
        const isLimb = name.startsWith('arm') || name.startsWith('elbow');
        const kk = isLimb ? kkArm : kkBody;
        curQ[name].copy(trans.from[name]).slerp(tgt[name], Math.max(-0.12, Math.min(1.18, kk)));
        joints[name].quaternion.copy(curQ[name]);
      }
      curHipDrop = trans.hip + (tgt._hipDrop - trans.hip) * kkBody;
      curRootY = trans.rootY + (tgt._rootY - trans.rootY) * kkBody;
      if (e >= 1) trans = null;
    } else {
      for (const name in joints) {
        if (!tgt[name]) continue;
        curQ[name].slerp(tgt[name], k);
        joints[name].quaternion.copy(curQ[name]);
      }
      curHipDrop += (tgt._hipDrop - curHipDrop) * k;
      curRootY += (tgt._rootY - curRootY) * k;
    }
    hips.position.y = hipY + curHipDrop;
    hips.position.y += curRootY;
    // Secondary follow-through swing on necktie when jumping/bouncing
    if (tie) {
      const vy = curRootY - prevRootY;
      tie.rotation.x = -0.10 - Math.max(-0.28, Math.min(0.42, vy * 8.0));
    }
    prevRootY = curRootY;
  }

  function update(dt) {
    t += dt;
    blinkTimer -= dt;
    if (blinkTimer < 0) { blink = 1; if (blinkTimer < -0.12) { blink = 0; blinkTimer = 2.5 + Math.random() * 3; } }
    if (root.userData.mouthLevel != null) {
      mouthOpen = root.userData.mouthLevel; // external lip-sync (0..1) from the voice envelope
    } else if (talking || root.userData.forceTalk) {
      mouthTimer -= dt;
      if (mouthTimer < 0) { mouthOpen = mouthOpen > 0.5 ? 0 : 1; mouthTimer = 0.07 + Math.random() * 0.09; }
    } else mouthOpen = 0;
    redrawFace(false);
    const k = 1 - Math.exp(-dt * (pose.frame ? 18 : 12));
    applyPose(k);
    // squash & stretch spring on the whole body (volume-preserving)
    squashVel += (-squashNow * 260 - squashVel * 16) * dt; squashNow += squashVel * dt;
    const sq = Math.max(-0.25, Math.min(0.25, squashNow)), base = root.userData.baseScale || 1;
    root.scale.set(base * (1 + sq * 0.5), base * (1 - sq), base * (1 + sq * 0.5));
  }

  setExpression('neutral');
  setNote('?');
  applyPose(1);

  return {
    root, joints, sockets,
    attachProp(slot, prop, pos = [0, 0, 0], rot = [0, 0, 0]) {
      const sock = sockets[slot];
      if (!sock) throw new Error('Unknown socket: ' + slot);
      prop.position.set(...pos); prop.rotation.set(...rot);
      sock.add(prop);
      return prop;
    },
    setPose, setExpression, setNote, update,
    get pose() { return poseName; },
    get expression() { return exprName; },
    get note() { return noteSym; },
    expressions: exprSet,
    setTalking(on) { root.userData.forceTalk = on; },
    setMouth(level) { root.userData.mouthLevel = level; }, // null = automatic
    setTalkLevel(v) { root.userData.talkLevel = v; },     // 0..1 voice envelope -> head bob
    accent,
    setScale(s) { root.userData.baseScale = s; root.scale.setScalar(s); },
    blinkFreeze(on) { if (on) { blink = 0; blinkTimer = 999; } else blinkTimer = 1 + Math.random() * 2; },
    snap() { applyPose(1); },
    headWorldPos(out = new THREE.Vector3()) {
      const hm = headMesh || joints.head.getObjectByName('headMesh') || joints.head;
      return hm.getWorldPosition(out);
    },
    get headWorldRadius() { return headRadius * (root.userData.baseScale || 1); },
    faceCanvas,
  };
}

// ---------- pose library ----------
// arm: raise = outward (abduction), fwd = forward (flexion), twist, bend = elbow forward, out = elbow outward
// leg: fwd = forward, out = outward, knee = knee bend, ankle
// spine: x = lean forward, z = side lean; head: x = look down, y = turn, z = tilt; hips.y = drop (sit)
const relaxed = { raise: 16, fwd: 2, bend: 12, out: 6 };
export const POSES = {
  idle: {
    label: 'Đứng thẳng', group: 'Cơ bản', face: 'neutral', note: '?',
    armL: relaxed, armR: relaxed, legL: { out: 4 }, legR: { out: 4 },
  },
  shrug: {
    label: 'Nhún vai "không biết"', group: 'Cơ bản', face: 'confused', note: '?',
    spine: { x: -2 }, head: { z: 8, x: -4 },
    armL: { raise: 42, fwd: 18, bend: 40, out: 70, twist: -20 },
    armR: { raise: 42, fwd: 18, bend: 40, out: 70, twist: -20 },
    legL: { out: 5 }, legR: { out: 5 },
  },
  tired: {
    label: 'Mệt mỏi, rũ vai', group: 'Cơ bản', face: 'tired', note: '?',
    spine: { x: 14 }, head: { x: 16, z: -6 }, hips: { y: -0.04 },
    armL: { raise: 3, fwd: 6, bend: 4 }, armR: { raise: 3, fwd: 6, bend: 4 },
    legL: { out: 3, fwd: 6, knee: 10 }, legR: { out: 3, fwd: 6, knee: 10 },
  },
  idea: {
    label: 'Chỉ tay lên "Ý tưởng!"', group: 'Cơ bản', face: 'excited', note: '!',
    spine: { x: -4, z: 3 }, head: { x: -8, z: -4 },
    armR: { raise: 78, fwd: 12, bend: 4, out: 72 },
    armL: { raise: 14, fwd: 4, bend: 10 },
    legL: { out: 5 }, legR: { out: 5 },
  },
  think: {
    label: 'Suy nghĩ (chống cằm)', group: 'Cơ bản', face: 'thinking', note: '?',
    head: { x: -10, z: 6 },
    armR: { raise: 10, fwd: 38, bend: 140, twist: 30 },
    armL: { raise: 28, fwd: 34, bend: 92, out: -32 },
    legL: { out: 4 }, legR: { out: 4 },
  },
  sitGround: {
    label: 'Ngồi bệt thư giãn', group: 'Ngồi', face: 'smile', note: '?',
    hips: { y: -1.07 }, spine: { x: -12 }, head: { x: -2 },
    armL: { raise: 22, fwd: -28, bend: 10 },
    armR: { raise: 15, fwd: 55, bend: 38 },
    legL: { fwd: 88, out: 10, knee: 18 },
    legR: { fwd: 128, out: 8, knee: 120 },
  },
  sitChair: {
    label: 'Ngồi ghế', group: 'Ngồi', face: 'neutral', note: '?', prop: 'chair',
    hips: { y: -0.6 }, spine: { x: 2 },
    armL: { raise: 8, fwd: 34, bend: 52 }, armR: { raise: 8, fwd: 34, bend: 52 },
    legL: { fwd: 90, out: 6, knee: 90, ankle: 0 }, legR: { fwd: 90, out: 6, knee: 90 },
  },
  handsHips: {
    label: 'Chống nạnh', group: 'Thái độ', face: 'determined', note: '!',
    spine: { x: -4 }, head: { x: -6 },
    armL: { raise: 62, fwd: -14, bend: 10, out: -104 },
    armR: { raise: 62, fwd: -14, bend: 10, out: -104 },
    legL: { out: 10 }, legR: { out: 10 },
  },
  coolLean: {
    label: 'Tay sau đầu, tự tin', group: 'Thái độ', face: 'smug', note: '!',
    spine: { x: -6, z: -4 }, head: { z: 7, x: -4 },
    armL: { raise: 112, fwd: -28, bend: 0, out: 108 },
    armR: { raise: 12, fwd: 4, bend: 10 },
    legL: { out: 4 }, legR: { out: 12, fwd: 4 },
  },
  shocked: {
    label: 'Sốc, giật mình', group: 'Cảm xúc', face: 'shocked', note: '?!',
    spine: { x: -10 }, head: { x: -6 }, hips: { y: 0.02 },
    armL: { raise: 62, fwd: 20, bend: 50, out: 40 },
    armR: { raise: 62, fwd: 20, bend: 50, out: 40 },
    legL: { out: 14 }, legR: { out: 14 },
  },
  sad: {
    label: 'Buồn, cúi đầu', group: 'Cảm xúc', face: 'sad', note: '',
    spine: { x: 10 }, head: { x: 24 },
    armL: { raise: 2, fwd: 4 }, armR: { raise: 2, fwd: 4 },
    legL: { out: 2 }, legR: { out: 2 },
  },
  facepalm: {
    label: 'Ôm mặt (facepalm)', group: 'Cảm xúc', face: 'tired', note: 'X',
    spine: { x: 8 }, head: { x: 20 },
    armR: { raise: 10, fwd: 78, bend: 92, twist: 10 },
    armL: { raise: 6, fwd: 4, bend: 6 },
    legL: { out: 4 }, legR: { out: 4 },
  },
  headScratch: {
    label: 'Gãi đầu ngượng', group: 'Cảm xúc', face: 'confused', note: '?',
    head: { z: -10 },
    armR: { raise: 120, fwd: 30, bend: 110, twist: 20 },
    armL: relaxed, legL: { out: 4 }, legR: { out: 4 },
  },
  present: {
    label: 'Giới thiệu (mở tay sang bên)', group: 'Giải thích', face: 'smile', note: '!',
    spine: { y: 8 }, head: { y: 18 },
    armL: { raise: 64, fwd: 36, bend: 28, out: 22, twist: -40 },
    armR: { raise: 12, fwd: 4, bend: 10 },
    legL: { out: 6 }, legR: { out: 6 },
  },
  pointViewer: {
    label: 'Chỉ vào người xem', group: 'Giải thích', face: 'determined', note: '!',
    spine: { x: 6 },
    armR: { raise: 14, fwd: 82, bend: 4 },
    armL: { raise: 10, fwd: 4, bend: 10 },
    legL: { out: 4, fwd: 4 }, legR: { out: 4, fwd: -4 },
  },
  talk: {
    label: 'Giải thích (đang nói)', group: 'Giải thích', face: 'smile', note: '!', talk: true,
    frame: (t) => {
      const a = Math.sin(t * 3.2), b = Math.sin(t * 2.1 + 1);
      return {
        spine: { x: 1 + b * 1.5, y: a * 4 }, head: { x: -2 + Math.sin(t * 4.3) * 3, y: a * 6, z: b * 3 },
        armL: { raise: 22 + b * 8, fwd: 34 + a * 10, bend: 60 + a * 20, twist: -30 },
        armR: { raise: 20 - a * 6, fwd: 30 + b * 12, bend: 55 - b * 18, twist: -30 },
        legL: { out: 5 }, legR: { out: 5 },
      };
    },
  },
  walk: {
    label: 'Đi bộ', group: 'Chuyển động', face: 'smile', note: '?',
    frame: (t) => {
      const p = t * 5.2, s = Math.sin(p), c = Math.cos(p);
      return {
        hips: { y: -0.02 + Math.abs(c) * 0.035 - 0.035 },
        spine: { x: 4, y: s * 5 }, head: { x: -3, y: -s * 3 },
        armL: { raise: 8, fwd: -s * 28, bend: 18 + Math.max(0, -s) * 25 },
        armR: { raise: 8, fwd: s * 28, bend: 18 + Math.max(0, s) * 25 },
        legL: { fwd: s * 28, knee: Math.max(0, -c) * 40 + 4, ankle: -s * 8 },
        legR: { fwd: -s * 28, knee: Math.max(0, c) * 40 + 4, ankle: s * 8 },
      };
    },
  },
  run: {
    label: 'Chạy', group: 'Chuyển động', face: 'determined', note: '!',
    frame: (t) => {
      const p = t * 9, s = Math.sin(p), c = Math.cos(p);
      return {
        hips: { y: -0.07 + Math.abs(c) * 0.09 }, spine: { x: 16, y: s * 7 }, head: { x: -12 },
        armL: { raise: 14, fwd: -s * 55, bend: 85 }, armR: { raise: 14, fwd: s * 55, bend: 85 },
        legL: { fwd: s * 48 + 10, knee: Math.max(0, -c) * 95 + 15 },
        legR: { fwd: -s * 48 + 10, knee: Math.max(0, c) * 95 + 15 },
      };
    },
  },
  wave: {
    label: 'Vẫy tay chào', group: 'Chuyển động', face: 'happy', note: '!',
    frame: (t) => ({
      head: { z: -6, x: -3 }, spine: { z: 3 },
      armR: { raise: 92, fwd: 10, out: 62 + Math.sin(t * 9) * 24, bend: 0 },
      armL: relaxed, legL: { out: 4 }, legR: { out: 4 },
    }),
  },
  cheer: {
    label: 'Ăn mừng (nhảy)', group: 'Chuyển động', face: 'happy', note: '!',
    frame: (t) => {
      const j = Math.max(0, Math.sin(t * 6));
      return {
        root: { y: j * 0.22 }, hips: { y: -0.05 + (1 - j) * -0.05 },
        spine: { x: -6 }, head: { x: -10 },
        armL: { raise: 100 + j * 10, fwd: 12, out: 40 }, armR: { raise: 100 + j * 10, fwd: 12, out: 40 },
        legL: { out: 8, fwd: j * 10, knee: (1 - j) * 30 + j * 20 }, legR: { out: 8, fwd: j * 10, knee: (1 - j) * 30 + j * 20 },
      };
    },
  },
};

// ---------- simple props ----------
export function makeChair() {
  const g = new THREE.Group();
  const wood = toon('#B07A4A');
  const box = (w, h, d, x, y, z) => {
    const m = new THREE.Mesh(new THREE.BoxGeometry(w, h, d), wood);
    m.position.set(x, y, z); m.receiveShadow = true; g.add(withOutline(m, 0.012));
  };
  box(0.62, 0.06, 0.56, 0, 0.62, -0.04);
  for (const [x, z] of [[-0.27, -0.28], [0.27, -0.28], [-0.27, 0.2], [0.27, 0.2]]) box(0.05, 0.62, 0.05, x, 0.31, z);
  box(0.05, 0.7, 0.05, -0.27, 0.98, -0.3); box(0.05, 0.7, 0.05, 0.27, 0.98, -0.3);
  box(0.6, 0.22, 0.04, 0, 1.18, -0.3);
  g.name = 'chair';
  return g;
}
