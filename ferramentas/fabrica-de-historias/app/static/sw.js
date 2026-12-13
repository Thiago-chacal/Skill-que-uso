// Fábrica de Histórias — cache da casca do app (a geração precisa do servidor)
const CACHE = "fabrica-v3-qa";
const CASCA = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png"];
self.addEventListener("install", e => e.waitUntil(
  caches.open(CACHE).then(c => c.addAll(CASCA)).then(() => self.skipWaiting())));
self.addEventListener("activate", e => e.waitUntil(
  caches.keys()
    .then(chaves => Promise.all(chaves.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim())));
self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (url.pathname.startsWith("/api/") || url.pathname.startsWith("/output/")) return; // sempre rede
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok && e.request.method === "GET") {
      const copia = r.clone();
      caches.open(CACHE).then(c => c.put(e.request, copia));
    }
    return r;
  }).catch(async () => (await caches.match(e.request)) ||
    (e.request.mode === "navigate" ? caches.match("index.html") : Response.error())));
});
