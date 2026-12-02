"""Build the complete static site, then export it for GitHub Pages at repo root.

Python 3.11+, standard library only. No secrets or Amazon API keys required.
"""
from pathlib import Path
from urllib.parse import urlsplit
import html
import hashlib
import json
import re
import runpy
import shutil
import sys
from finder import build_finder, ROUTE
finder_preview = "--finder-preview" in sys.argv

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'dist'
settings = json.loads((ROOT / 'data/site-settings.json').read_text())
commerce = json.loads((ROOT / 'data/amazon-commerce.json').read_text())
search_config = json.loads((ROOT / 'data/search-services.json').read_text())
live = settings.get('public_launch', False)
base = settings['public_base_url'].rstrip('/')
parsed = urlsplit(base)
if parsed.scheme != 'https' or not parsed.netloc or parsed.path or parsed.query or parsed.fragment:
    raise ValueError('public_base_url must be an HTTPS origin without a path')
if live:
    for key in ['site_owner', 'contact_email']:
        if not settings.get(key):
            raise ValueError(f'Set {key} before public_launch')
    if (ROOT / 'CNAME').read_text().strip() != parsed.netloc:
        raise ValueError('CNAME must match public_base_url before public_launch')

active_count = 0
for pid, product in commerce['products'].items():
    if product.get('exact_listing_verified') and product.get('special_link'):
        dest = urlsplit(product['special_link'])
        if dest.scheme != 'https' or dest.hostname not in {'www.amazon.com', 'amazon.com', 'amzn.to'}:
            raise ValueError(f'{pid}: expected an HTTPS US Amazon Special Link')
        active_count += 1
active = bool(commerce.get('enrollment_verified') and (active_count or commerce.get('tracking_id')))

if OUT.exists():
    shutil.rmtree(OUT)
OUT.mkdir(exist_ok=True)
shutil.copytree(ROOT / 'assets', OUT / 'assets', dirs_exist_ok=True)
runpy.run_path(str(ROOT / 'build.py'), run_name='__main__')
routes = json.loads((ROOT / 'data/routes.json').read_text())

GUIDE_PATHS = {
    '/body-odor/', '/external-washes/', '/underarm-products/', '/odor-and-menopause/',
    '/gentle-care/', '/ingredient-labels/', '/probiotics/', '/probiotics/uro-capsules/',
    '/gummies-vs-capsules/', '/when-to-get-checked/', '/appointment-checklist/',
    '/reddit-recommendations/', '/our-method/', '/dry-itchy-skin/', '/persimmon-soap-check/',
    '/washes/vanicream-gentle-body-wash/', '/washes/dove-ultra-sensitive/',
    '/washes/love-wellness-ph-balanced-cleanser/', '/washes/mirai-persimmon-body-wash/',
    '/washes/mirai-unscented-bar/', '/washes/lume-unscented-wash/',
}
AUTHOR_BYLINE = 'By <a href="/about/">Ryan Moalemi</a>'

def add_author_byline(path, page):
    """Name the person responsible for a guide. No portrait: do not imply an AI image is the author."""
    if path not in GUIDE_PATHS or AUTHOR_BYLINE in page:
        return page
    byline = '<p class="byline">'+AUTHOR_BYLINE+'</p>'
    if '<p class="byline">' in page:
        return page.replace('<p class="byline">', '<p class="byline">'+AUTHOR_BYLINE+' · ', 1)
    # Keep an illustrative quote portrait attached to the quotation, not the byline.
    moved = re.sub(
        r'(<h1>.*?</h1>)(<figure class="portrait-quote\b.*?</figure>)',
        r'\1\2'+byline,
        page,
        count=1,
        flags=re.S,
    )
    if moved != page:
        return moved
    return re.sub(r'(<h1>.*?</h1>)', r'\1'+byline, page, count=1, flags=re.S)

def replace_article(page, title, dek, body):
    page = re.sub(r'<h1>.*?</h1>', f'<h1>{title}</h1>', page, count=1, flags=re.S)
    page = re.sub(r'<p class="dek">.*?</p>', f'<p class="dek">{dek}</p>', page, count=1, flags=re.S)
    return re.sub(r'<article class="article-body">.*?</article>', '<article class="article-body">'+body+'</article>', page, count=1, flags=re.S)

