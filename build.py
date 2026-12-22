"""Build static pages from data/*.json. Python 3 standard library only."""
import json
from pathlib import Path
from html import escape
from urllib.parse import quote
from country import build_country
from royal import build_royal
from government import build_government
from diplomacy import build_diplomacy
ROOT=Path(__file__).parent
def read(name): return json.loads((ROOT/'data'/f'{name}.json').read_text(encoding='utf-8'))
site, sections, news, institutions=map(read,['site','sections','news','institutions'])
e=escape
def url(v): return e(v,quote=True)
def bi(zh,en,cls=''): return f'<span class="{cls} bilingual"><span lang="zh-Hant">{e(zh)}</span><span lang="en">{e(en)}</span></span>'
def media(video,zh,en):
    return f'<div class="video-block"><button class="video-load" type="button" data-youtube="{e(video)}" aria-label="{e(zh)} {e(en)}"><span class="play-icon" aria-hidden="true">▶</span>{bi(zh,en)}</button><p class="media-note">{ext("https://www.youtube.com/watch?v="+video,"在 YouTube 開啟","Open on YouTube","source-link")}</p></div>'
def ext(href,zh,en,cls=''): return f'<a class="{cls}" href="{url(href)}">{bi(zh,en)}<span aria-hidden="true" class="arrow">↗</span></a>'
def internal(href,zh,en,cls=''): return f'<a class="{cls}" href="{url(href)}">{bi(zh,en)}<span aria-hidden="true" class="arrow">→</span></a>'
def page_href(ident,p): return p+f'pages/{ident}.html'
def title(zh,en): return f'<h2>{bi(zh,en)}</h2>'
def heading(zh,en,desc='',desc_en=''): return f'<section class="page-heading"><div class="container"><a class="breadcrumb" href="../index.html">首頁 Home</a><h1>{bi(zh,en)}</h1>'+ (f'<p>{bi(desc,desc_en)}</p>' if desc else '')+'</div></section>'
categories={'government':('國政','Government'),'royal':('皇室','Royal'),'foreign':('外交','Diplomacy'),'activity':('活動','Events')}
def news_card(n):
    zh,en=categories.get(n['category'],('其他','Other'))
    source=('查看原始公告','Read original announcement') if n.get('sourceType')=='original' else ('查看既有官網紀錄','View existing official record')
    return f'<article class="news-card" data-category="{e(n["category"])}"><div class="news-meta"><time datetime="{e(n["date"])}">{e(n["date"].replace("-","."))}</time><span class="tag">{e(zh)} · {e(en)}</span></div><h3>{bi(n["title"],n["titleEn"])}</h3><p>{bi(n["summary"],n["summaryEn"])}</p>{ext(n["url"],*source,"source-link")}</article>'
def resource_card(i,p=""):
    labels={'library':'文','museum':'博','academy':'研','telegraph':'訊'}
    mark=f'<img class="resource-emblem" src="{p}assets/images/{e(i["image"])}" alt="" loading="lazy">' if i.get('image') else f'<div class="resource-mark" aria-hidden="true">{labels.get(i["id"],"國")}</div>'
    content=f'{mark}<h3>{bi(i["zh"],i["en"])}</h3><p>{bi(i["description"],i["descriptionEn"])}</p>'
    if i.get('url'): return f'<a class="resource-card available" href="{url(i["url"])}">{content}<span class="resource-action">前往網站 <span lang="en">Visit website</span> ↗</span></a>'
    return f'<article class="resource-card">{content}<span class="resource-status">{e(i.get("status","正式網址待補"))} · {e(i.get("statusEn","Link pending"))}</span></article>'
