// Costumed side characters built on the stick rig (createKairo 'shirt' torso):
// hair styles, hats, mustache, glasses, apron/vest, skirt, body build. Pure geometry, no textures.
import * as THREE from 'three';
import { toon, withOutline, createKairo } from './kairo3d.js';

const D2R = Math.PI / 180;
const R = 0.5; // stick head radius
// point on the head sphere (lon/lat in degrees, 0/0 = front centre), relative to the head centre
const onHead = (lon, lat, lift = 0) => {
  const a = lon * D2R, b = lat * D2R, r = R + lift;
  return new THREE.Vector3(r * Math.cos(b) * Math.sin(a), r * Math.sin(b), r * Math.cos(b) * Math.cos(a));
};
const out = (m, w = 0.012) => withOutline(m, w);

function hair(style, color) {
  const g = new THREE.Group(), mat = toon(color);
  if (style === 'bowl' || style === 'bob' || style === 'bun' || style === 'long') {
    const cap = new THREE.Mesh(new THREE.SphereGeometry(R + 0.035, 40, 24, 0, Math.PI * 2, 0, Math.PI * 0.42), mat);
    cap.rotation.x = -0.42; g.add(out(cap));
    if (style === 'bob' || style === 'long') {
      const back = new THREE.Mesh(new THREE.SphereGeometry(R + 0.04, 40, 24, Math.PI * 0.62, Math.PI * 0.76, Math.PI * 0.25, style === 'long' ? Math.PI * 0.6 : Math.PI * 0.42), mat);
      g.add(out(back));
    }
    if (style === 'bun') { const b = new THREE.Mesh(new THREE.SphereGeometry(0.17, 20, 14), mat); b.position.set(0, 0.5, -0.22); g.add(out(b)); }
  } else if (style === 'curly') {
    for (let i = 0; i < 16; i++) {
      const lon = -170 + (i % 8) * 48 + (i > 7 ? 24 : 0), lat = i > 7 ? 58 : 30;
      if (lat < 40 && Math.abs(lon) < 50) continue; // keep the face clear
      const c = new THREE.Mesh(new THREE.SphereGeometry(0.15, 14, 10), mat); c.position.copy(onHead(lon, lat, 0.02)); g.add(out(c, 0.01));
    }
    const top = new THREE.Mesh(new THREE.SphereGeometry(0.2, 16, 12), mat); top.position.copy(onHead(0, 82, 0.02)); g.add(out(top, 0.01));
  } else if (style === 'side') { // balding with tufts above the ears
    for (const s of [-1, 1]) { const t = new THREE.Mesh(new THREE.SphereGeometry(0.15, 16, 12), mat); t.scale.set(0.7, 1, 1.2); t.position.copy(onHead(s * 82, 8, 0)); g.add(out(t, 0.01)); }
  } else if (style === 'spiky') {
    for (let i = 0; i < 7; i++) { const c = new THREE.Mesh(new THREE.ConeGeometry(0.1, 0.26, 10), mat); const p = onHead(-60 + i * 20, 62, -0.02); c.position.copy(p); c.lookAt(p.clone().multiplyScalar(2)); c.rotateX(Math.PI / 2); g.add(out(c, 0.008)); }
    const cap = new THREE.Mesh(new THREE.SphereGeometry(R + 0.02, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.3), mat); cap.rotation.x = -0.3; g.add(cap);
  }
  return g;
}