for route in routes:
    path = route['path']
    file = OUT / path.strip('/') / 'index.html'
    page = file.read_text()
    canonical = base + path
    tags = '<link rel="canonical" href="'+html.escape(canonical, quote=True)+'">'
    tags += '<meta property="og:url" content="'+html.escape(canonical, quote=True)+'">'
    tags += '<meta property="og:type" content="website"><meta property="og:site_name" content="Menopause Wash">'
    tags += '<meta name="twitter:card" content="summary">'
    for setting, name in [('google_site_verification', 'google-site-verification'), ('bing_site_verification', 'msvalidate.01')]:
        if search_config.get(setting):
            tags += '<meta name="'+name+'" content="'+html.escape(search_config[setting], quote=True)+'">'
    measurement_id = search_config.get('ga4_measurement_id')
    if live and not finder_preview and measurement_id and path != '/not-found/':
        if not re.fullmatch(r'G-[A-Z0-9]+', measurement_id):
            raise ValueError('Invalid GA4 measurement ID')
        tags += '<script async src="https://www.googletagmanager.com/gtag/js?id='+measurement_id+'"></script>'
        tags += '''<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('js', new Date());
gtag('config', '''+json.dumps(measurement_id)+''', {
  allow_google_signals: false,
  allow_ad_personalization_signals: false,
  page_location: window.location.origin + window.location.pathname,
  page_referrer: document.referrer ? document.referrer.split('?')[0].split('#')[0] : ''
});
</script>'''
    page = page.replace('</head>', tags+'</head>')
    if live and path != '/not-found/':
        page = page.replace('noindex,nofollow', 'index,follow')
        page = page.replace('Private editorial concept', 'Independent product comparisons')
        page = page.replace('private editorial concept for an independent information and product-comparison site', 'independent information and product-comparison site')
        page = page.replace('This preview does not earn commissions.', 'These search links do not earn commissions.')
        page = page.replace('This preview has no health questionnaire', 'This site has no health questionnaire')
        page = page.replace('Affiliate links inactive', 'Amazon search links')
        page = page.replace('The current draft was developed with AI-assisted research', 'These guides were developed with AI-assisted research')
        page = page.replace('They are included in this private concept for reference; public commercial reuse rights have not been confirmed.', 'They identify the products discussed and do not imply endorsement by the manufacturer.')
        page = page.replace('The current concept has no active affiliate tracking or verified program enrollment.', 'The current Amazon search links do not earn commissions.')
        page = page.replace('This concept reflects a targeted check', 'This site reflects a targeted check')
    if active:
        page = page.replace('Affiliate links inactive', 'Includes affiliate links').replace('Amazon search links</span>', 'Includes affiliate links</span>')
        page = page.replace('This preview uses Amazon search links. They do not currently earn a commission.', 'Some product links earn us a commission from qualifying purchases.')
        page = page.replace('The current concept has no active affiliate tracking or verified program enrollment.', 'Some product links earn a commission from qualifying purchases. See our affiliate disclosure for details.')
        page = page.replace('The current Amazon search links do not earn commissions.', 'Our Amazon links include affiliate tracking. We may earn a commission from qualifying purchases.')
        page = page.replace('They do not currently earn a commission.', 'We may earn a commission from qualifying purchases.')
        page = page.replace('This preview uses Amazon search links.', 'Our Amazon buttons open the individual product shown.')
    if path == '/affiliate-disclosure/':
        status = '<p>As an Amazon Associate I earn from qualifying purchases.</p><p>Some product links are affiliate links. If you buy through one of those links, we may receive a commission. The disclosure appears near shopping links as well as on this page.</p>' if active else '<p>The current buttons open ordinary Amazon searches. They do not currently earn a commission. Exact product affiliate links have not yet been connected.</p>'
        body = '<h2>How this site is funded</h2>'+status
        body += '<h2>How we choose products</h2><p>We use published product labels and source-linked community discussions. Commission rates do not determine our comparisons. We have not personally tested these products, and community experiences do not establish that a product treats menopause-related odor.</p>'
        body += '<h2>Before you buy</h2><p>Confirm the exact formula, size, seller and one-time purchase or subscription terms on Amazon. Prices, availability, shipping and returns are set by the seller.</p>'
        body += '<h2>Your choices</h2><p>You can use the guides without buying anything. A product comparison does not replace medical care for a new or persistent symptom.</p>'
        dek = 'Some links may earn us a commission from qualifying purchases.' if active else 'The current Amazon search links do not earn a commission.'
        page = replace_article(page, 'Amazon links and affiliate disclosure', dek, body)
        page = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="'+dek+'">', page)
        page = re.sub(r'<meta property="og:description" content="[^"]*">', '<meta property="og:description" content="'+dek+'">', page)
    if live and path == '/privacy/':
        owner = html.escape(settings['site_owner'])
        email = html.escape(settings['contact_email'], quote=True)
        body = '<h2>Who operates this site</h2><p>'+owner+' operates this website. For privacy questions, contact <a href="mailto:'+email+'">'+email+'</a>.</p>'
        body += '<h2>What these pages collect</h2><p>Finder answers and checklist selections stay in memory in the current browser tab. They are not submitted to us, analytics or advertising services. Reloading clears them. There is no email signup, account system or checkout.</p>'
        if search_config.get('ga4_measurement_id'):
            body += '<h2>Website analytics</h2><p>We use Google Analytics to understand which pages people read, how visitors find the site and which outbound links they click, including Amazon links. Google may use cookies and process browser, device and approximate location information to provide these reports. Google signals and advertising personalization are disabled in our site tag. We do not send names, email addresses or checklist answers to Analytics. URL query strings and fragments are removed from the page address sent by our tag.</p><p>You can restrict cookies or use tracking protection in your browser. Our analytics reports do not tell us what you purchase on Amazon.</p>'
        body += '<h2>Hosting and fonts</h2><p>GitHub Pages serves these static pages and may process standard request information such as IP addresses. See <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement">GitHub’s privacy statement</a>. The product finder serves fonts locally. Its separate, sandboxed Google Analytics frame counts generic visits, steps, completions and shopping clicks without questionnaire answers, product names, query strings or cookies. Global Privacy Control and Do Not Track disable finder measurement. These counts do not confirm Amazon purchases. Other pages use Google Fonts, which receives requests when your browser loads those fonts. See <a href="https://policies.google.com/privacy">Google’s privacy policy</a>.</p>'
        body += '<h2>Amazon and other links</h2><p>Product and research links take you to external sites with their own privacy practices. Amazon may use information from your visit and purchase under its privacy notice. Our affiliate links identify qualifying referrals. We do not receive your payment details or medical information.</p>'
        body += '<h2>Updates</h2><p>This notice describes the current site. We will update it if we add data collection or change how the site operates.</p>'
        page = replace_article(page, 'Privacy and your information', 'How these pages, the checklist and external links handle information.', body)
    social = []
    for key, label in [('pinterest_url','Pinterest'), ('reddit_url','Our Reddit community')]:
        if settings.get(key):
            url = settings[key]
            if urlsplit(url).scheme != 'https':
                raise ValueError('Social profile links must use HTTPS')
            social.append('<a href="'+html.escape(url,quote=True)+'">'+label+'</a>')
    if social:
        page = page.replace('<h4>Behind the guides</h4>', '<h4>Behind the guides</h4>'+''.join(social))
    page = page.replace('↗', '<svg class="external-arrow" viewBox="0 0 16 16" aria-hidden="true"><path d="M3 13 13 3M4 3h9v9" fill="none" stroke="currentColor" stroke-width="1.5"/></svg>')
    from journey import internalize_sources
    page = internalize_sources(page)
    page = add_author_byline(path, page)
    if path in {'/privacy/','/affiliate-disclosure/','/our-method/','/sources/'}:
        page = page.replace(' · Not clinically reviewed', '')
    # A new stylesheet URL prevents returning visitors from keeping an older layout.
    css_version = hashlib.sha256((ROOT / 'assets/site.css').read_bytes()).hexdigest()[:12]
    page = page.replace('href="/assets/site.css"', 'href="/assets/site.css?v='+css_version+'"')
    js_version = hashlib.sha256((ROOT / 'assets/site.js').read_bytes()).hexdigest()[:12]
    page = page.replace('src="/assets/site.js"', 'src="/assets/site.js?v='+js_version+'"')
    file.write_text(page)

