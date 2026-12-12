"""Public information pages and search metadata for the static build."""
from html import escape, unescape
from pathlib import Path
import re
from xml.etree.ElementTree import Element, SubElement, ElementTree
from site_chrome import ActivityCatalog, apply, clean_title

ORIGIN = 'https://minaplaylab.com'
PAGES = {
 'contact': ('Contact Mina Play Lab', '''<p>Parents, teachers, and adult visitors can email <a href="mailto:contact@minaplaylab.com">contact@minaplaylab.com</a> with questions, corrections, accessibility concerns, or privacy requests.</p><h2>Help us find the issue</h2><p>Include the page address, the activity name, and a short description of what happened. If reporting a learning-content error, tell us which question or explanation needs review.</p><h2>Keep personal information private</h2><p>Children should ask a parent or trusted adult to contact us. Please do not send children’s full names, school details, passwords, identity documents, or private learning records. Remove personal details from screenshots before sending them.</p><p>Email is handled by the configured email provider and is not part of the browser-only activity storage.</p>'''),
 'about': ('About Mina Play Lab', '''<p>Mina Play Lab brings together browser-based learning activities and curated educational resources. Explore vocabulary, spelling, science, social studies, math, Chinese characters, and creative play.</p><h2>Learn by trying</h2><p>Start with an activity, try an answer, and use the explanation to explore your thinking. Activities are practice resources, not formal assessments or a complete school curriculum.</p><h2>Free browser learning</h2><p>No account is required. Some activities save progress or edits on your device. Resources from other publishers open on their own websites and may have separate access requirements.</p><h2>Our resource collections</h2><p>Links to outside publishers are provided for exploration. Mina Play Lab is not affiliated with or endorsed by those publishers. Their names, materials, and services belong to their respective owners.</p>'''),
 'parents-and-teachers': ('For parents and teachers', '''<p>Use Mina Play Lab for short practice sessions, a discussion starter, or an extension to a lesson. Choose an activity by topic and preview it before using it with children.</p><h2>A simple learning routine</h2><ol><li>Choose one skill or topic and discuss what the learner already knows.</li><li>Try a few questions or one activity together.</li><li>Ask the learner to explain an answer and review the feedback.</li><li>Revisit difficult ideas later, without pressure to achieve a perfect score.</li></ol><h2>Audio and accessibility</h2><p>Spelling activities use your device’s speech features when available. Voice quality and pronunciation vary; check the sound and voice before starting. Use keyboard Tab to move between controls, Enter or Space to activate buttons, and your browser’s zoom controls for larger text.</p><h2>Progress and shared devices</h2><p>Saved activity data belongs to the browser, not an account. Different children using the same browser may share saved progress. Clearing site data can remove it. Use the <a href="/backups.html">backup tool</a> for the data it supports; it does not necessarily include every quiz or activity.</p><h2>Outside resources</h2><p>Resource collections link to external websites, dictionary services, and video searches. Review destinations and supervise children when leaving this site. External content and availability can change.</p>'''),
 'privacy': ('Privacy and browser storage', '''<p>Last updated: December 10, 2026.</p><p>This notice describes the current public browser edition of Mina Play Lab. It does not describe external websites linked from our resource collections.</p><h2>Accounts and information you enter</h2><p>This edition does not require an account or offer public profiles, messaging, or a central learner database. Do not enter names, contact details, school details, or other sensitive information into vocabulary notes or activities.</p><h2>Data saved on your device</h2><p>Activities may use localStorage and IndexedDB to save progress, settings, vocabulary edits, and creations in your browser. These records do not automatically sync to another device. Anyone using the same browser profile may be able to access them. Clear this website’s data in your browser settings to remove them; this may permanently delete progress. Backup files you download may contain notes or other entered content: keep them private.</p><h2>Hosting and technical requests</h2><p>Cloudflare hosts this website. Loading a page sends technical information such as your IP address, browser information, and requested URL to the hosting provider, which may process logs for delivery and security. See <a href="https://www.cloudflare.com/privacypolicy/">Cloudflare’s privacy policy</a>.</p><h2>External services</h2><p>Some pages load fonts, styling, or libraries from Google Fonts, Tailwind’s CDN, and cdnjs. Vocabulary tools may send a selected word to api.dictionaryapi.dev to request a definition. Such requests disclose technical connection information to those providers. Speech playback uses your browser or device’s speech service; processing depends on the voice and device settings.</p><p>External dictionary, curriculum, and video links lead to services with their own privacy practices. A video search may include the search term in the destination URL. Adults should review external services before children use them.</p><h2>Advertising and analytics</h2><p>The current source build does not include advertising code or a dedicated audience-analytics integration. If advertising or tracking is introduced, this notice and any required privacy controls must be updated before those services are enabled.</p><h2>Children and privacy questions</h2><p>The activities are intended for learning, including use by children with adult guidance. This site does not ask children to submit personal information. Parents should supervise external links and avoid putting personal information in saved content. Use the contact option linked in the site footer when available for privacy questions or concerns.</p>'''),
}

