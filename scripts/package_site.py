#!/usr/bin/env python3
"""Package the static site for deployment at /roadmap/ with versioned assets."""
from pathlib import Path
from html import escape, unescape
from html.parser import HTMLParser
from urllib.parse import urlsplit, unquote
from zipfile import ZipFile, ZIP_DEFLATED
import hashlib
import os
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / 'dist' / 'roadmap'
ARCHIVE = ROOT / 'roadmap-deploy.zip'

class References(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        self.urls.extend(attrs[key] for key in ('href', 'src') if attrs.get(key))


def site_files():
    """Include pages and their local dependencies, excluding unused assets."""
    pending = [ROOT / 'index.html']
    for folder in ('full', 'accelerated'):
        pending.extend((ROOT / folder).rglob('*.html'))
    found = set()
    while pending:
        source = pending.pop().resolve()
        if source in found:
            continue
        if not source.is_relative_to(ROOT) or not source.is_file():
            raise ValueError(f'Missing or out-of-project dependency: {source}')
        found.add(source)
        urls = []
        if source.suffix == '.html':
            parser = References()
            parser.feed(source.read_text())
            urls = parser.urls
        elif source.suffix == '.css':
            css = source.read_text()
            urls = re.findall(r'url\(\s*[\"\']?([^\)\"\']+)', css)
            urls.extend(re.findall(r'@import\s+[\"\']([^\"\']+)', css))
        for url in urls:
            parsed = urlsplit(unescape(url.strip()))
            if parsed.scheme or parsed.netloc or not parsed.path:
                continue
            pending.append((source.parent / unquote(parsed.path)).resolve())
    return sorted(found)


def main():
    files = site_files()
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)
    destinations = {}
    for source in files:
        relative = source.relative_to(ROOT)
        if source.suffix in ('.css', '.js'):
            digest = hashlib.sha256(source.read_bytes()).hexdigest()[:12]
            relative = relative.with_name(f'{source.stem}.{digest}{source.suffix}')
        destinations[source] = OUTPUT / relative
    for source, dest in destinations.items():
        dest.parent.mkdir(parents=True, exist_ok=True)
        if source.suffix != '.html':
            shutil.copyfile(source, dest)
            continue
        def rewrite(match):
            attribute, url = match.groups()
            parsed = urlsplit(unescape(url))
            if parsed.scheme or parsed.netloc or not parsed.path:
                return match.group()
            target = (source.parent / unquote(parsed.path)).resolve()
            if target not in destinations:
                raise ValueError(f'{source.relative_to(ROOT)} references missing file: {url}')
            new_url = Path(os.path.relpath(destinations[target], dest.parent)).as_posix()
            if parsed.query:
                new_url += '?' + parsed.query
            if parsed.fragment:
                new_url += '#' + parsed.fragment
            return f'{attribute}="{escape(new_url, quote=True)}"'
        html = re.sub(r'\b(href|src)="([^"]*)"', rewrite, source.read_text())
        dest.write_text(html)
    with ZipFile(ARCHIVE, 'w', ZIP_DEFLATED) as archive:
        for dest in sorted(destinations.values()):
            archive.write(dest, dest.relative_to(OUTPUT.parent))
    print(f'Packaged {len(files)} files in {OUTPUT}')
    print(f'Deployment archive: {ARCHIVE}')

if __name__ == '__main__':
    main()