function hat(kind, color, band = '#151515') {
  const g = new THREE.Group();
  if (kind === 'cap') { // peaked uniform / baseball cap
    const crown = new THREE.Mesh(new THREE.SphereGeometry(R + 0.04, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.36), toon(color)); crown.rotation.x = -0.2; g.add(out(crown));
    const brim = new THREE.Mesh(new THREE.CylinderGeometry(0.3, 0.3, 0.03, 24, 1, false, -Math.PI / 2, Math.PI), toon(band)); brim.position.set(0, 0.3, 0.32); brim.rotation.x = 0.25; g.add(out(brim, 0.008));
  } else if (kind === 'conductor') {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(0.46, 0.42, 0.24, 28), toon(color)); c.position.y = 0.5; c.rotation.x = -0.15; g.add(out(c));
    const bnd = new THREE.Mesh(new THREE.CylinderGeometry(0.425, 0.425, 0.07, 28), toon('#e8c547')); bnd.position.y = 0.43; bnd.rotation.x = -0.15; g.add(bnd);
    const brim = new THREE.Mesh(new THREE.CylinderGeometry(0.28, 0.28, 0.025, 24, 1, false, -Math.PI / 2, Math.PI), toon(band)); brim.position.set(0, 0.4, 0.38); brim.rotation.x = 0.35; g.add(out(brim, 0.008));
  } else if (kind === 'straw' || kind === 'fedora') {
    const brim = new THREE.Mesh(new THREE.CylinderGeometry(kind === 'straw' ? 0.72 : 0.6, kind === 'straw' ? 0.72 : 0.6, 0.04, 32), toon(color)); brim.position.y = 0.36; g.add(out(brim));
    const crown = new THREE.Mesh(new THREE.CylinderGeometry(0.34, 0.4, 0.32, 28), toon(color)); crown.position.y = 0.54; g.add(out(crown));
    const b = new THREE.Mesh(new THREE.CylinderGeometry(0.405, 0.41, 0.08, 28), toon(band)); b.position.y = 0.42; g.add(b);
    g.rotation.z = 0.1;
  } else if (kind === 'chef') {
    const c = new THREE.Mesh(new THREE.CylinderGeometry(0.36, 0.42, 0.3, 24), toon('#ffffff')); c.position.y = 0.52; g.add(out(c));
    for (const [x, z] of [[0, 0], [0.18, 0.08], [-0.18, 0.08], [0.1, -0.16], [-0.12, -0.14]]) { const p = new THREE.Mesh(new THREE.SphereGeometry(0.22, 16, 12), toon('#ffffff')); p.position.set(x, 0.74, z); g.add(out(p, 0.01)); }
  } else if (kind === 'beanie') {
    const c = new THREE.Mesh(new THREE.SphereGeometry(R + 0.05, 32, 16, 0, Math.PI * 2, 0, Math.PI * 0.42), toon(color)); c.rotation.x = -0.12; g.add(out(c));
    const pom = new THREE.Mesh(new THREE.SphereGeometry(0.1, 14, 10), toon(band)); pom.position.set(0, 0.56, -0.04); g.add(out(pom, 0.008));
  }
  return g;
}

function mustache(color) {
  const g = new THREE.Group();
  for (const s of [-1, 1]) {
    const m = new THREE.Mesh(new THREE.SphereGeometry(1, 16, 10), toon(color));
    m.scale.set(0.1, 0.045, 0.04); const p = onHead(s * 8, -14, 0.0); m.position.copy(p); m.rotation.z = s * 0.35; g.add(out(m, 0.008));
  }
  return g;
}
function glasses(color = '#151515') {
  const g = new THREE.Group(), mat = toon(color);
  for (const s of [-1, 1]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.085, 0.013, 8, 28), mat); const p = onHead(s * 14, -2, 0.03); r.position.copy(p); r.lookAt(p.clone().multiplyScalar(2)); g.add(r); }
  const br = new THREE.Mesh(new THREE.CylinderGeometry(0.01, 0.01, 0.07, 6), mat); br.rotation.z = Math.PI / 2; br.position.copy(onHead(0, 0, 0.045)); g.add(br);
  return g;
}
function apron(color, kind = 'apron') {
  const g = new THREE.Group();
  if (kind === 'apron') {
    const shape = new THREE.Shape(); shape.moveTo(-0.17, 0.6); shape.lineTo(0.17, 0.6); shape.lineTo(0.22, 0.0); shape.quadraticCurveTo(0, -0.08, -0.22, 0.0); shape.closePath();
    const m = new THREE.Mesh(new THREE.ExtrudeGeometry(shape, { depth: 0.02, bevelEnabled: false }), toon(color)); m.position.set(0, -0.12, 0.24); g.add(out(m, 0.008));
    const pocket = new THREE.Mesh(new THREE.BoxGeometry(0.16, 0.1, 0.01), toon('#ffffff')); pocket.position.set(0, 0.16, 0.265); g.add(out(pocket, 0.005));
  } else { // open vest: two front panels
    for (const s of [-1, 1]) { const m = new THREE.Mesh(new THREE.BoxGeometry(0.15, 0.56, 0.03), toon(color)); m.position.set(s * 0.13, 0.36, 0.21); m.rotation.y = s * 0.35; g.add(out(m, 0.008)); }
  }
  return g;
}
function skirt(color, len = 0.42) {
  const m = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.36, len, 28, 1, true), toon(color, { side: THREE.DoubleSide }));
  m.position.y = -len / 2 + 0.06; return m;
}

