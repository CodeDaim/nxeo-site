#!/usr/bin/env python3
"""Tests voor de onderdelen voor AI agents: Markdown per pagina, llms.txt, middleware en de doorverwijzing van /.

    python3 tools/test_agent_ready.py                 # controleert de gebouwde site (site/dist) en de middleware
    python3 tools/test_agent_ready.py https://nxeo.io # ook de echte site, met curl

Bouw eerst:  cd site && python3 build.py
"""
import json, os, re, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(ROOT, 'site', 'dist')
LIVE = sys.argv.pop(1) if len(sys.argv) > 1 and sys.argv[1].startswith('http') else None


class Build(unittest.TestCase):
    def test_markdown_next_to_every_page(self):
        missing = []
        for root, _, files in os.walk(DIST):
            if 'index.html' in files and root != DIST and '/assets' not in root:
                md = os.path.join(root, 'index.md')
                if not os.path.exists(md) or os.path.getsize(md) < 200:
                    missing.append(root)
        self.assertEqual(missing, [])

    def test_markdown_has_no_html_or_scripts(self):
        for rel in ('nl/index.md', 'en/index.md', 'nl/prijzen/index.md', 'en/blog/is-my-company-mentioned-in-ai/index.md'):
            t = open(os.path.join(DIST, rel)).read()
            self.assertTrue(t.startswith('# '), rel)
            self.assertIn('Source: https://nxeo.io/', t)
            self.assertNotRegex(t, r'<(script|style|div|span|svg)\b', rel)
            self.assertGreater(len(t), 1500, rel)

    def test_llms_txt_format(self):
        t = open(os.path.join(DIST, 'llms.txt')).read()
        lines = t.split('\n')
        self.assertTrue(lines[0].startswith('# NXEO'))
        self.assertTrue(any(l.startswith('> ') for l in lines[:4]), 'samenvatting als citaat bovenaan')
        self.assertIn('## When to use NXEO', t)
        links = re.findall(r'\]\((https://nxeo\.io/[^)]*)\)', t)
        self.assertGreater(len(links), 20)
        for u in links:   # elke link wijst naar een bestand dat bestaat
            if u.endswith('/sitemap.xml'):
                continue
            self.assertTrue(os.path.exists(os.path.join(DIST, u[len('https://nxeo.io/'):])), u)

    def test_organization_schema_complete(self):
        doc = open(os.path.join(DIST, 'nl', 'index.html')).read()
        org = [json.loads(b) for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', doc, re.S)]
        org = [o for o in org if o.get('@type') == 'Organization'][0]
        self.assertEqual(org['address']['@type'], 'PostalAddress')
        self.assertTrue(all(c.get('email') and c.get('contactType') for c in org['contactPoint']))

    def test_homepage_head(self):
        for lang in ('nl', 'en'):
            doc = open(os.path.join(DIST, lang, 'index.html')).read()
            self.assertNotRegex(doc, r'<meta name="robots"[^>]*noindex')
            for tag in ('<link rel="canonical"', '<meta property="og:image"', '<meta property="og:type"', '<html class="at-top" lang="%s"' % lang):
                self.assertIn(tag, doc)

    def test_root_is_a_real_redirect(self):
        v = json.load(open(os.path.join(ROOT, 'vercel.json')))
        root = [r for r in v['redirects'] if r['source'] == '/']
        self.assertEqual([r['destination'] for r in root], ['/en/', '/nl/'])
        self.assertTrue(all(r['permanent'] is False for r in root))
        self.assertTrue(any(h['key'] == 'Vary' and h['value'] == 'Accept' for r in v['headers'] for h in r['headers']))


NODE_TEST = r'''
const fs = require('fs');
const src = fs.readFileSync(process.argv[1], 'utf8');
import('data:text/javascript,' + encodeURIComponent(src)).then(async (m) => {
  const run = (path, headers) => m.default(new Request('https://nxeo.io' + path, { headers }));
  const out = {};
  const md = { accept: 'text/markdown' };
  const r1 = run('/nl/prijzen/', md);
  out.rewrite = r1 && r1.headers.get('x-middleware-rewrite');
  out.rewriteType = r1 && r1.headers.get('content-type');
  out.rewriteVary = r1 && r1.headers.get('vary');
  out.noSlash = run('/nl/prijzen', md).headers.get('x-middleware-rewrite');
  out.rootEn = run('/', { accept: 'text/markdown', 'accept-language': 'en-GB,en;q=0.9' }).headers.get('x-middleware-rewrite');
  out.rootNl = run('/', md).headers.get('x-middleware-rewrite');
  const r404 = run('/bestaat-niet/', md);
  out.nfStatus = r404.status; out.nfType = r404.headers.get('content-type'); out.nfBody = await r404.text();
  out.html = run('/nl/prijzen/', { accept: 'text/html,application/xhtml+xml,*/*;q=0.8' }) === undefined;
  out.none = run('/nl/prijzen/', {}) === undefined;
  out.qZero = run('/nl/prijzen/', { accept: 'text/html, text/markdown;q=0' }) === undefined;
  out.file = run('/llms.txt', md) === undefined;
  console.log(JSON.stringify(out));
});
'''


class Middleware(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        r = subprocess.run(['node', '-e', NODE_TEST, os.path.join(ROOT, 'middleware.js')], capture_output=True, text=True)
        assert r.returncode == 0, r.stderr
        cls.o = json.loads(r.stdout)

    def test_markdown_rewrite(self):
        self.assertEqual(self.o['rewrite'], 'https://nxeo.io/nl/prijzen/index.md')
        self.assertEqual(self.o['rewriteType'], 'text/markdown; charset=utf-8')
        self.assertEqual(self.o['rewriteVary'], 'Accept')
        self.assertEqual(self.o['noSlash'], 'https://nxeo.io/nl/prijzen/index.md')

    def test_root_follows_language(self):
        self.assertEqual(self.o['rootEn'], 'https://nxeo.io/en/index.md')
        self.assertEqual(self.o['rootNl'], 'https://nxeo.io/nl/index.md')

    def test_markdown_404(self):
        self.assertEqual(self.o['nfStatus'], 404)
        self.assertEqual(self.o['nfType'], 'text/markdown; charset=utf-8')
        self.assertIn('llms.txt', self.o['nfBody'])
        self.assertGreater(len(self.o['nfBody']), 20)

    def test_browsers_untouched(self):
        self.assertTrue(self.o['html'] and self.o['none'] and self.o['qZero'] and self.o['file'])


@unittest.skipUnless(LIVE, 'geef een adres mee om de echte site te testen')
class Live(unittest.TestCase):
    def curl(self, path, *args):
        r = subprocess.run(['curl', '-sS', '-i', *args, LIVE.rstrip('/') + path], capture_output=True, text=True, timeout=60)
        blocks = re.split(r'\r?\n\r?\n', r.stdout)
        heads = [b for b in blocks if re.match(r'HTTP/\S+ \d{3}', b) and 'Connection Established' not in b]
        head = heads[-1] if heads else ''
        body = r.stdout.split(head, 1)[-1].lstrip('\r\n') if head else r.stdout
        status = int(re.match(r'HTTP/\S+ (\d{3})', head).group(1)) if head else 0
        h = {k.lower(): v.strip() for k, v in re.findall(r'^([\w-]+):\s*(.*)$', head, re.M)}
        return status, h, body

    def test_root_redirects(self):
        s, h, _ = self.curl('/', '-I')
        self.assertIn(s, (301, 302, 307, 308))
        self.assertTrue(h.get('location', '').endswith(('/nl/', '/en/')))

    def test_markdown_homepage(self):
        s, h, b = self.curl('/', '-L', '-H', 'Accept: text/markdown')
        self.assertEqual(s, 200)
        self.assertTrue(h.get('content-type', '').startswith('text/markdown'))
        self.assertIn('Accept', h.get('vary', ''))
        self.assertTrue(b.startswith('# '))

    def test_html_homepage(self):
        s, h, b = self.curl('/', '-L', '-H', 'Accept: text/html')
        self.assertEqual(s, 200)
        self.assertTrue(h.get('content-type', '').startswith('text/html'))
        self.assertIn('<html', b)

    def test_markdown_404(self):
        s, h, b = self.curl('/__bestaat-niet-test/', '-L', '-H', 'Accept: text/markdown')
        self.assertEqual(s, 404)
        self.assertTrue(h.get('content-type', '').startswith('text/markdown'))
        self.assertIn('llms.txt', b)

    def test_llms_txt(self):
        s, h, b = self.curl('/llms.txt')
        self.assertEqual(s, 200)
        self.assertIn('## When to use NXEO', b)


if __name__ == '__main__':
    unittest.main(verbosity=2)
