/* 세움교회 3D 모델 불러오기와 카메라. 어느 페이지에서나 쓸 수 있음 */
import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';
import { RoomEnvironment } from 'three/addons/environments/RoomEnvironment.js';
export { THREE };
export async function church(canvas, opt = {}) {
  const r = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: 'high-performance' }); r.outputColorSpace = THREE.SRGBColorSpace; r.toneMapping = THREE.NeutralToneMapping; r.toneMappingExposure = opt.exposure || .92; r.shadowMap.enabled = true; r.shadowMap.type = THREE.PCFSoftShadowMap; r.shadowMap.autoUpdate = false; r.localClippingEnabled = true;
  const scene = new THREE.Scene(), cam = new THREE.PerspectiveCamera(30, 1, 1, 260), pm = new THREE.PMREMGenerator(r); scene.environment = pm.fromScene(new RoomEnvironment(), .04).texture; scene.environmentIntensity = .5;
  scene.add(new THREE.HemisphereLight(0xdfeaff, 0xcdb79a, .95)); const sun = new THREE.DirectionalLight(0xffe8c6, 3.1); sun.castShadow = true; const small = Math.min(innerWidth, innerHeight) < 760; sun.shadow.mapSize.set(small ? 2048 : 4096, small ? 2048 : 4096); Object.assign(sun.shadow.camera, { left: -24, right: 24, top: 22, bottom: -20, near: 5, far: 110 }); sun.shadow.bias = -.0006; sun.shadow.normalBias = .05; sun.shadow.radius = 4; scene.add(sun, sun.target);
  const z = Uint8Array.from(atob((await import('./church3d.js')).default), c => c.charCodeAt(0)), buf = await new Response(new Blob([z]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
  const g = await new GLTFLoader().parseAsync(buf, ''), root = g.scene; scene.add(root); const plane = new THREE.Plane(new THREE.Vector3(0, 1, 0), .02), slice = new THREE.Plane(new THREE.Vector3(0, 0, 1), 40), front = [], rear = [];
  root.traverse(o => { if (!o.isMesh) return; o.castShadow = o.receiveShadow = true; for (const m of [].concat(o.material)) { if (m.map) m.map.anisotropy = 8; if (m.transparent) { m.depthWrite = false; o.castShadow = false; } if (m.emissiveIntensity > 1) m.emissiveIntensity = Math.min(2.4, m.emissiveIntensity * .55); if (m.aoMap) { if (/^kerb/.test(m.name)) m.aoMap = null; else m.aoMapIntensity = 1.15; } if (m.name === 'solar') { m.metalness = 0; m.roughness = .55; } } });
  const tags = root.children.filter(o => /^(이름표|글자_(?!Cafe|\d|화장실|목회실))/.test(o.name)); tags.forEach(o => { o.visible = false; });
  root.traverse(o => { if (o.parent !== root) return; if (/^앞벽/.test(o.name)) front.push(o); else if (/^(마당쪽|흰_콘크리트|간판|카페_차양|글자_(Cafe|\d))/.test(o.name)) rear.push(o); }); [...front, ...rear].forEach(o => { o.userData.y = o.position.y; o.userData.z = o.position.z; o.traverse(q => { if (q.isMesh) { q.material = q.material.clone(); q.material.clippingPlanes = [plane, slice]; q.material.clipShadows = true; } }); });
  root.traverse(o => { if (o.isMesh && !/땅/.test(o.name + o.parent.name) && !/^kerb/.test(o.material.name) && !o.material.clippingPlanes) { o.material.clippingPlanes = [slice]; o.material.clipShadows = true; } });
  const C = new THREE.Vector3(11.55, 0, -5.45); let lastSun = 99, lastOpen = -1, lastRear = -1; const sink = (g, v, s) => { g.forEach(o => { o.position.y = o.userData.y - v * 14.9; o.position.z = o.userData.z + s * Math.min(1, v * 12) * .12; o.visible = v < .995; }); r.shadowMap.needsUpdate = true; };
  return { r, cam, scene, root,
    size(w, h) { r.setPixelRatio(Math.min(devicePixelRatio || 1, small ? 2 : 1.75)); r.setSize(w, h, false); cam.aspect = w / h; },
    /* 벽이 무대 막처럼 땅속으로 내려감 (0 닫힘, 1 열림). 앞벽: 대문 쪽, 뒷벽: 마당 쪽 */
    open(v) { if (v !== lastOpen) { lastOpen = v; sink(front, v, -1); } }, openRear(v) { if (v !== lastRear) { lastRear = v; sink(rear, v, 1); } },
    /* 각도: 270 마당 쪽, 180 유리벽 쪽, 90 현관 쪽 */
    look({ ang, dist, h, at, fov, sx = 0, sy = 0 }, w, hh) {
      const a = ang * Math.PI / 180, t = new THREE.Vector3(at[0], at[2], -at[1]); cam.position.set(t.x + Math.cos(a) * dist, h, t.z - Math.sin(a) * dist); cam.fov = fov; cam.lookAt(t); cam.setViewOffset(w, hh, -sx * w, -sy * hh, w, hh); cam.updateProjectionMatrix();
      const s = a + .72; if (Math.abs(s - lastSun) > .035) { lastSun = s; sun.position.set(C.x + Math.cos(s) * 40, 34, C.z - Math.sin(s) * 40); sun.target.position.set(C.x, 5, C.z); r.shadowMap.needsUpdate = true; }
    },
    /* 대문 쪽에서 안으로 잘라 보기. 10.9는 앞벽 자리, 6.9는 계단 앞 복도 */
    cut(y) { const v = y > 10.8 ? 40 : y; if (Math.abs(v - slice.constant) > .001) { slice.constant = v; r.shadowMap.needsUpdate = true; } },
    /* 파일과 영상에 쓰는 이름판. 웹에서는 labels.js를 씀 */
    signs(v) { tags.forEach(o => { o.visible = v; }); }, 
    draw() { r.render(scene, cam); } };
}
