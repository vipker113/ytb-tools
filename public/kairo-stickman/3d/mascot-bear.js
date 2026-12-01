// Kairo Spark — "Gấu Kairo" chibi bear mascot (original design).
// Chubby black-and-white bear, big squashed head with an exaggerated hand-drawn meme face,
// keeps the Kairo brand marks: red tie + yellow sticky note.
// Same joint names as the stick mascot, so every pose in POSES works.
import * as THREE from 'three';
import {
  toon, withOutline, limb, makeTie, makeNoteMesh, attachController, KAIRO_SPEC, FW, FH, fx, fy,
} from './kairo3d.js';
import { drawMemeFace, MEME_EXPRESSIONS } from './face-meme.js';

const D2R = Math.PI / 180;

export const BEAR_SPEC = {
  headRadius: 0.6, headScale: [1.12, 0.92, 1.0],
  body: 0.8, upperArm: 0.28, foreArm: 0.26, armRadius: 0.092, pawRadius: 0.112,
  thigh: 0.2, shin: 0.2, ankle: 0.1, legRadius: 0.12,
  get height() { return this.ankle + this.thigh + this.shin + 0.72 + 0.46 + this.headRadius * this.headScale[1]; },
  colors: {
    fur: '#FFFFFF', furDark: '#1E1E1E', patch: '#262626', ink: '#151515',
    tie: KAIRO_SPEC.colors.tie, note: KAIRO_SPEC.colors.note,
    tear: '#8FD3FF', blush: '#F4A6A6', vein: '#E4442E', tongue: '#E87C7C',
  },
};
const B = BEAR_SPEC;
const C = B.colors;

// ---------- meme faces ----------
export const BEAR_EXPRESSIONS = {
  neutral:    { label: 'Bình thường',    eyes: 'normal',  brows: [0, 0],     mouth: 'w' },
  smile:      { label: 'Mỉm cười',       eyes: 'normal',  brows: [-4, -4],   mouth: 'smile', blush: true },
  happy:      { label: 'Vui',            eyes: 'happy',   brows: [-8, -8],   mouth: 'grin', blush: true },
  laugh:      { label: 'Cười sặc (meme)', eyes: 'squeeze', brows: [-12, -12], mouth: 'laughBig', tears: true, blush: true, wrinkles: true },
  smug:       { label: 'Đắc ý (meme)',    eyes: 'lidded',  brows: [12, -14],  mouth: 'smug', blush: true, wrinkles: true },
  sideEye:    { label: 'Liếc mắt',       eyes: 'side',    brows: [8, 8],     mouth: 'flat' },
  excited:    { label: 'Hào hứng',       eyes: 'sparkle', brows: [-14, -14], mouth: 'grin' },
  confused:   { label: 'Bối rối',        eyes: 'normal',  brows: [16, -14],  mouth: 'wobble', sweat: true },
  thinking:   { label: 'Suy nghĩ',       eyes: 'up',      brows: [-6, 10],   mouth: 'side' },
  tired:      { label: 'Mệt mỏi',        eyes: 'dead',    brows: [-10, -10], mouth: 'flat', gloom: true },
  deadInside: { label: 'Chán đời',       eyes: 'dead',    brows: [0, 0],     mouth: 'flatLong', gloom: true },
  shocked:    { label: 'Sốc',            eyes: 'tiny',    brows: [-22, -22], mouth: 'O', sweat: true },
  angry:      { label: 'Tức giận',       eyes: 'angry',   brows: [26, 26],   mouth: 'gritted', vein: true },
  sad:        { label: 'Khóc',           eyes: 'teary',   brows: [-24, -24], mouth: 'frown', tears: true },
  sleepy:     { label: 'Buồn ngủ',       eyes: 'closed',  brows: [-4, -4],   mouth: 'o' },
  determined: { label: 'Quyết tâm',      eyes: 'normal',  brows: [18, 18],   mouth: 'flatLong' },
};

