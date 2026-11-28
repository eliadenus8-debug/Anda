/* 안다 비서실 — 서비스 워커
   홈 화면 앱 설치 조건 + 오프라인 열람용. HTML은 항상 네트워크 우선이라
   업데이트하면 바로 새 화면이 뜨고, 인터넷이 없을 때만 캐시를 씁니다. */
var CACHE = 'anda-office-v5';
var ASSETS = ['./', './index.html', './manifest.json', './icon-192.png', './icon-512.png'];

self.addEventListener('install', function (e) {
  e.waitUntil(
    caches.open(CACHE)
      .then(function (c) { return c.addAll(ASSETS); })
      .catch(function () {})
      .then(function () { return self.skipWaiting(); })
  );
});

self.addEventListener('activate', function (e) {
  e.waitUntil(
    caches.keys()
      .then(function (keys) {
        return Promise.all(keys.map(function (k) { return k === CACHE ? null : caches.delete(k); }));
      })
      .then(function () { return self.clients.claim(); })
  );
});

self.addEventListener('fetch', function (e) {
  var req = e.request;
  if (req.method !== 'GET') return;
  var url;
  try { url = new URL(req.url); } catch (err) { return; }
  if (url.origin !== self.location.origin) return;

  /* 화면(HTML): 네트워크 우선 → 실패하면 캐시 */
  if (req.mode === 'navigate') {
    e.respondWith(
      fetch(req, { cache: 'no-store' })
        .then(function (res) {
          var cp = res.clone();
          caches.open(CACHE).then(function (c) { c.put('./index.html', cp); });
          return res;
        })
        .catch(function () { return caches.match('./index.html'); })
    );
    return;
  }

  /* 아이콘·manifest 등: 캐시 먼저 보여주고 뒤에서 갱신 */
  e.respondWith(
    caches.match(req).then(function (hit) {
      var net = fetch(req)
        .then(function (res) {
          if (res && res.ok) {
            var cp = res.clone();
            caches.open(CACHE).then(function (c) { c.put(req, cp); });
          }
          return res;
        })
        .catch(function () { return hit; });
      return hit || net;
    })
  );
});