def header(p,active):
    nav=''.join(f'<a href="{page_href(s["id"],p)}"'+(' aria-current="page"' if active==s['id'] else '')+f'>{bi(s["zh"],s["en"])}</a>' for s in sections if s['id']!='resources')
    return f'''<a class="skip" href="#main">跳至主要內容 / Skip to content</a>
<header class="site-header"><div class="utility"><div class="container utility-inner"><span>華江斯坦君憲國 · Sultanate of Huajiangstan</span><a href="mailto:{url(site['email'])}">聯絡政府 Contact</a></div></div>
<div class="container identity"><a class="brand" href="{p}index.html"><img src="{p}assets/images/emblem.png" alt="華江斯坦國徽" width="64" height="58"><div>{bi(site['name'],site['nameEn'])}</div></a><div class="identity-actions"><img class="flag" src="{p}assets/images/flag.png" alt="華江斯坦國旗" width="66" height="41"><button class="search-trigger" type="button" aria-label="搜尋網站 Search website"><span class="search-icon" aria-hidden="true"></span><span class="search-label">搜尋 Search</span></button><button class="menu-trigger" type="button" aria-controls="navigation" aria-expanded="false"><span aria-hidden="true">☰</span><span>選單 Menu</span></button></div></div>
<nav id="navigation" class="nav" aria-label="主要導覽 Main navigation"><div class="container nav-inner">{nav}</div></nav></header>'''
def footer(p):
    socials=''.join(f'<a href="{url(x["url"])}">{e(x["name"])} ↗</a>' for x in site['social'])
    return f'''<footer class="footer"><div class="container footer-grid"><div><div class="footer-brand"><img src="{p}assets/images/flag.png" alt="國旗 National flag" width="54" height="34"><div>{bi(site['country'],site['countryEn'])}</div></div><p>{bi("本網站由華江斯坦君憲國政府負責維護","Maintained by the Government of the Sultanate of Huajiangstan.")}</p></div><div><h3>{bi("聯絡與社群","Contact & social media")}</h3><a href="mailto:{url(site['email'])}">{e(site['email'])}</a><div class="social-links">{socials}</div></div><div><h3>{bi("網站資訊","Website information")}</h3><a href="{url(site['oldSite'])}">原政府資訊網 · Previous website ↗</a><p><a href="{p}pages/resources.html">國家資源 · National resources</a></p><p class="version">v{e(site['version'])}</p></div></div><div class="container footer-bottom"><span>© 華江斯坦君憲國政府 · Government of Huajiangstan</span><a href="#top">返回頂端 Back to top ↑</a></div></footer>'''
def layout(p,active,main,page_title):
    return f'''<!doctype html><html lang="zh-Hant"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(page_title)} | {e(site['name'])}</title><meta name="description" content="華江斯坦政府資訊網：國家資訊、政府、外交、新聞及公共服務。"><meta name="theme-color" content="#203b34"><link rel="icon" href="{p}assets/images/emblem.png" type="image/png"><link rel="stylesheet" href="{p}assets/css/main.css"><script defer src="{p}assets/js/search-data.js"></script><script defer src="{p}assets/js/main.js"></script></head><body id="top" data-base="{p}">{header(p,active)}<main id="main" tabindex="-1">{main}</main>{footer(p)}<dialog class="search-dialog" aria-labelledby="search-heading"><div class="search-top"><h2 id="search-heading">網站搜尋 <span lang="en">Site search</span></h2><button class="search-close" type="button" aria-label="關閉 Close">×</button></div><label for="site-search">輸入關鍵字 Enter a keyword</label><input id="site-search" type="search" placeholder="外交、國旗、government…" autocomplete="off"><div id="search-results" aria-live="polite"></div></dialog></body></html>'''