function drawBearFace(ctx, ex, { blink = 0, mouthOpen = 0 } = {}) {
  ctx.fillStyle = C.fur;
  ctx.fillRect(0, 0, FW, FH);
  ctx.lineCap = 'round'; ctx.lineJoin = 'round';
  const ink = C.ink, white = '#FFFFFF';
  let eyes = ex.eyes;
  if (blink > 0.5 && !['closed', 'happy', 'squeeze'].includes(eyes)) eyes = 'closed';

  // forehead gloom lines
  if (ex.gloom) {
    ctx.strokeStyle = '#6E6E6E'; ctx.lineWidth = 4;
    for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(fx(i * 6), fy(36)); ctx.lineTo(fx(i * 6), fy(22)); ctx.stroke(); }
  }
  // cheeks
  if (ex.blush) {
    ctx.fillStyle = C.blush; ctx.globalAlpha = 0.55;
    for (const s of [-1, 1]) { ctx.beginPath(); ctx.ellipse(fx(s * 31), fy(-12), 24, 12, 0, 0, 7); ctx.fill(); }
    ctx.globalAlpha = 1;
  }
  if (ex.wrinkles) {
    ctx.strokeStyle = ink; ctx.lineWidth = 4;
    for (const s of [-1, 1]) {
      ctx.beginPath(); ctx.arc(fx(s * 22), fy(-18), 22, s > 0 ? -0.2 * Math.PI : 0.95 * Math.PI, s > 0 ? 0.25 * Math.PI : 1.2 * Math.PI); ctx.stroke();
    }
  }

  for (const s of [-1, 1]) {
    // panda eye patch (outer end droops)
    const px = fx(s * 17), py = fy(3);
    ctx.fillStyle = C.patch;
    ctx.beginPath(); ctx.ellipse(px, py, 44, 33, s * 0.45, 0, 7); ctx.fill();
    const ex0 = fx(s * 15), ey = fy(5);
    ctx.fillStyle = white; ctx.strokeStyle = white;
    const pupil = (dx, dy, r) => { ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(ex0 + dx, ey + dy, r, 0, 7); ctx.fill();
      ctx.fillStyle = white; ctx.beginPath(); ctx.arc(ex0 + dx - r * 0.35, ey + dy - r * 0.4, Math.max(2, r * 0.3), 0, 7); ctx.fill(); };
    const ball = (rx, ry) => { ctx.fillStyle = white; ctx.beginPath(); ctx.ellipse(ex0, ey, rx, ry, 0, 0, 7); ctx.fill(); };
    ctx.lineWidth = 7;
    switch (eyes) {
      case 'sparkle': ball(20, 22); pupil(0, 2, 13); ctx.fillStyle = white; ctx.beginPath(); ctx.arc(ex0 + 5, ey + 8, 3, 0, 7); ctx.fill(); break;
      case 'tiny': ball(21, 23); ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(ex0, ey, 3.5, 0, 7); ctx.fill(); break;
      case 'up': ball(16, 18); pupil(3, -8, 8); break;
      case 'side': ball(16, 15); pupil(9, 2, 7);
        ctx.fillStyle = C.patch; ctx.fillRect(ex0 - 20, ey - 22, 40, 16); break;
      case 'lidded': ball(16, 16); pupil(0, 5, 7);
        ctx.fillStyle = C.patch; ctx.beginPath(); ctx.ellipse(ex0, ey - 2, 20, 12, 0, Math.PI, 2 * Math.PI); ctx.fill();
        ctx.fillRect(ex0 - 20, ey - 20, 40, 18);
        ctx.strokeStyle = white; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(ex0 - 15, ey - 1); ctx.lineTo(ex0 + 15, ey - 1); ctx.stroke(); break;
      case 'dead': ball(15, 15); ctx.fillStyle = ink; ctx.beginPath(); ctx.arc(ex0, ey + 4, 4, 0, 7); ctx.fill();
        ctx.fillStyle = C.patch; ctx.fillRect(ex0 - 18, ey - 18, 36, 15); break;
      case 'angry': ball(15, 15); pupil(-s * 3, 2, 6);
        ctx.fillStyle = C.patch; ctx.beginPath(); ctx.moveTo(ex0 - 20, ey - 20); ctx.lineTo(ex0 + 20, ey - 20);
        ctx.lineTo(ex0 + 20, ey + (s > 0 ? -12 : 2)); ctx.lineTo(ex0 - 20, ey + (s > 0 ? 2 : -12)); ctx.fill(); break;
      case 'teary': ball(17, 19); pupil(0, 3, 10);
        ctx.fillStyle = C.tear; ctx.globalAlpha = 0.85; ctx.beginPath(); ctx.ellipse(ex0, ey + 14, 15, 6, 0, 0, 7); ctx.fill(); ctx.globalAlpha = 1; break;
      case 'happy': ctx.strokeStyle = white; ctx.beginPath(); ctx.arc(ex0, ey + 8, 13, 1.15 * Math.PI, 1.85 * Math.PI); ctx.stroke(); break;
      case 'closed': ctx.strokeStyle = white; ctx.beginPath(); ctx.arc(ex0, ey - 6, 13, 0.15 * Math.PI, 0.85 * Math.PI); ctx.stroke(); break;
      case 'squeeze': ctx.strokeStyle = white; ctx.lineWidth = 7; ctx.beginPath();
        // ">" on viewer-left eye, "<" on viewer-right eye
        ctx.moveTo(ex0 - s * 12, ey - 12); ctx.lineTo(ex0 + s * 10, ey); ctx.lineTo(ex0 - s * 12, ey + 12); ctx.stroke(); break;
      default: ball(16, 18); pupil(0, 2, 9);
    }
    // brows on the white forehead. angle > 0 = inner end down (angry)
    const ang = ex.brows[s < 0 ? 0 : 1] * D2R, inner = -s, half = 22;
    const bx = fx(s * 17), by = fy(22) - (eyes === 'tiny' || eyes === 'sparkle' ? 6 : 0);
    const dy = Math.tan(ang) * half;
    ctx.strokeStyle = ink; ctx.lineWidth = 10;
    ctx.beginPath(); ctx.moveTo(bx - inner * half, by - dy); ctx.lineTo(bx + inner * half, by + dy); ctx.stroke();
  }

  // tears
  if (ex.tears) {
    ctx.fillStyle = C.tear; ctx.globalAlpha = 0.9;
    for (const s of [-1, 1]) {
      const x = fx(s * 22);
      ctx.beginPath(); ctx.moveTo(x - 7, fy(-4)); ctx.quadraticCurveTo(x - 10, fy(-30), x - 4, fy(-46));
      ctx.lineTo(x + 6, fy(-46)); ctx.quadraticCurveTo(x + 9, fy(-30), x + 7, fy(-4)); ctx.fill();
    }
    ctx.globalAlpha = 1;
  }
  if (ex.sweat) {
    const x = fx(34), y = fy(20);
    ctx.fillStyle = C.tear; ctx.strokeStyle = '#3C8FC4'; ctx.lineWidth = 3;
    ctx.beginPath(); ctx.moveTo(x, y - 18); ctx.quadraticCurveTo(x + 13, y + 2, x, y + 8); ctx.quadraticCurveTo(x - 13, y + 2, x, y - 18); ctx.fill(); ctx.stroke();
  }
  if (ex.vein) {
    const x = fx(30), y = fy(30);
    ctx.strokeStyle = C.vein; ctx.lineWidth = 6;
    for (const [a, b] of [[-1, -1], [1, -1], [-1, 1], [1, 1]]) {
      ctx.beginPath(); ctx.moveTo(x + a * 5, y + b * 16); ctx.quadraticCurveTo(x + a * 5, y + b * 5, x + a * 16, y + b * 5); ctx.stroke();
    }
  }

  // snout line from the 3D nose down to the mouth
  const mx = fx(0), my = fy(-21);
  ctx.strokeStyle = ink; ctx.fillStyle = ink; ctx.lineWidth = 6;
  ctx.beginPath(); ctx.moveTo(mx, fy(-9)); ctx.lineTo(mx, my - 4); ctx.stroke();
  let mouth = ex.mouth;
  if (mouthOpen > 0.5) mouth = ['O', 'o'].includes(mouth) ? 'O' : mouth === 'laughBig' ? 'laughBig' : 'talk';
  ctx.beginPath();
  const teethTop = (x0, x1, y0, h) => { ctx.fillStyle = white; ctx.fillRect(x0, y0, x1 - x0, h); ctx.fillStyle = ink; };
  switch (mouth) {
    case 'w':
      ctx.arc(mx - 11, my - 4, 11, 0.1 * Math.PI, 0.9 * Math.PI); ctx.moveTo(mx + 22, my - 2);
      ctx.arc(mx + 11, my - 4, 11, 0.1 * Math.PI, 0.9 * Math.PI); ctx.stroke(); break;
    case 'smile': ctx.arc(mx, my - 26, 34, 0.2 * Math.PI, 0.8 * Math.PI); ctx.stroke();
      for (const s of [-1, 1]) { ctx.beginPath(); ctx.moveTo(mx + s * 30, my - 12); ctx.lineTo(mx + s * 36, my - 4); ctx.stroke(); } break;
    case 'smug':
      ctx.moveTo(mx - 40, my - 10); ctx.quadraticCurveTo(mx - 8, my + 14, mx + 44, my - 16); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(mx + 40, my - 22); ctx.lineTo(mx + 48, my - 10); ctx.stroke(); break;
    case 'grin':
      ctx.moveTo(mx - 38, my - 6); ctx.quadraticCurveTo(mx, my + 2, mx + 38, my - 6);
      ctx.quadraticCurveTo(mx + 30, my + 36, mx, my + 38); ctx.quadraticCurveTo(mx - 30, my + 36, mx - 38, my - 6); ctx.fill();
      ctx.save(); ctx.clip(); teethTop(mx - 40, mx + 40, my - 8, 13);
      ctx.fillStyle = C.tongue; ctx.beginPath(); ctx.ellipse(mx, my + 32, 18, 10, 0, 0, 7); ctx.fill(); ctx.restore(); break;
    case 'laughBig':
      ctx.moveTo(mx - 52, my - 10); ctx.quadraticCurveTo(mx, my - 2, mx + 52, my - 10);
      ctx.quadraticCurveTo(mx + 44, my + 62, mx, my + 64); ctx.quadraticCurveTo(mx - 44, my + 62, mx - 52, my - 10); ctx.fill();
      ctx.save(); ctx.clip(); teethTop(mx - 56, mx + 56, my - 12, 16);
      ctx.strokeStyle = '#BBBBBB'; ctx.lineWidth = 2;
      for (let i = -3; i <= 3; i++) { ctx.beginPath(); ctx.moveTo(mx + i * 14, my - 12); ctx.lineTo(mx + i * 14, my + 4); ctx.stroke(); }
      ctx.fillStyle = C.tongue; ctx.beginPath(); ctx.ellipse(mx, my + 54, 26, 14, 0, 0, 7); ctx.fill(); ctx.restore(); break;
    case 'talk':
      ctx.ellipse(mx, my + 8, 20, 17, 0, 0, 7); ctx.fill();
      ctx.fillStyle = C.tongue; ctx.beginPath(); ctx.ellipse(mx, my + 17, 10, 6, 0, 0, 7); ctx.fill(); break;
    case 'O': ctx.ellipse(mx, my + 14, 17, 24, 0, 0, 7); ctx.fill(); break;
    case 'o': ctx.ellipse(mx, my + 4, 8, 9, 0, 0, 7); ctx.fill(); break;
    case 'frown': ctx.arc(mx, my + 26, 26, 1.2 * Math.PI, 1.8 * Math.PI); ctx.stroke(); break;
    case 'wobble':
      ctx.moveTo(mx - 30, my + 4);
      for (let i = 0; i < 6; i++) ctx.lineTo(mx - 30 + (i + 1) * 10, my + (i % 2 ? 4 : -4));
      ctx.stroke(); break;
    case 'side': ctx.moveTo(mx - 4, my + 4); ctx.lineTo(mx + 26, my - 4); ctx.stroke(); break;
    case 'gritted':
      ctx.fillStyle = white; ctx.rect(mx - 34, my - 10, 68, 24); ctx.fill(); ctx.stroke();
      ctx.beginPath(); ctx.moveTo(mx - 34, my + 2); ctx.lineTo(mx + 34, my + 2);
      for (const tx of [-17, 0, 17]) { ctx.moveTo(mx + tx, my - 10); ctx.lineTo(mx + tx, my + 14); }
      ctx.lineWidth = 4; ctx.stroke(); break;
    case 'flatLong': ctx.moveTo(mx - 30, my); ctx.lineTo(mx + 30, my); ctx.stroke(); break;
    default: ctx.moveTo(mx - 16, my); ctx.lineTo(mx + 16, my); ctx.stroke();
  }
}

