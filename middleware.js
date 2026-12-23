// Paroles vārti prezentācijai „Kur pazuda laiks?” (Blizzard bildes, tikai vakara viesiem).
// Lietotājvārds jebkurš, parole: tā, kuras SHA-256 ir zemāk.
export const config = { matcher: ['/laiks', '/laiks/:path*'] };

const HASH = 'cfa599f70becfa3b57729925dbb70b6b6bf04c027ae36cdeaff1652ae835c1ac';

async function sha256(text) {
  const buf = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(text));
  return [...new Uint8Array(buf)].map(b => b.toString(16).padStart(2, '0')).join('');
}

export default async function middleware(request) {
  const auth = request.headers.get('authorization') || '';
  if (auth.startsWith('Basic ')) {
    try {
      const decoded = atob(auth.slice(6));
      const pass = decoded.slice(decoded.indexOf(':') + 1);
      if ((await sha256(pass.trim().toLowerCase())) === HASH) return;
    } catch (_) {}
  }
  return new Response('Šim stāstam vajag paroli.', {
    status: 401,
    headers: { 'WWW-Authenticate': 'Basic realm="Kur pazuda laiks", charset="UTF-8"', 'Content-Type': 'text/plain; charset=utf-8' },
  });
}
