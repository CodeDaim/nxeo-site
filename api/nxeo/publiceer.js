// Ontvanger voor het NXEO-platform.
// NXEO meldt hier dat er een artikel is gepubliceerd of verwijderd. We slaan niets op uit het verzoek:
// de inhoud komt altijd uit de openbare bron, via tools/nxeo-sync.py (elk uur, zie .github/workflows/nxeo-blogs.yml).
const SLUG = /^[a-z0-9]+(?:-[a-z0-9]+)*$/;

module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('x-nxeo-webhook-ready', '1');
  if (req.method === 'HEAD' || req.method === 'GET' || req.method === 'OPTIONS') return res.status(200).end();
  if (req.method === 'DELETE') return res.status(200).json({ success: true });
  if (req.method !== 'POST') { res.setHeader('Allow', 'HEAD, GET, POST, DELETE'); return res.status(405).json({ success: false }); }
  let b = req.body;
  if (typeof b === 'string') { try { b = JSON.parse(b); } catch (e) { b = null; } }
  if (!b || typeof b !== 'object') return res.status(400).json({ success: false, error: 'json verwacht' });
  const slug = typeof b.slug === 'string' ? b.slug.trim().toLowerCase() : '';
  if (b.dry_run === true || slug.startsWith('nxeo-connection-probe')) return res.status(200).json({ success: true });
  if (!SLUG.test(slug) || slug.length > 200) return res.status(400).json({ success: false, error: 'ongeldige slug' });
  return res.status(200).json({ success: true, id: slug, url: 'https://nxeo.io/nl/blog/' + slug + '/' });
};