CSS = '''body{margin:0;background:#f3f7e9;color:#294335;font:1rem/1.75 system-ui,sans-serif}header,main,footer{max-width:850px;margin:auto;padding:24px}header a{font-weight:750}main{background:#fffef9;border-radius:20px}h1{font:600 clamp(2rem,5vw,3rem)/1.2 Georgia,serif}h2{line-height:1.3;margin-top:2rem}a{color:#315c37}a:focus-visible{outline:3px solid #ad800a;outline-offset:4px}footer{display:flex;gap:18px;flex-wrap:wrap}'''

def prepare(out):
    for slug, (title, content) in PAGES.items():
        (out / (slug+'.html')).write_text(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{title}</title><style>{CSS}</style></head><body><header><a href="/">🌻 Mina Play Lab</a></header><main><h1>{title}</h1>{content}</main></body></html>', encoding='utf-8')
    home = (out/'index.html').read_text(encoding='utf-8')
    categories = re.findall(r'<section class="category-section" id="([^"]+)"', home)
    catalog=ActivityCatalog(); catalog.feed(home)
    labels={c:unescape(re.search(r'id="'+c+r'-title">([^<]+)',home)[1]) for c in categories}
    for category in categories:
        page = re.sub(r'(<section class="category-section" id="([^"]+)"[^>]*)(>)', lambda m:m[1]+(' hidden' if m[2]!=category else '')+m[3],home)
        page=page.replace('<head>','<head><base href="/">',1)
        label=re.search(r'id="'+category+r'-title">([^<]+)',home)[1]
        page=re.sub(r'<title>.*?</title>',f'<title>{label} · Mina Play Lab</title>',page,count=1)
        page=re.sub(r'<meta name="description"[^>]*>',f'<meta name="description" content="Explore {escape(label,quote=True)} activities and resources at Mina Play Lab.">',page,count=1)
        target=out/'categories'/category/'index.html';target.parent.mkdir(parents=True,exist_ok=True);target.write_text(page,encoding='utf-8')
    titles={p.relative_to(out).as_posix():clean_title(p.read_text(encoding='utf-8-sig')) for p in out.rglob('*.html')}
    urls=[]
    for path in sorted(out.rglob('*.html')):
        rel=path.relative_to(out).as_posix()
        route='/' if rel=='index.html' else '/'+(rel[:-10] if rel.endswith('/index.html') else rel)
        if route.endswith('.html'):
            route=route[:-5]
        canonical=ORIGIN+route
        text=path.read_text(encoding='utf-8-sig')
        # Older resource indexes omit explicit head tags. Normalize them so
        # metadata is included consistently rather than silently skipped.
        if '</head>' not in text.lower():
            text=re.sub(r'(<html\b[^>]*>)',r'\1<head>',text,count=1,flags=re.I)
            if re.search(r'<body\b',text,re.I):
                text=re.sub(r'(<body\b)',r'</head>\1',text,count=1,flags=re.I)
            else:
                text=text.replace('</style>','</style></head><body>',1)
        title=re.search(r'<title>(.*?)</title>',text,re.S)
        description=(title[1] if title else 'Mina Play Lab')+' — browser learning activities and educational resources.'
        text=re.sub(r'<link\b[^>]*rel=["\x27]canonical["\x27][^>]*>', '',text,flags=re.I)
        if not re.search(r'<meta\b[^>]*name=["\x27]description["\x27]',text,re.I):
            text=text.replace('</head>',f'<meta name="description" content="{escape(description,quote=True)}"></head>',1)
        text=text.replace('</head>',f'<link rel="canonical" href="{canonical}"></head>',1)
        text=text.replace('Use the contact option linked in the site footer when available for privacy questions or concerns.', 'For privacy questions or concerns, a parent or adult can email <a href="mailto:contact@minaplaylab.com">contact@minaplaylab.com</a>.')
        text=apply(text,rel,labels,catalog.links,titles)
        path.write_text(text,encoding='utf-8')
        if rel not in ('backups.html','watery-planet-quiz/answer-review.html'):
            urls.append(canonical)
    namespace='http://www.sitemaps.org/schemas/sitemap/0.9'
    root=Element('urlset',xmlns=namespace)
    for url in urls:SubElement(SubElement(root,'url'),'loc').text=url
    ElementTree(root).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
    (out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+ORIGIN+'/sitemap.xml\n',encoding='utf-8')