p=''
hero=site['hero'][0]; motto_zh=e(site['motto'].replace('，','，\n')); motto=f'<span class="bilingual"><span lang="zh-Hant">{motto_zh}</span><span lang="{e(site.get("mottoLang","en"))}">{e(site["mottoEn"])}</span></span>'; facts=''.join(f'<div class="fact"><strong>{e(x["value"])}</strong>{bi(x["zh"],x["en"])}</div>' for x in site['facts'])
quick=''.join(f'<a class="quick-item" href="{href}"><span class="quick-mark" aria-hidden="true">{symbol}</span>{bi(zh,en)}<span class="arrow" aria-hidden="true">→</span></a>' for href,symbol,zh,en in [('https://huajiangstan.github.io/index.html','法','法規查詢','Laws & archives'),('pages/foreign.html','外','外交事務','Diplomatic affairs'),('pages/services.html','籍','國籍申請','Nationality'),('pages/services.html#holidays','曆','公眾假期','Public holidays')])
home=f'''<section class="hero"><div class="container hero-grid"><div class="hero-copy"><div class="hero-rule"></div><h1>{motto}</h1><div class="hero-actions">{internal('pages/about.html','認識華江斯坦','About Huajiangstan','primary-button')}</div></div><div class="hero-art"><img src="{url(hero['image'])}" alt="{url(hero['alt'])}" width="2048" height="1307" fetchpriority="high"></div></div></section>
<section class="quick-section container" aria-label="快捷入口 Quick access"><div class="quick-grid">{quick}</div></section>
<section class="container section news-section"><div class="section-heading">{title('國家新聞與公告','News & announcements')}{internal('pages/news.html','查看全部','View all','text-link')}</div><p class="record-note">既有官網國政紀錄 · Records from the existing official website</p><div class="news-grid">{''.join(news_card(n) for n in sorted(news,key=lambda n:n['date'],reverse=True)[:3]) or '<p>暫無公告 · No announcements yet</p>'}</div></section>
<section class="facts-section"><div class="container facts-inner"><div class="facts-intro"><img src="assets/images/flag.png" alt="華江斯坦國旗" width="105" height="65">{title('國家概況','National profile')}</div><div class="facts-grid">{facts}</div></div></section>
<section class="container section"><div class="section-heading">{title('探索國家資源','National resources')}{internal('pages/resources.html','所有資源','All resources','text-link')}</div><div class="resources-grid">{''.join(resource_card(i) for i in institutions)}</div></section>'''
(ROOT/'index.html').write_text(layout('','home',home,site['name']),encoding='utf-8')
for s in sections:
    ident=s['id']; intro=heading(s['zh'],s['en'],s['intro'],s['introEn'])
    if ident in ('about','palace','government','foreign'):
        continue
    if ident=='news':
        telegraph=next(i for i in institutions if i["id"]=="telegraph")
        allcards=''.join(news_card(n) for n in sorted(news,key=lambda n:n['date'],reverse=True))
        filters='<button class="filter active" data-filter="all" aria-pressed="true">全部 All</button>'+''.join(f'<button class="filter" data-filter="{k}" aria-pressed="false">{e(v[0])} {e(v[1])}</button>' for k,v in categories.items())
        body=f'<section class="container section"><p class="record-note">目前所列的日期為事件日期，資料來源為既有官網，並非原始新聞稿發布日期。<span lang="en"> Dates shown are event dates; the sources are existing official pages, not original press releases.</span></p><p>{ext(telegraph["url"],"電訊報：最新新聞","The Telegraph: Latest news","text-link")}</p><div class="filters" aria-label="新聞分類 News categories">{filters}</div><div class="news-grid" id="news-list">{allcards}</div><p id="no-news" hidden>此類別暫無紀錄 · No records in this category.</p></section>'
    elif ident=='resources':
        body='<section class="container section resources-grid">'+''.join(f'<div id="{e(i["id"])}">{resource_card(i,"../")}</div>' for i in institutions)+'</section>'
    else:
        extra=''
        if ident=='foreign': extra='<div class="notice">'+internal('government.html#agency-foreign','外交及國際事務部','Ministry of Foreign and International Affairs','text-link')+'</div>'
        if ident=='services': extra='<div class="notice">'+bi('申請表單由相關機關提供；部分服務可能需要 Google 帳戶。本站不收集申請人的個人資料。','Application forms are maintained by the responsible agencies. Some services may require a Google account. This portal does not collect applicant data.')+'</div>'
        body=f'<section class="container section">{extra}<h2>{bi("現有官方資料","Existing official information")}</h2><p class="record-note">下列連結通往相關機關的服務入口。 · Links below lead to the relevant services.</p><div class="link-list">'+''.join(ext(x['url'],x['zh'],x['en'],'directory-link') for x in s['links'])+'</div>'+('<div class="notice holiday-note" id="holidays">'+bi('公眾假期：正式資料待補','Public holidays: official schedule pending')+'</div>' if ident=='services' else '')+'</section>'
    (ROOT/'pages'/f'{ident}.html').write_text(layout('../',ident,intro+body,s['zh']),encoding='utf-8')
dip_index=build_diplomacy(read('diplomacy'),bi,ext,internal,title,heading,layout,ROOT,e)
gov_index=build_government(read('government'),bi,ext,internal,title,heading,layout,ROOT,e)
country_index=build_country(read('country'),next(s['links'] for s in sections if s['id']=='about'),bi,ext,internal,title,heading,layout,ROOT,e,media)
royal_index=build_royal(read('royal'),bi,ext,internal,title,layout,ROOT,e,media)
index=[{'title':site['name'],'en':site['nameEn'],'href':'index.html','keywords':'首頁 home 國旗 國徽'}]
for s in sections:
    if s['id']=='about': continue
    index.append({'title':s['zh'],'en':s['en'],'href':f'pages/{s["id"]}.html','keywords':s['intro']+' '+s['introEn']})
    if s['id']=='government': continue
    index.extend({'title':a['zh'],'en':a['en'],'href':a['url'],'keywords':s['zh']} for a in s['links'])
index.extend(country_index)
index.extend(gov_index)
index.extend(dip_index)
index.extend(royal_index)
index.extend({'title':n['title'],'en':n['titleEn'],'href':n['url'],'keywords':n['summary']+' '+n['summaryEn']} for n in news)
index.extend({'title':n['zh'],'en':n['en'],'href':'pages/resources.html#'+n['id'],'keywords':n['description']+' '+n['descriptionEn']} for n in institutions)
(ROOT/'assets/js/search-data.js').write_text('window.SEARCH_INDEX = '+json.dumps(index,ensure_ascii=False)+';\n',encoding='utf-8')
print('Generated',len(list((ROOT/'pages').glob('*.html')))+1,'pages and',len(index),'search records.')
