// hillo.co.za/home/* is served from the separate Hillo Home Pages project (its repo is private).
// This function only forwards requests; the page and its 3D engine are not in this repo.
const ORIGIN = 'https://hillo-home.pages.dev', BASE = '/safe';      // the live page is the safe-to-launch Hillo Away (no alarm, cameras or doorbell); Kev chose it 23 Dec

export async function onRequest({ request }) {
  const url = new URL(request.url);
  if (url.pathname === '/home') return Response.redirect(url.origin + '/home/' + url.search, 301);
  const path = url.pathname.replace(/^\/home/, '') || '/';
  const upstream = await fetch(ORIGIN + BASE + path + url.search, {
    method: request.method,
    headers: { 'Accept': request.headers.get('Accept') || '*/*', 'Accept-Encoding': request.headers.get('Accept-Encoding') || '' },
    redirect: 'manual',
  });
  const res = new Response(upstream.body, upstream);
  res.headers.delete('x-robots-tag');      // pages.dev previews send noindex; the real page should be indexable
  return res;
}
