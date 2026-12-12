"""Build-time branding and hierarchical navigation for every public HTML page."""
from html import escape, unescape
from html.parser import HTMLParser
import re

class ActivityCatalog(HTMLParser):
    def __init__(self):
        super().__init__(); self.category=None; self.links={}
    def handle_starttag(self, tag, attrs):
        a=dict(attrs)
        if tag=='section' and a.get('class')=='category-section': self.category=a['id']
        if tag=='a' and a.get('class')=='card': self.links[a['href']]=self.category
    def handle_endtag(self, tag):
        if tag=='section': self.category=None

def clean_title(text):
    title=re.search(r'<title[^>]*>(.*?)</title>',text,re.S|re.I)
    value=unescape(re.sub('<[^>]+>','',title[1])) if title else 'Learning activity'
    return re.split(r'\s*[·|]\s*',value)[0].strip()

def navigation(rel, text, labels, activities, titles):
    home=('Home','/')
    if rel=='index.html': return [home]
    route='/'+rel
    if rel.startswith('categories/'):
        cat=rel.split('/')[1]
        return [home,(labels[cat],f'/categories/{cat}/')]
    target=route
    module=None
    if rel.startswith('luban-lock/'):
        category='science'; module=('Luban Lock Lab','/luban-lock/')
    elif rel.startswith(('explorers-quiz/','explorers-quiz-2/','watery-planet-quiz/','spelling-bee/')):
        folder=rel.split('/')[0]; target=f'/{folder}/'
        module=(titles.get(folder+'/index.html',folder.replace('-',' ').title()),target)
        category=activities.get(target)
    elif rel.startswith('vocab-memory-game/'):
        target='/vocab-memory-game/vocabGame.html'; category=activities.get(target)
        module=('Root Word Quest',target)
    else:
        category=activities.get(route)
    crumbs=[home]
    if category: crumbs.append((labels[category],f'/categories/{category}/'))
    if module:
        crumbs.append(module)
        guide_parents={'three-bar-guide':('三通 / Three-bar lock','2401'),
                       'six-bar-guide':('六根 / Six-bar lock','2407'),
                       'walled-city-guide':('围城 / Walled city','2415'),
                       'hero-lock-guide':('好汉锁 / Hero lock','2409')}
        folder=rel.split('/')[1] if '/' in rel else ''
        if folder in guide_parents:
            name,id=guide_parents[folder]
            crumbs.append((name,f'/luban-lock/locks/{id}/'))
        if route not in (module[1],module[1]+'index.html'):
            if '/locks/' in route:
                name=clean_title(text).replace(' · 视频与逐步图解','')
            else: name=clean_title(text)
            crumbs.append((name,route))
    else: crumbs.append((clean_title(text),route))
    return crumbs

def apply(text, rel, labels, activities, titles):
    if not re.search(r'</body\s*>',text,re.I):
        text=re.sub(r'</html\s*>','</body></html>',text,count=1,flags=re.I)
    # Remove redundant branding-only bars, preserving activity controls and credits.
    text=re.sub(r'<header\b[^>]*>\s*<a\b[^>]*>[^<]*Mina Play Lab</a>\s*</header>','',text,flags=re.I)
    if rel=='index.html' or rel.startswith('categories/'):
        text=re.sub(r'<header>.*?</header>','',text,count=1,flags=re.S)
        text=re.sub(r'<footer>Games, curriculum, and video playlists.*?</footer>','',text,flags=re.S)
    text=re.sub(r'<footer class="book-footer">.*?</footer>','',text,flags=re.S)
    text=re.sub(r'<footer aria-label="Site information">.*?</footer>','',text,flags=re.S)
    crumbs=navigation(rel,text,labels,activities,titles)
    links=[]
    for i,(name,url) in enumerate(crumbs):
        links.append('<li>'+ ('<span aria-current="page">'+escape(name)+'</span>' if i==len(crumbs)-1 else '<a href="'+url+'">'+escape(name)+'</a>')+'</li>')
    header='''<div class="mpl-site-header" role="banner"><a class="mpl-brand" href="/" aria-label="Mina Play Lab home"><img src="/shared/minaplaylab-logo.png" alt="" width="64" height="64"><span>Mina Play Lab</span></a><nav aria-label="Main navigation"><a href="/">All activities</a><a href="/about.html">About</a><a href="/contact.html">Contact</a></nav></div>'''
    breadcrumb='<nav class="mpl-breadcrumbs" aria-label="Breadcrumb"><ol>'+''.join(links)+'</ol></nav>'
    footer='''<div class="mpl-site-footer" role="contentinfo"><div><a class="mpl-brand" href="/"><img src="/shared/minaplaylab-logo.png" alt="" width="48" height="48"><span>Mina Play Lab</span></a><p>Learn, create, and play.</p></div><nav aria-label="Footer navigation"><a href="/">Home &amp; activities</a><a href="/about.html">About</a><a href="/parents-and-teachers.html">Parents &amp; teachers</a><a href="/contact.html">Contact</a><a href="/privacy.html">Privacy</a><a href="/backups.html">Back up your data</a></nav></div>'''
    text=text.replace('</head>','<link rel="stylesheet" href="/shared/site-chrome.css?v=20261212-sidebar-fix"></head>',1)
    text=re.sub(r'(<body\b[^>]*>)',lambda m:m[1]+header+breadcrumb,text,count=1,flags=re.I)
    text=text.replace('</body>',footer+'</body>',1)
    return text
