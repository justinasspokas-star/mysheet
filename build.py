"""Build static website. Run with Python 3; no dependencies."""
from pathlib import Path
from urllib.parse import urlsplit
from html import escape
import argparse, re, shutil
from xml.etree.ElementTree import Element, SubElement, ElementTree, register_namespace
p=argparse.ArgumentParser(); p.add_argument('--origin',help='Verified HTTPS origin, e.g. https://your-domain.example'); p.add_argument('--output',default='dist'); args=p.parse_args()
root=Path(__file__).resolve().parent; src=root/'site'; out=(root/args.output).resolve()
if out==root or out==src or src in out.parents or root not in out.parents: p.error('Choose an output directory inside the project, different from site.')
origin=args.origin.rstrip('/') if args.origin else ''
if origin:
 u=urlsplit(origin)
 if u.scheme!='https' or not u.hostname or not re.fullmatch(r'[A-Za-z0-9.-]+',u.netloc) or u.path or u.query or u.fragment or '.' not in u.hostname: p.error('Use the confirmed HTTPS domain only, without paths or ports.')
if out.exists(): shutil.rmtree(out)
out.mkdir()
for f in src.rglob('*'):
 if f.is_file() and f.suffix in {'.html','.css','.js','.webp','.svg','.pdf'}:
  dest=out/f.relative_to(src); dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(f,dest)
ns='http://www.sitemaps.org/schemas/sitemap/0.9';register_namespace('',ns); sm=Element('{'+ns+'}urlset')
for f in sorted(out.rglob('index.html')):
 route='/' + (f.parent.relative_to(out).as_posix().strip('.')+'/' if f.parent!=out else '')
 h=f.read_text()
 # Host directory index routes, not index.html duplicates.
 h=re.sub(r'href="([^"#]*?)index\.html(?=["#?])',lambda m:'href="'+(m[1] or './'),h)
 indexable=bool(origin) and route!='/ai-worksheet-generator/'
 if indexable: h=h.replace('content="noindex,follow" name="robots"','content="index,follow" name="robots"').replace('name="robots" content="noindex,follow"','name="robots" content="index,follow"')
 if origin:
  url=escape(origin+route,quote=True); h=h.replace('</head>',f'<link rel="canonical" href="{url}"><meta property="og:url" content="{url}"></head>')
  if indexable: SubElement(SubElement(sm,'{'+ns+'}url'),'{'+ns+'}loc').text=origin+route
 f.write_text(h)
if origin:
 ElementTree(sm).write(out/'sitemap.xml',encoding='utf-8',xml_declaration=True)
 (out/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+origin+'/sitemap.xml\n')
else: (out/'robots.txt').write_text('User-agent: *\nAllow: /\n# Preview pages include noindex. Do not publish this build as production.\n')
# Static API status endpoint is intentionally absent; frontend remains in sample mode.
print('Built',len(list(out.rglob('index.html'))),'pages in',out,'—', 'production' if origin else 'noindex preview')