if build_finder(OUT, finder_preview):
    routes.append(ROUTE)
    if not finder_preview:
        (ROOT / 'data/routes.json').write_text(json.dumps(routes, indent=2) + '\n')
(OUT / 'finder-routes.json').write_text(json.dumps(routes))
if finder_preview:
    for preview_page in OUT.rglob('*.html'):
        preview_page.write_text(preview_page.read_text().replace('index,follow', 'noindex,nofollow'))

(OUT / '404.html').write_text((OUT / 'not-found/index.html').read_text())
indexed = [x for x in routes if x['path'] != '/not-found/']
if live and not finder_preview:
    sitemap = '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join('<url><loc>'+html.escape(base+x['path'])+'</loc></url>' for x in indexed)+'</urlset>'
    (OUT / 'sitemap.xml').write_text(sitemap)
    (OUT / 'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'/sitemap.xml\n')
else:
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"/>')
    (OUT / 'robots.txt').write_text('User-agent: *\nDisallow: /\n')
search_config = json.loads((ROOT / 'data/search-services.json').read_text())
indexnow_key = search_config.get('indexnow_key')
if indexnow_key:
    if not re.fullmatch(r'[a-zA-Z0-9-]{8,128}', indexnow_key):
        raise ValueError('Invalid IndexNow key format')
    (OUT / (indexnow_key + '.txt')).write_text(indexnow_key, encoding='utf-8')

(OUT / '.nojekyll').touch()
shutil.copy2(ROOT / 'CNAME', OUT / 'CNAME')
from amazon_audit import audit_site
audit_site(OUT)
if not finder_preview:
    for file in OUT.rglob('*'):
        if file.is_file() and file.name != 'finder-routes.json':
            dest = ROOT / file.relative_to(OUT)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(file, dest)
print(f'Built {len(routes)} pages. Finder preview: {finder_preview}. Exported to repository root: {not finder_preview}.')