// map expression names the pose library uses onto the bear set
const EXPR_FALLBACK = {};

// pose tweaks for short chibi limbs
const POSE_OVERRIDES = {
  sitGround: { hips: { y: -0.38 }, spine: { x: -6 } },
  sitChair: { hips: { y: 0.2 } },
  tired: { hips: { y: -0.02 } },
  slumpDeep: { spine: { x: 14 }, head: { x: 10 }, hips: { y: -0.04 } }, // prevent giant bear head from ducking into camera/props
  peer: { spine: { x: 14 }, head: { x: 8 } },
  leanIn: { spine: { x: 12, z: 4 }, head: { x: -4, z: 6 } },
  idea: { face: 'excited' },
  shocked: { face: 'shocked' },
  coolLean: { face: 'smug' },
  facepalm: { face: 'deadInside' },
  cheer: { face: 'laugh' },
};

export function createBear(opts = {}) {
  const meme = (opts.face || 'meme') === 'meme';
  const black = toon(C.furDark), white = toon(C.fur);
  const root = new THREE.Group(); root.name = 'GauKairo';
  const hipY = B.ankle + B.thigh + B.shin;
  const hips = new THREE.Group(); hips.name = 'hips'; hips.position.y = hipY; root.add(hips);
  const spine = new THREE.Group(); spine.name = 'spine'; hips.add(spine);

  // pear-shaped belly
  const pts = [[0, -0.07], [0.26, -0.05], [0.38, 0.05], [0.42, 0.21], [0.41, 0.37], [0.36, 0.53], [0.28, 0.66], [0.17, 0.76], [0, 0.8]]
    .map(([x, y]) => new THREE.Vector2(x, y));
  const bodyGeo = new THREE.LatheGeometry(pts, 48); bodyGeo.scale(1, 1, 0.9); bodyGeo.computeVertexNormals();
  const body = new THREE.Mesh(bodyGeo, white); withOutline(body, 0.02); spine.add(body);
  // black shoulder band, panda style
  const bandGeo = new THREE.TorusGeometry(0.27, 0.085, 14, 40); bandGeo.rotateX(Math.PI / 2); bandGeo.scale(1.05, 1, 0.9);
  const band = new THREE.Mesh(bandGeo, black); band.position.y = 0.6; withOutline(band, 0.012); spine.add(band);
  // tail
  const tail = new THREE.Mesh(new THREE.SphereGeometry(0.09, 16, 12), white); tail.position.set(0, 0.12, -0.37);
  spine.add(withOutline(tail, 0.012));

  const tie = makeTie(); tie.scale.setScalar(1.1); tie.position.set(0, 0.63, 0.35); tie.rotation.x = -0.1; tie.name = 'tie';
  spine.add(tie);

  // head
  const neck = new THREE.Group(); neck.name = 'neck'; neck.position.y = 0.72; spine.add(neck);
  const head = new THREE.Group(); head.name = 'head'; neck.add(head);
  const faceCanvas = document.createElement('canvas'); faceCanvas.width = FW; faceCanvas.height = FH;
  const faceCtx = faceCanvas.getContext('2d');
  const faceTex = new THREE.CanvasTexture(faceCanvas); faceTex.colorSpace = THREE.SRGBColorSpace; faceTex.anisotropy = 8;
  const headCenter = new THREE.Vector3(0, 0.46, 0);
  const [ax, ay, az] = B.headScale.map((k) => k * B.headRadius);
  const headMesh = new THREE.Mesh(new THREE.SphereGeometry(B.headRadius, 64, 48), toon('#ffffff', { map: faceTex }));
  headMesh.scale.set(...B.headScale); headMesh.position.copy(headCenter); headMesh.name = 'headMesh';
  withOutline(headMesh, 0.02);
  head.add(headMesh);
  const onHead = (lon, lat, lift = 0) => {
    lon *= D2R; lat *= D2R;
    const p = new THREE.Vector3(ax * Math.cos(lat) * Math.sin(lon), ay * Math.sin(lat), az * Math.cos(lat) * Math.cos(lon));
    const n = new THREE.Vector3(p.x / (ax * ax), p.y / (ay * ay), p.z / (az * az)).normalize();
    return { pos: p.add(headCenter).addScaledVector(n, lift), n };
  };
  for (const s of [-1, 1]) {
    const ear = new THREE.Mesh(new THREE.SphereGeometry(0.19, 20, 14), black);
    ear.scale.set(1, 1, 0.6); ear.position.set(s * 0.5, headCenter.y + 0.42, -0.06); ear.rotation.z = -s * 0.5;
    head.add(withOutline(ear, 0.014));
  }
  if (!meme) {
  const nose = new THREE.Mesh(new THREE.SphereGeometry(0.065, 20, 14), toon(C.ink, { color: C.ink }));
  nose.scale.set(1.35, 0.85, 0.75);
  const np = onHead(0, -6, 0.0); nose.position.copy(np.pos);
  head.add(nose);
  const shine = new THREE.Mesh(new THREE.SphereGeometry(0.016, 10, 8), new THREE.MeshBasicMaterial({ color: '#ffffff' }));
  shine.position.copy(np.pos).add(new THREE.Vector3(-0.03, 0.025, 0.045)); head.add(shine);
  }

  const note = makeNoteMesh(B.headRadius * 1.0);
  const noteCtx = note.canvas.getContext('2d');
  const nh = meme ? onHead(-40, 40, 0.004) : onHead(3, 45, 0.004);
  note.mesh.position.copy(nh.pos);
  note.mesh.quaternion.setFromUnitVectors(new THREE.Vector3(0, 0, 1), nh.n);
  note.mesh.rotateZ((meme ? 22 : -8) * D2R);
  note.mesh.scale.setScalar(1.2);
  note.mesh.name = 'stickyNote';
  head.add(note.mesh);

  const joints = { hips, spine, neck, head };
  const sockets = { head };
  for (const [name, side] of [['L', 1], ['R', -1]]) {
    const sh = new THREE.Group(); sh.name = 'arm' + name; sh.position.set(side * 0.33, 0.58, 0); sh.rotation.order = 'ZXY';
    sh.add(limb(B.upperArm, B.armRadius, black));
    const el = new THREE.Group(); el.name = 'elbow' + name; el.position.y = -B.upperArm; el.rotation.order = 'ZXY';
    el.add(limb(B.foreArm, B.armRadius, black));
    const paw = new THREE.Mesh(new THREE.SphereGeometry(B.pawRadius, 18, 14), black);
    paw.scale.set(1, 1.05, 0.9); paw.position.y = -B.foreArm - 0.02; paw.castShadow = true; el.add(paw);
    // True rig paw-socket parented at exact paw center (Rule 1: ZERO floating world-space props!)
    const sock = new THREE.Group(); sock.name = 'handSocket' + name; sock.position.set(0, -B.foreArm - 0.02, 0);
    el.add(sock); sockets['hand' + name] = sock;
    sh.add(el); spine.add(sh);
    joints['arm' + name] = sh; joints['elbow' + name] = el;
  }
  for (const [name, side] of [['L', 1], ['R', -1]]) {
    const hp = new THREE.Group(); hp.name = 'leg' + name; hp.position.set(side * 0.19, 0.02, 0); hp.rotation.order = 'ZXY';
    hp.add(limb(B.thigh, B.legRadius, black));
    const kn = new THREE.Group(); kn.name = 'knee' + name; kn.position.y = -B.thigh;
    kn.add(limb(B.shin, B.legRadius, black));
    const an = new THREE.Group(); an.name = 'ankle' + name; an.position.y = -B.shin;
    const foot = new THREE.Mesh(new THREE.SphereGeometry(1, 18, 14), black);
    foot.scale.set(0.14, 0.085, 0.19); foot.position.set(0, -0.02, 0.06); foot.castShadow = true;
    an.add(withOutline(foot, 0.0));
    kn.add(an); hp.add(kn); hips.add(hp);
    joints['leg' + name] = hp; joints['knee' + name] = kn; joints['ankle' + name] = an;
  }

  // Cool deal-with-it 3D sunglasses (hidden by default; toggle with bear.setSunglasses(true))
  const shades = new THREE.Group();
  const sMat = toon('#111111'), glintMat = new THREE.MeshBasicMaterial({ color: '#ffffff' });
  for (const s of [-1, 1]) {
    const lens = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.12, 0.04), sMat);
    lens.position.set(s * 0.16, 0.49, 0.59); shades.add(lens);
    const gl = new THREE.Mesh(new THREE.PlaneGeometry(0.06, 0.025), glintMat);
    gl.position.set(s * 0.16 - 0.04, 0.51, 0.612); gl.rotation.z = 0.45; shades.add(gl);
  }
  const br = new THREE.Mesh(new THREE.BoxGeometry(0.14, 0.035, 0.04), sMat);
  br.position.set(0, 0.51, 0.595); shades.add(br);
  shades.visible = false;
  head.add(shades);

  const ctrl = attachController({
    root, joints, sockets, hips, hipY, faceCtx, faceTex, note, noteCtx,
    exprSet: meme ? MEME_EXPRESSIONS : BEAR_EXPRESSIONS, drawFaceFn: meme ? drawMemeFace : drawBearFace,
    poseOverrides: POSE_OVERRIDES, exprFallback: EXPR_FALLBACK, armRaiseMin: 24,
    headMesh, headRadius: B.headRadius * B.headScale[0], tie,
  });
  ctrl.shades = shades;
  ctrl.setSunglasses = (on) => { shades.visible = !!on; };
  return ctrl;
}
