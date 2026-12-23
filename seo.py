"""Release metadata, sitemap and root-level GitHub Pages not-found page."""
from html import escape
from urllib.parse import urljoin
import re
def write_seo(root,site,updated):
    base=site['baseUrl'].rstrip('/')+'/'
    urls=[]
    for f in [root/'index.html',*sorted((root/'pages').glob('*.html'))]:
        if f.stem=='news':continue
        rel=f.relative_to(root).as_posix()
        path='' if rel=='index.html' else rel
        canonical=urljoin(base,path)
        html=f.read_text(encoding='utf-8')
        name=re.search(r'<title>(.*?)</title>',html).group(1)
        if path=='':name=escape(site['name'])
        desc=escape((site['name']+'：'+name.split(' | ')[0]+'。國家資訊、政府、外交與公共服務。') if path else '華江斯坦政府資訊網：國家概況、皇室、政府、外交事務、公共服務及官方社群。',quote=True)
        # Reuse user's existing national emblem; Open Graph requires an absolute image URL.
        head=f'<link rel="canonical" href="{escape(canonical,quote=True)}"><meta property="og:type" content="website"><meta property="og:locale" content="zh_TW"><meta property="og:site_name" content="{escape(site["name"],quote=True)}"><meta property="og:title" content="{name}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{escape(canonical,quote=True)}"><meta property="og:image" content="{escape(urljoin(base,"assets/images/emblem.png"),quote=True)}"><meta property="og:image:alt" content="華江斯坦國徽"><meta property="og:image:width" content="2048"><meta property="og:image:height" content="1864"><meta name="twitter:card" content="summary"><meta name="twitter:title" content="{name}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="{escape(urljoin(base,"assets/images/emblem.png"),quote=True)}">'
        html=re.sub(r'<meta name="description" content="[^"]*">',f'<meta name="description" content="{desc}">',html,count=1)
        f.write_text(html.replace('</head>',head+'</head>',1),encoding='utf-8')
        urls.append(canonical)
    sitemap='<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'+''.join(f'  <url><loc>{escape(u)}</loc><lastmod>{updated.date().isoformat()}</lastmod></url>\n' for u in urls)+'</urlset>\n'
    (root/'sitemap.xml').write_text(sitemap,encoding='utf-8')
    (root/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+base+'sitemap.xml\n',encoding='utf-8')
    (root/'404.html').write_text(f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,follow"><title>找不到頁面 | 華江斯坦政府資訊網</title><style>body{{margin:0;background:#f6f4ed;color:#203b34;font-family:system-ui,sans-serif}}main{{max-width:660px;margin:12vh auto;padding:32px;text-align:center}}img{{width:90px;height:auto}}h1{{font-size:2rem}}p{{line-height:1.7}}a{{display:inline-block;min-height:24px;margin:12px 5px;padding:12px 20px;background:#203b34;color:#fff;border:2px solid #b48a32;text-decoration:none;border-radius:4px}}a:focus-visible{{outline:3px solid #b48a32;outline-offset:3px}}</style></head><body><main><img src="{base}assets/images/emblem.png" alt="華江斯坦國徽"><p>華江斯坦政府資訊網 · Government of Huajiangstan</p><h1>找不到頁面 / Page not found</h1><p>您要找的頁面可能已移動或不存在。<br>The page may have moved or no longer exist.</p><a href="{base}">返回首頁 / Home</a><a href="{base}pages/contact.html">聯絡我們 / Contact us</a></main></body></html>''',encoding='utf-8')