/**
 * opts: { shirt, hair, hairColor, hat, hatColor, hatBand, mustache, glasses, apron, apronKind, skirt,
 *         width (torso width x), scale (overall), headScale, noteless (default true) }
 */
export function createPerson(opts = {}) {
  const ch = createKairo({ torso: 'shirt', shirtColor: opts.shirt || '#5dade2' });
  const { joints } = ch;
  let headMesh = null; joints.head.traverse((m) => { if (!headMesh && m.name === 'headMesh') headMesh = m; });
  if (opts.hair) headMesh.add(hair(opts.hair, opts.hairColor || '#5a3b24'));
  if (opts.hat) headMesh.add(hat(opts.hat, opts.hatColor || '#2e4a8a', opts.hatBand));
  if (opts.mustache) headMesh.add(mustache(opts.mustacheColor || opts.hairColor || '#3b2a1e'));
  if (opts.glasses) headMesh.add(glasses());
  if (opts.apron) joints.spine.add(apron(opts.apron, opts.apronKind));
  if (opts.skirt) joints.hips.add(skirt(opts.skirt, opts.skirtLen));
  if (opts.tie === false) { const tie = joints.spine.getObjectByName('tie'); if (tie) tie.visible = false; }
  if (opts.tieColor) { const tie = joints.spine.getObjectByName('tie'); tie && tie.traverse((m) => { if (m.isMesh && !m.userData.outline && m.material.color) m.material = toon(opts.tieColor); }); }
  // build: widen the torso (and push the shoulders out with it)
  const w = opts.width || 1;
  if (w !== 1) {
    joints.spine.children.forEach((c) => { if (c !== joints.neck && !c.name.startsWith('arm') && c.name !== 'tie') c.scale.set(w, 1, w * 0.95 + 0.05); });
    for (const n of ['armL', 'armR']) joints[n].position.x *= w;
    for (const n of ['legL', 'legR']) joints[n].position.x *= Math.sqrt(w);
  }
  if (opts.headScale) headMesh.scale.setScalar(opts.headScale);
  ch.setScale(opts.scale || 0.72);
  if (opts.noteless !== false) { ch.root.userData.noNote = true; ch.setNote(null); }
  ch.headMesh = headMesh;
  return ch;
}

// Ready-made cast for street scenes (varied silhouettes so nobody reads as a clone)
export const CAST = {
  tony:     { shirt: '#e4442e', hat: 'straw', hatColor: '#f2d27a', hatBand: '#2e86de', mustache: true, mustacheColor: '#3b2a1e', apron: '#ffffff', width: 1.25, tieColor: '#2e86de' },
  granny:   { shirt: '#c39bd3', hair: 'bun', hairColor: '#d9d9d9', glasses: true, skirt: '#8e44ad', tie: false, scale: 0.62, width: 1.1 },
  kid:      { shirt: '#f5b041', hair: 'spiky', hairColor: '#3b2a1e', tie: false, scale: 0.46, headScale: 1.12 },
  worker:   { shirt: '#5d6d7e', hat: 'cap', hatColor: '#f39c12', hatBand: '#d35400', apron: '#2e86c1', apronKind: 'vest', width: 1.15, tie: false },
  lady:     { shirt: '#ec7063', hair: 'bob', hairColor: '#e67e22', skirt: '#2e4053', tie: false, scale: 0.68 },
  student:  { shirt: '#48c9b0', hair: 'bowl', hairColor: '#2c1d12', glasses: true, tie: false, scale: 0.66 },
  chef:     { shirt: '#ffffff', hat: 'chef', apron: '#ffffff', mustache: true, mustacheColor: '#151515', width: 1.3, tie: false },
  boss:     { shirt: '#1f3a5f', hair: 'side', hairColor: '#8a8a8a', mustache: true, mustacheColor: '#d5d5d5', width: 1.35, tieColor: '#c0392b' },
  curly:    { shirt: '#58d68d', hair: 'curly', hairColor: '#a04000', skirt: '#f7dc6f', tie: false, scale: 0.66 },
  beanie:   { shirt: '#af7ac5', hat: 'beanie', hatColor: '#c0392b', hatBand: '#ffffff', tie: false, scale: 0.7 },
};
