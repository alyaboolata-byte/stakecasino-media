export default async function handler(req, res) {
  if (req.method !== 'GET' && req.method !== 'POST') return res.status(405).json({ error: 'GET or POST required' });
  const key = 'b18d9f7a64c34f72a80625d39fd19c21';
  const sitemap = await fetch('https://stakecasino.media/sitemap.xml').then(r => r.text());
  const urls = [...sitemap.matchAll(/<loc>([^<]+)<\/loc>/g)].map(x => x[1]);
  const response = await fetch('https://api.indexnow.org/indexnow', {
    method: 'POST',
    headers: { 'content-type': 'application/json' },
    body: JSON.stringify({ host: 'stakecasino.media', key, keyLocation: `https://stakecasino.media/${key}.txt`, urlList: urls })
  });
  res.status(response.ok ? 200 : 502).json({ submitted: urls.length, indexNowStatus: response.status });
}
