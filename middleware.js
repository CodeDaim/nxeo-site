// Gegenereerd door site/agents.py bij het bouwen; niet met de hand aanpassen.
// Een agent die om Markdown vraagt (Accept: text/markdown) krijgt de index.md van de pagina;
// bestaat de pagina niet, dan een Markdown 404. Alle andere bezoekers gaan ongewijzigd door.
export const config = { matcher: ['/((?!assets/|api/|_vercel/|favicon).*)'] };

const PAGES = new Set(["/en/", "/en/about/", "/en/blog/", "/en/blog/ai-says-something-wrong-about-my-company/", "/en/blog/ai-visibility-diy-agency-or-software/", "/en/blog/an-faq-page-ai-can-quote/", "/en/blog/claude-uses-brave-to-find-your-company/", "/en/blog/gemini-does-not-mention-my-company/", "/en/blog/getting-found-locally-in-ai/", "/en/blog/getting-into-google-ai-overviews/", "/en/blog/getting-mentioned-in-microsoft-copilot/", "/en/blog/getting-mentioned-in-perplexity/", "/en/blog/how-chatgpt-decides-which-companies-to-mention/", "/en/blog/how-long-until-ai-mentions-your-company/", "/en/blog/how-to-get-mentioned-by-ai/", "/en/blog/if-ai-does-not-mention-your-company-you-do-not-exist/", "/en/blog/is-chatgpt-the-google-of-2026/", "/en/blog/is-my-company-mentioned-in-ai/", "/en/blog/more-leads-from-your-website-with-better-findability/", "/en/blog/reviews-and-mentions-why-ai-trusts-others/", "/en/blog/strengthen-my-position-on-google/", "/en/blog/what-is-geo-and-how-does-it-differ-from-seo/", "/en/blog/what-is-nxeo/", "/en/blog/what-questions-do-customers-ask-ai/", "/en/blog/why-am-i-not-in-ai-recommendations/", "/en/blog/wordpress-checklist-readable-for-ai/", "/en/blog/your-competitor-is-mentioned-in-chatgpt/", "/en/book-a-call/", "/en/careers/", "/en/contact/", "/en/faq/", "/en/for/", "/en/for/accountants/", "/en/for/builders/", "/en/for/carpenters/", "/en/for/dentists/", "/en/for/estate-agents/", "/en/for/gardeners/", "/en/for/hairdressers/", "/en/for/lawyers/", "/en/for/painters/", "/en/for/physiotherapists/", "/en/for/plumbers/", "/en/for/restaurants/", "/en/free-check/", "/en/get-started/", "/en/knowledge-base/", "/en/knowledge-base/glossary/", "/en/partners/", "/en/pricing/", "/en/privacy/", "/en/sitemap/", "/en/website-walkthrough/", "/en/works-with/", "/en/works-with/ai-built-website/", "/en/works-with/coded-website/", "/en/works-with/custom/", "/en/works-with/framer/", "/en/works-with/shopify/", "/en/works-with/webflow/", "/en/works-with/website-builders/", "/en/works-with/wix/", "/en/works-with/wordpress/", "/nl/", "/nl/blog/", "/nl/blog/ai-presence-monitoring-voor-en-nadelen/", "/nl/blog/ai-zegt-iets-verkeerds-over-mijn-bedrijf/", "/nl/blog/ai-zichtbaarheid-audit-aanvragen/", "/nl/blog/ai-zichtbaarheid-verbeteren-chatgpt-noemt-je-niet/", "/nl/blog/ai-zichtbaarheid-verbeteren-lessen-uit-de-praktijk/", "/nl/blog/ai-zichtbaarheid-zelf-doen-bureau-of-software/", "/nl/blog/als-ai-jouw-bedrijf-niet-noemt-besta-je-niet/", "/nl/blog/claude-gebruikt-brave-om-jouw-bedrijf-te-vinden/", "/nl/blog/contentmarketing-voor-het-mkb-controlelijst/", "/nl/blog/contentmarketing-voor-het-mkb-vier-aanpakken/", "/nl/blog/digitale-zichtbaarheid-meten-en-verbeteren-stappenplan/", "/nl/blog/gemini-noemt-mijn-bedrijf-niet/", "/nl/blog/genoemd-worden-in-google-ai-overzichten/", "/nl/blog/genoemd-worden-in-microsoft-copilot/", "/nl/blog/genoemd-worden-in-perplexity/", "/nl/blog/gevonden-worden-in-chatgpt-techniek-bronnen-meting/", "/nl/blog/gevonden-worden-in-chatgpt-wanneer-loont-het/", "/nl/blog/google-bedrijfsprofiel-optimaliseren-90-dagenplan/", "/nl/blog/hoe-chatgpt-bepaalt-welke-bedrijven-het-noemt/", "/nl/blog/hoe-lang-duurt-het-voordat-ai-je-bedrijf-noemt/", "/nl/blog/hoe-word-je-genoemd-door-ai/", "/nl/blog/in-de-ai-overzichten-van-google-komen/", "/nl/blog/is-chatgpt-de-google-van-2026/", "/nl/blog/je-concurrent-wordt-wel-genoemd-in-chatgpt/", "/nl/blog/korte-contentcyclus-beter-dan-maandplanning-2/", "/nl/blog/lokaal-gevonden-worden-in-ai/", "/nl/blog/lokale-seo-drie-misverstanden/", "/nl/blog/meer-klanten-via-google-checklist-mkb/", "/nl/blog/meer-klanten-via-google-routes-en-meetplan/", "/nl/blog/meer-leads-uit-je-website-met-betere-vindbaarheid/", "/nl/blog/mijn-bedrijf-genoemd-in-ai/", "/nl/blog/mijn-positie-versterken-op-google/", "/nl/blog/online-marketing-mkb-controlelijst-kanalen-meting-ai/", "/nl/blog/reviews-en-vermeldingen-waarom-ai-op-anderen-vertrouwt/", "/nl/blog/search-engine-presence-management-2/", "/nl/blog/seo-of-google-ads-advertenties-als-test/", "/nl/blog/seo-uitbesteden-meetsysteem-geen-blogs/", "/nl/blog/seo-voor-mkb-lagen-techniek-ai-antwoorden/", "/nl/blog/seo-voor-mkb-plan-per-maand/", "/nl/blog/veelgestelde-vragen-pagina-die-ai-kan-citeren/", "/nl/blog/vindbaarheid-website-verbeteren-checklist/", "/nl/blog/vindbaarheid-website-verbeteren-vier-routes/", "/nl/blog/waarom-sta-ik-niet-in-de-aanbevelingen-van-ai/", "/nl/blog/wat-is-geo-en-wat-is-het-verschil-met-seo/", "/nl/blog/wat-is-nxeo/", "/nl/blog/welke-vragen-stellen-klanten-aan-ai/", "/nl/blog/wordpress-controlelijst-vindbaar-voor-ai/", "/nl/contact/", "/nl/kennisbank/", "/nl/kennisbank/begrippen/", "/nl/nulmeting/", "/nl/over/", "/nl/partners/", "/nl/plan-een-gesprek/", "/nl/prijzen/", "/nl/privacy/", "/nl/sitemap/", "/nl/start/", "/nl/veelgestelde-vragen/", "/nl/voor/", "/nl/voor/aannemers/", "/nl/voor/accountants/", "/nl/voor/advocaten/", "/nl/voor/fysiotherapeuten/", "/nl/voor/hoveniers/", "/nl/voor/kappers/", "/nl/voor/loodgieters/", "/nl/voor/makelaars/", "/nl/voor/restaurants/", "/nl/voor/schilders/", "/nl/voor/tandartsen/", "/nl/voor/timmermannen/", "/nl/website-doorlopen/", "/nl/werken-bij/", "/nl/werkt-met/", "/nl/werkt-met/ai-website/", "/nl/werkt-met/framer/", "/nl/werkt-met/gecodeerde-website/", "/nl/werkt-met/maatwerk/", "/nl/werkt-met/shopify/", "/nl/werkt-met/webflow/", "/nl/werkt-met/websitebouwers/", "/nl/werkt-met/wix/", "/nl/werkt-met/wordpress/"]);
const LANGS = ["nl", "en"];
const NOT_FOUND = "# Page not found\n\nThis page does not exist on nxeo.io (HTTP 404).\n\n- Overview of the site for agents: https://nxeo.io/llms.txt\n- All pages: https://nxeo.io/sitemap.xml\n- Home: https://nxeo.io/en/ (English) or https://nxeo.io/nl/ (Nederlands)\n";

