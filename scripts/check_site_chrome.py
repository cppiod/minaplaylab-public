"""Check public branding and navigation in the built site."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
import re

root=Path(__file__).resolve().parents[1]/'dist'
class Page(HTMLParser):
    def __init__(self): super().__init__(); self.links=[]; self.regions={}
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        for name in ('mpl-site-header','mpl-site-footer','mpl-breadcrumbs'):
            if name in a.get('class','').split(): self.regions[name]=self.regions.get(name,0)+1
        for key in ('href','src'):
            if a.get(key,'').startswith('/'): self.links.append(a[key])

pages=list(root.rglob('*.html'))
assert pages
for path in pages:
    p=Page(); text=path.read_text(encoding='utf-8'); p.feed(text)
    assert p.regions=={'mpl-site-header':1,'mpl-breadcrumbs':1,'mpl-site-footer':1},path
    assert text.count('aria-label="Breadcrumb"')==1,path
    assert '/shared/minaplaylab-logo.png' in text,path
    for link in p.links:
        route=unquote(urlsplit(link).path)
        target=root/route.lstrip('/')
        if target.is_dir(): target=target/'index.html'
        assert target.exists(),(path,link)
lock=(root/'luban-lock/locks/2421/index.html').read_text(encoding='utf-8')
crumbs=re.search(r'<nav class="mpl-breadcrumbs".*?</nav>',lock)[0]
assert '/categories/science/' in crumbs and '/luban-lock/' in crumbs
assert '八角球' in crumbs
print(f'Checked shared header, footer, breadcrumbs and local links on {len(pages)} pages.')
