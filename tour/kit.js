/* 네 시안이 함께 쓰는 교회 정보와 작은 기능 (현재 홈페이지 기준) */
export const $ = (s, r = document) => r.querySelector(s), $$ = (s, r = document) => [...r.querySelectorAll(s)];
export const calm = matchMedia('(prefers-reduced-motion: reduce)').matches;
export const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v)), mix = (a, b, t) => a + (b - a) * t, ease = t => t * t * (3 - 2 * t);
const MEET = [['주일 1부 예배', [0], 9, 0], ['주일 2부 예배', [0], 11, 0], ['새벽기도', [1, 2, 3, 4, 5], 5, 30], ['수요기도회', [3], 19, 20], ['금요기도회', [5], 21, 30]];
const kst = () => { const n = new Date(); return new Date(n.getTime() + (n.getTimezoneOffset() + 540) * 60000); };
export const clock = (h, m) => `${h < 12 ? '오전' : '오후'} ${h % 12 || 12}시${m ? ` ${m}분` : ''}`;
export function nextMeet(k = kst()) {
  let best = null; for (const [name, days, h, m] of MEET) for (let i = 0; i < 8; i++) { const d = new Date(k); d.setDate(k.getDate() + i); d.setHours(h, m, 0, 0); if (days.includes(d.getDay()) && d > k && (!best || d < best.d)) best = { name, d, h, m, i }; }
  return { name: best.name, when: `${best.i === 0 ? '오늘' : best.i === 1 ? '내일' : '일월화수목금토'[best.d.getDay()] + '요일'} ${clock(best.h, best.m)}` };
}
/* 다가오는 주일 (주일 낮 12시 반이 지나면 다음 주) */
export function sunday(k = kst()) { const d = new Date(k); d.setDate(k.getDate() + (7 - k.getDay()) % 7); if (k.getDay() === 0 && k.getHours() * 60 + k.getMinutes() > 750) d.setDate(d.getDate() + 7); return d; }
export function fill() {
  const n = nextMeet(), s = sunday(); $$('[data-next]').forEach(e => { e.textContent = n[e.dataset.next]; });
  $$('[data-sun]').forEach(e => { e.textContent = { m: s.getMonth() + 1, d: s.getDate(), md: `${s.getMonth() + 1}월 ${s.getDate()}일`, dot: `${s.getMonth() + 1}.${String(s.getDate()).padStart(2, '0')}` }[e.dataset.sun]; });
  $$('[data-copy]').forEach(b => b.addEventListener('click', async () => { const t = b.textContent; try { await navigator.clipboard.writeText(b.dataset.copy); b.textContent = '복사했습니다'; } catch { b.textContent = b.dataset.copy; } setTimeout(() => { b.textContent = t; }, 1800); }));
  const dlg = $('#menu'); $$('[data-menu]').forEach(b => b.addEventListener('click', () => dlg.showModal())); dlg?.addEventListener('click', e => { if (e.target === dlg || e.target.closest('button,a')) dlg.close(); });
  $$('a[href^="#"]').forEach(a => a.addEventListener('click', e => { const t = document.getElementById(a.getAttribute('href').slice(1)); if (!t) return; e.preventDefault(); let y = 0, q = t; while (q) { y += q.offsetTop; q = q.offsetParent; } scrollTo({ top: Math.max(0, y - (+t.dataset.gap || 0)), behavior: calm ? 'auto' : 'smooth' }); }));
}
/* 화면에 있을 때만 매 장면 부르기. f(진행 0..1, 시간) : 진행은 요소가 화면을 지나간 정도 */
export function onView(el, f) { let on = false, id = 0; const run = t => { if (!on) return; f(clamp((innerHeight - el.getBoundingClientRect().top) / (innerHeight + el.offsetHeight)), t / 1000); id = requestAnimationFrame(run); }; new IntersectionObserver(e => { const v = e[0].isIntersecting; if (v && !on) { on = true; id = requestAnimationFrame(run); } else if (!v) { on = false; cancelAnimationFrame(id); } }, { rootMargin: '10%' }).observe(el); }
export const mouse = { x: 0, y: 0 }; if (!calm) addEventListener('pointermove', e => { if (e.pointerType === 'mouse') { mouse.x = e.clientX / innerWidth * 2 - 1; mouse.y = e.clientY / innerHeight * 2 - 1; } }, { passive: true });
export const SERMON = [['12월 20일', '_QArh0PUTZY'], ['12월 13일', 'ZQE9DltJli4'], ['12월 6일', '9m57ne3FriE'], ['11월 29일', 'zUOcIbXaTLw'], ['11월 22일', 'fRnaLLElCZg']].map(([d, id]) => ({ d, url: 'https://www.youtube.com/watch?v=' + id }));
export const LIVE = 'https://www.youtube.com/@seumch3927/streams';