export function wantsMarkdown(accept) {
  // text/markdown moet genoemd zijn en niet met q=0 zijn uitgesloten
  return (accept || '').split(',').some((part) => {
    const [type, ...params] = part.trim().toLowerCase().split(';').map((s) => s.trim());
    if (type !== 'text/markdown') return false;
    const q = params.find((p) => p.startsWith('q='));
    return !q || parseFloat(q.slice(2)) > 0;
  });
}

export default function middleware(request) {
  if (!wantsMarkdown(request.headers.get('accept'))) return;
  const url = new URL(request.url);
  let path = url.pathname;
  if (path === '/') {
    const pref = (request.headers.get('accept-language') || '').toLowerCase().split(',').map((s) => s.trim().slice(0, 2));
    path = '/' + (pref.find((l) => LANGS.includes(l)) || LANGS[0]) + '/';
  }
  if (path.endsWith('/index.md')) path = path.slice(0, -8);
  if (!path.endsWith('/')) {
    if (/\.[a-z0-9]+$/i.test(path)) return;   // bestanden zoals /llms.txt of /sitemap.xml
    path += '/';
  }
  if (PAGES.has(path)) {
    return new Response(null, {
      headers: {
        'x-middleware-rewrite': new URL(path + 'index.md', url).toString(),
        'content-type': 'text/markdown; charset=utf-8',
        vary: 'Accept',
      },
    });
  }
  return new Response(NOT_FOUND, {
    status: 404,
    headers: { 'content-type': 'text/markdown; charset=utf-8', vary: 'Accept', 'cache-control': 'public, max-age=0, must-revalidate' },
  });
}
