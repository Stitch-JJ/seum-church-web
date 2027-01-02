// 휴대폰에 설치한 견본이 쓰는 파일(서비스 워커). app/ 안의 화면만 맡는다.
// 늘 서버에서 새것을 먼저 받는다. 인터넷이 끊겼을 때만 지난번에 받아 둔 것을 보여 준다.
var BOX = 'seum-app';

function fresh(url) { return fetch(url, { cache: 'no-cache' }); }

// 같은 파일의 옛것(?v= 숫자만 다른 것)은 지우고 새것 하나만 둔다
function keep(url, res) {
  return caches.open(BOX).then(function (box) {
    return box.delete(url, { ignoreSearch: true }).then(function () { return box.put(url, res); });
  });
}

// 처음 설치할 때 첫 화면과 거기에 쓰는 파일을 받아 둔다
self.addEventListener('install', function (e) {
  self.skipWaiting();
  e.waitUntil(fresh('./').then(function (res) {
    var copy = res.clone();
    return res.text().then(function (html) {
      var files = (html.match(/app\.(?:css|js)\?v=\d+/g) || []).concat('../assets/img/logo-white.png');
      return Promise.all([keep('./', copy)].concat(files.map(function (f) {
        return fresh(f).then(function (r) { if (r.ok) return keep(f, r); });
      })));
    });
  }));
});

self.addEventListener('activate', function (e) { e.waitUntil(self.clients.claim()); });

self.addEventListener('fetch', function (e) {
  var q = e.request;
  if (q.method !== 'GET' || q.headers.has('range') || new URL(q.url).origin !== self.location.origin) return;
  e.respondWith(fresh(q.url).then(function (res) {
    if (res.status === 200) e.waitUntil(keep(q.url, res.clone()));
    return res;
  }).catch(function () {
    return caches.open(BOX).then(function (box) {
      return box.match(q.url, { ignoreSearch: true }).then(function (r) {
        return r || (q.mode === 'navigate' ? box.match('./') : undefined) || Response.error();
      });
    });
  }));
});
