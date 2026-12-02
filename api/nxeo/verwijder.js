// NXEO meldt hier dat een artikel is verwijderd. Het verdwijnt van de site bij de volgende sync.
module.exports = (req, res) => {
  res.setHeader('Cache-Control', 'no-store');
  res.setHeader('x-nxeo-webhook-ready', '1');
  if (req.method === 'HEAD' || req.method === 'GET' || req.method === 'OPTIONS') return res.status(200).end();
  if (req.method === 'POST' || req.method === 'DELETE') return res.status(200).json({ success: true });
  res.setHeader('Allow', 'HEAD, POST, DELETE');
  return res.status(405).json({ success: false });
};
