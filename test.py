from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote
from xml.etree import ElementTree
root = Path('_site').resolve()
class Validator(HTMLParser):
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == 'h1':
            self.headings += 1
        if tag == 'img':
            assert 'alt' in attrs, source
        for key in ('href','src'):
            if key not in attrs:
                continue
            url = urlsplit(attrs[key])
            if url.netloc or url.scheme or not url.path:
                continue
            target = ((root if url.path.startswith('/') else source.parent) / unquote(url.path.lstrip('/'))).resolve()
            if target.is_dir():
                target /= 'index.html'
            assert root in target.parents and target.is_file(), (source, target)
pages = list(root.rglob('*.html'))
assert pages
for source in pages:
    parser = Validator()
    parser.headings = 0
    parser.feed(source.read_text())
    assert parser.headings == 1, source
ElementTree.parse(root/'sitemap.xml')
print(len(pages),'pages passed')
