// Puente de inicio de sesión (GitHub) para el panel Decap. Variables: GITHUB_CLIENT_ID, GITHUB_CLIENT_SECRET
export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    if (url.pathname === '/auth') {
      const p = new URLSearchParams({ client_id: env.GITHUB_CLIENT_ID, scope: 'repo', redirect_uri: url.origin + '/callback' });
      return Response.redirect('https://github.com/login/oauth/authorize?' + p, 302);
    }
    if (url.pathname === '/callback') {
      const r = await fetch('https://github.com/login/oauth/access_token', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Accept: 'application/json' },
        body: JSON.stringify({ client_id: env.GITHUB_CLIENT_ID, client_secret: env.GITHUB_CLIENT_SECRET, code: url.searchParams.get('code') })
      });
      const d = await r.json();
      const ok = !!d.access_token;
      const msg = 'authorization:github:' + (ok ? 'success' : 'error') + ':' + JSON.stringify(ok ? { token: d.access_token, provider: 'github' } : d);
      return new Response(`<!doctype html><script>
(function(){function rx(e){window.opener.postMessage(${JSON.stringify(msg)},e.origin);window.removeEventListener('message',rx,false)}
window.addEventListener('message',rx,false);window.opener.postMessage('authorizing:github','*')})()
</script>`, { headers: { 'Content-Type': 'text/html' } });
    }
    return new Response('Puente de inicio de sesión de RM', { status: 200 });
  }
};
