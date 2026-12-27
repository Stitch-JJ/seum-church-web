/* 방 이름표. 열린 벽 쪽 방 이름만 보여 줌. [이름, x, z(바닥에서 높이), 깊이 y] */
import { THREE } from './model.js';
const F = [0, 3.1, 6.15, 9.2], T = 2.55;
const FRONT = [['현관 로비', 16.45, T, 10.6], ['화장실', 21.85, 1.6, 10.6], ['화장실', 21.85, F[1] + 1.6, 10.6], ['화장실', 21.85, F[2] + 1.6, 10.6], ['현관 사무실', 19.85, T, 10.6], ['선교원', 10.2, T, 10.6], ['선교원 화장실', 7.4, 1.75, 7], ['카페 마노아', 3.35, T, 10.6], ['영유아실', 13.95, F[1] + T, 10.6], ['교실', 9.7, F[1] + T, 10.6], ['강당', 3.9, F[1] + T, 10.6], ['세미나실', 16.8, F[2] + T, 10.6], ['주방', 9.75, F[2] + T, 10.6], ['중고등부실', 3.9, F[2] + T, 10.6], ['대강당', 7.6, 13.3, 10.6], ['자모실', 16.6, 13.2, 10.6], ['옥상 계단', 21.8, 13.2, 10.6], ['창고', 21.9, 10.35, 10.6]];
const REAR = [['카페 마노아', 3.35, T, .3], ['선교원', 10.6, T, .3], ['강당', 3.9, F[1] + T, .3], ['교실', 11.2, F[1] + T, .3], ['중고등부실', 3.9, F[2] + T, .3], ['식당', 9, F[2] + T, .3], ['VIP룸', 13.6, F[2] + T, .3], ['대강당', 7.6, 13.3, .3], ['로비', 17.7, F[3] + 2.6, 5], ['목회실', 22, F[3] + T, .3], ['계단', 17.65, F[1] + 2.2, .3], ['엘리베이터', 20.2, F[1] + T, .3], ['화장실', 21.95, 1.6, .3], ['화장실', 21.95, F[1] + 1.6, .3], ['화장실', 21.95, F[2] + 1.6, .3], ['방송실', 15.1, F[3] + 2.75, .3], ['선교원 화장실', 7.4, 1.9, 3.8], ['원장실', 14.4, T, .3]];
const CUT = [['계단', 16.9, F[1] + 2.5, 4.2], ['엘리베이터', 20.1, F[2] + 2.75, 4.2], ['화장실', 22, F[0] + 2.75, 4.2], ['화장실', 22, F[1] + 2.75, 4.2], ['화장실', 22, F[2] + 2.75, 4.2], ['목회실', 22.1, F[3] + 2.75, 5], ['로비', 17.6, F[3] + 2.6, 5], ['방송실', 15.1, F[3] + 2.6, 4], ['VIP룸', 13.6, F[2] + T, 5.1], ['식당', 9, F[2] + T, 6], ['중고등부실', 3.9, F[2] + T, 6], ['학교 복도', 10.7, F[1] + T, 5.3], ['강당', 3.9, F[1] + T, 6], ['선교원', 10.6, T, 5.3], ['카페 마노아', 3.35, T, 6], ['대강당', 8, 12.9, 6], ['현관 로비', 17.4, T, 5], ['선교원 화장실', 7, 1.95, 5.2]];
export function labels(host, cam) {
  const box = document.createElement('div'); box.className = 'lb'; box.setAttribute('aria-hidden', 'true'); host.append(box); const v = new THREE.Vector3(); let on = true;
  const all = [FRONT, REAR, CUT].map(L => L.map(([t, x, z, y]) => { const e = document.createElement('b'); e.textContent = t; box.append(e); return { e, p: new THREE.Vector3(x, z, -y), w: 0, h: 0 }; }));
  const measure = () => all.flat().forEach(q => { q.w = q.e.offsetWidth; q.h = q.e.offsetHeight; }); document.fonts.ready.then(measure); measure();
  return {
    set on(x) { on = x; }, get on() { return on; }, measure,
    /* open: 앞벽, rear: 뒷벽, cut: 잘라 보는 깊이. 겹치면 뒤엣것을 숨김 */
    draw(w, h, open, rear, cut, pad = [0, 0, 0, 0], block = []) {
      const act = !on ? -1 : cut < 10.8 ? 2 : rear > .97 ? 1 : open > .97 ? 0 : -1, put = [...block];
      all.forEach((L, k) => L.forEach(q => {
        let ok = k === act; if (ok) { v.copy(q.p).project(cam); const x = (v.x + 1) / 2 * w, y = (1 - v.y) / 2 * h, a = [x - q.w / 2, y - q.h / 2, x + q.w / 2, y + q.h / 2]; ok = v.z < 1 && a[0] > pad[3] && a[2] < w - pad[1] && a[1] > pad[0] && a[3] < h - pad[2] && !put.some(b => a[0] < b[2] + 3 && a[2] > b[0] - 3 && a[1] < b[3] + 2 && a[3] > b[1] - 2); if (ok) { put.push(a); q.e.style.transform = `translate(${a[0].toFixed(1)}px,${a[1].toFixed(1)}px)`; } }
        if (q.s !== ok) { q.s = ok; q.e.classList.toggle('on', ok); }
      }));
    }
  };
}
