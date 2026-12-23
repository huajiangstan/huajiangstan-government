"""Offline validation of generated pages and local links (standard library only)."""
from pathlib import Path
from html.parser import HTMLParser
import json,re
ROOT=Path(__file__).parent
class Doc(HTMLParser):
    def __init__(self,path):
        super().__init__(); self.tags=[]; self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self,tag,attrs):self.tags.append((tag,dict(attrs)))
    def ids(self):return [a['id'] for t,a in self.tags if 'id' in a]
    def count(self,cls):return sum(cls in a.get('class','').split() for t,a in self.tags)
    def all(self,t):return [a for k,a in self.tags if k==t]
def validate():
    html=sorted(ROOT.rglob('*.html'))
    assert len(html)==20,len(html) # 18 content pages + retired route redirect
    docs={f.resolve():Doc(f) for f in html}
    for f in html:
        doc=docs[f.resolve()]
        assert len(doc.all('h1'))==1,f
        assert len(doc.ids())==len(set(doc.ids())),f
        for t,a in doc.tags:
            href=a.get('href',a.get('src'))
            if not href or re.match(r'^[a-zA-Z]+:',href):continue
            path,_,anchor=href.partition('#')
            path=path.split('?',1)[0]
            dest=(f.parent/path).resolve() if path else f.resolve()
            assert dest.exists(),(f,href)
            if anchor and dest.suffix=='.html':assert anchor in docs[dest].ids(),(f,href)
        if f.stem=='404':
            assert any(a.get('name')=='robots' and a.get('content')=='noindex,follow' for a in doc.all('meta'))
            continue
        if f.stem=='news':
            assert any(a.get('http-equiv')=='refresh' and a.get('content')=='0; url=contact.html#official-channels' for a in doc.all('meta'))
            assert any(a.get('name')=='robots' and a.get('content')=='noindex,follow' for a in doc.all('meta'))
            continue
        assert 'v1.0.3' in f.read_text(),f
        assert doc.count('language-order')==1
        assert any(a.get('href','').endswith('portal-v101.css') for a in doc.all('link'))
        assert any(a.get('href','').endswith('main.css?v=1.0.3') for a in doc.all('link'))
        assert not any(a.get('href','').endswith('news.html') for a in doc.all('a'))
        assert doc.count('news-card')==0 and doc.count('news-section')==0
        channels=json.loads((ROOT/'data/site.json').read_text())
        assert len(channels['social'])==7 and len(channels['mediaSocial'])==3
        hrefs={a.get('href') for a in doc.all('a')}
        assert sum(a.get('href','').endswith('contact.html') for a in doc.all('a'))>=2
        updated=[a for a in doc.all('time') if 'last-updated' in a.get('class','').split()]
        assert len(updated)==1 and re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:00\+08:00',updated[0]['datetime'])
        if f.stem=='contact':
            assert 'official-channels' in doc.ids() and 'media-channels' in doc.ids()
            assert all(x['url'] in hrefs for x in channels['social']+channels['mediaSocial'] if x['url'])
            assert doc.count('contact-button')==11
            assert sum(a.get('disabled') is not None or 'disabled' in a for a in doc.all('button') if 'contact-pending' in a.get('class','').split())==0
            assert 'mailto:'+channels['email'] not in hrefs
            assert next(a['data-copy-email'] for a in doc.all('button') if 'email-copy' in a.get('class','').split())==channels['email']
            assert 'https://x.com/huajiangstan' in hrefs and 'https://x.com/HJNS_GOV' in hrefs
        else:
            assert not any(x['url'] in hrefs for x in channels['social'] if x['url'])
        counter=channels['visitorCounter']
        if counter['imageUrl'] and counter['pageUrl']:
            assert any(a.get('src')==counter['imageUrl'] for a in doc.all('img'))
        else:
            assert doc.count('counter-status')==1 and doc.count('visitor-counter')==0
        assert not any(t=='a' and a.get('href','').endswith('resources.html') and a.get('aria-current')=='page' for t,a in doc.tags)
        assert sum(a.get('aria-current')=='page' for t,a in doc.tags)==(0 if f.stem in ('index','resources') else 1),f
    index=json.loads((ROOT/'assets/js/search-data.js').read_text().removeprefix('window.SEARCH_INDEX = ').strip().removesuffix(';'))
    for x in index:
        if x['href'].startswith('https:'):continue
        path,_,anchor=x['href'].partition('#');dest=(ROOT/path).resolve()
        assert dest in docs,x
        if anchor:assert anchor in docs[dest].ids(),x
    assert len(index)==306,len(index)
    assert not any(x['href']=='pages/news.html' for x in index)
    assert json.loads((ROOT/'data/news.json').read_text())==[]
    home=(ROOT/'index.html').read_text()
    assert home.index('class="hero"')<home.index('class="facts-section"')<home.index('class="quick-section')<home.index('class="resources-grid"')<home.index('class="footer"')
    stamps={a['datetime'] for doc in docs.values() for a in doc.all('time') if 'last-updated' in a.get('class','').split()}
    assert len(stamps)==1,stamps
    page=lambda n:docs[(ROOT/'pages'/f'{n}.html').resolve()]
    assert page('services').count('service-entry')==6
    holidays=json.loads((ROOT/'data/holidays.json').read_text())
    from collections import Counter
    assert len(holidays['entries'])==31
    assert Counter(x['kind'] for x in holidays['entries'])=={'national':19,'state':9,'commemorative':2,'religious':1}
    assert page('services').count('holiday-row')==31
    assert all('holiday-%02d'%i in page('services').ids() for i in range(1,32))
    assert '正式假期表尚待公布' not in (ROOT/'pages/services.html').read_text()
    about=(ROOT/'pages/about.html').read_text()
    assert '國家概況為華江斯坦官方自述' not in about and '依官方資料與微國家百科整理' not in about
    assert json.loads((ROOT/'data/country.json').read_text())['micropediaUrl'] in about
    assert docs[(ROOT/'index.html').resolve()].count('entry-intro')==1
    assert all(doc.count('entry-intro')==0 for f,doc in docs.items() if f.stem!='index')
    assert page('services').count('portal-icon')==6
    assert page('contact').count('portal-icon')==11
    assert page('services').count('portal-arrow')==6
    assert page('contact').count('portal-arrow')==10
    national='https://docs.google.com/forms/d/e/1FAIpQLSeoMatAkQg1rilN_L6PMhwZk2ygaoo9e2K3SnVN8wE6WBwtBQ/viewform'
    foreign_form='https://docs.google.com/forms/d/e/1FAIpQLSfBezdv4AHZUZ1kNEn_iBKdrmt_WdbvnzSlisF7Jh4-P12Fzw/viewform'
    assert next(a['href'] for a in page('services').all('a') if a.get('id')=='nationality')==national
    assert next(a['href'] for a in page('services').all('a') if a.get('id')=='diplomatic-application')==foreign_form
    assert national in home
    assert any(x['href']==national for x in index) and any(x['href']==foreign_form for x in index)
    assert not any('dPf8XNqQj9FT8eMq8' in f.read_text() for f in html)
    css=(ROOT/'assets/css/portal-v101.css').read_text()
    assert css.count('{')==css.count('}')
    assert all(selector in css for selector in ('.service-grid','.contact-grid','.portal-icon','.service-application .service-entry'))
    assert all(x in page('services').ids() for x in ('nationality','diplomatic-application','holidays','laws','travel','missions','contact-government'))
    assert page('divisions').count('division-overview')==6
    assert sum(page('division-'+d).count('division-symbol') for d in ['lyudpolya','dnetlinta','huajiangnesia','huilannesia','graciana','arpads'])==9
    assert page('palace').count('royal-person')==5
    assert page('palace').count('successor')==3
    assert page('history').count('history-period')==5
    assert page('resources').count('resource-emblem')==4
    assert 'Successive Sultans and Sultanas' in (ROOT/'pages/palace.html').read_text()
    assert 'Sultanah' not in (ROOT/'pages/palace.html').read_text()
    assert 'Dye the sky in my hue' in (ROOT/'pages/division-arpads.html').read_text()
    assert '2023-01-01' in (ROOT/'pages/history.html').read_text()
    assert 'Crown Territory of Lyudpolya' in (ROOT/'pages/about.html').read_text()
    assert 'We Will Fight Alongside Dragons and Eagles' in (ROOT/'pages/symbols.html').read_text()
    assert 'https://huajiangstan.github.io/index.html' in (ROOT/'index.html').read_text()
    assert page('government').count('gov-person')==8
    assert page('government').count('gov-agency')==6
    assert page('government').count('flow-node')==3
    assert page('government').count('gov-flag')==1
    assert 'Special Election Committee' not in (ROOT/'pages/government.html').read_text()
    assert 'Datuk Wira' in (ROOT/'pages/government.html').read_text()
    assert 'Sultan Muhammad' in (ROOT/'pages/palace.html').read_text()
    assert 'Tuhan memerintah Lyudpolia' in (ROOT/'index.html').read_text()
    assert '2026-02-08' in (ROOT/'pages/history.html').read_text()
    assert '17 August 2025' in (ROOT/'pages/history.html').read_text()
    assert page('symbols').count('video-load')==1 and page('palace').count('video-load')==1
    assert page('government').count('agency-emblem')==6 and page('government').count('agency-mark')==0
    d=json.loads((ROOT/'data/diplomacy.json').read_text())
    from collections import Counter
    records=d['records']
    assert len(records)==132
    assert sum(len(r['history']) for r in records)==252
    assert Counter(r['category'] for r in records)=={'diplomatic':84,'office':11,'recognized':2,'organization':3,'former':32}
    assert Counter(r['status'] for r in records)=={'active':95,'frozen':2,'terminated':35}
    main_css=(ROOT/'assets/css/main.css').read_text()
    assert '.dip-card{border:0;background:#cedacc;' in main_css
    assert '.dip-card summary:hover{background:#c1d0bf}' in main_css
    assert '.dip-card details[open] summary{background:#c1d0bf;border-bottom:0;' in main_css
    assert 'min-width:0;background:#cedacc;border:0;border-radius:4px;' in main_css
    assert page('foreign').count('dip-card')==132
    assert page('foreign').count('former-row')==35
    assert page('foreign').count('former-flag')==35
    assert all(r.get('image') for r in records)
    assert sum(bool(r['en']) for r in records if r['category']=='former')==9
    assert page('missions').count('mission-card')==16
    assert Counter(m['type'] for m in d['missions'])=={'general':5,'embassy':8,'office':3}
    assert all(r['status']!='active' for r in records if r['id'] in ('partner-60','partner-74','partner-94'))
    foreign=(ROOT/'pages/foreign.html').read_text()
    assert 'Empire of Lurtis' in foreign and '2026-05-01' in foreign
    assert 'Banned Countries' not in foreign and 'partner-99' not in foreign and 'partner-100' not in foreign
    assert 'https://docs.google.com/forms/d/e/1FAIpQLSfBezdv4AHZUZ1kNEn_iBKdrmt_WdbvnzSlisF7Jh4-P12Fzw/viewform' in foreign
    assert 'Observer' in foreign and '共同召集國' in foreign
    assert '已中止' not in foreign and '中止外交關係' not in foreign
    assert page('foreign').count('dip-card')==132
    groups=Counter(a['data-dip-group'] for _,a in page('foreign').tags if 'data-dip-group' in a)
    assert groups=={'diplomatic':82,'office':10,'recognized':2,'historical':35,'organization':3},groups
    assert next(a['data-dip-group'] for _,a in page('foreign').tags if a.get('id')=='partner-61')=='diplomatic'
    assert next(a['data-dip-group'] for _,a in page('foreign').tags if a.get('id')=='partner-90')=='office'
    assert '柴可拉夫那協防組織' not in (ROOT/'pages/missions.html').read_text()
    assert len([a for a in page('contact').all('img') if '/social/' in a.get('src','')])==10
    assert len({a['src'] for a in page('contact').all('img') if '/social/' in a.get('src','')})==7
    assert 'https://www.youtube.com/@KesultananHuajiangstan' in (ROOT/'pages/contact.html').read_text()
    assert docs[(ROOT/'index.html').resolve()].count('quick-mark')==4
    assert all(docs[(ROOT/'index.html').resolve()].count('icon-'+x)==1 for x in ['book','globe','id','calendar'])
    assert not any('弦卷心' in f.read_text() or 'Tsurumaki Kokoro' in f.read_text() or '衛臺節' in f.read_text() or 'Taiwan Defence Day' in f.read_text() for f in [*html,*(ROOT/'data').glob('*.json'),ROOT/'assets/js/search-data.js'])
    assert any(x['start']=='2027-08-08' and x['kind']=='state' and x['zh']=='阿爾帕德埃米爾林卷心殿下華誕' for x in holidays['entries'])
    assert any(x['start']=='2027-05-20' and x['zh']=='衛塞節' and x['en']=='Vesak' for x in holidays['entries'])
    intro=next(a for a in docs[(ROOT/'index.html').resolve()].all('div') if 'entry-intro' in a.get('class','').split())
    assert 'hidden' not in intro
    assert 'animation-duration:2s' in css and 'visibility:hidden' in css and 'prefers-reduced-motion:reduce' in css
    assert 'hjst-entry-seen' not in (ROOT/'assets/js/main.js').read_text()
    home_doc=docs[(ROOT/'index.html').resolve()]
    assert home_doc.count('trivia-slide')==5 and home_doc.count('trivia-dot')==5
    assert home_doc.count('weather-section')==1
    assert home.index('class="facts-section"')<home.index('class="container weather-section"')<home.index('class="quick-section')<home.index('class="container trivia-section"')<home.index('class="resources-grid"')
    assert all(x['id'] in home_doc.ids() for x in json.loads((ROOT/'data/trivia.json').read_text()))
    assert len([a for a in home_doc.all('img') if '/trivia/' in a.get('src','')])==5
    assert 'United Monarchies of Great Helcart, Wriglia and Waerland' in home
    assert 'April Fools’ Day' in (ROOT/'pages/services.html').read_text()
    from xml.etree import ElementTree as ET
    base=json.loads((ROOT/'data/site.json').read_text())['baseUrl']
    sitemap=ET.parse(ROOT/'sitemap.xml')
    locs=[x.text for x in sitemap.findall('.//{http://www.sitemaps.org/schemas/sitemap/0.9}loc')]
    assert len(locs)==18 and base in locs and not any('404.html' in x or 'news.html' in x for x in locs)
    for f,doc in docs.items():
        if f.stem in ('404','news'):continue
        canonical=next(a['href'] for a in doc.all('link') if a.get('rel')=='canonical')
        assert canonical in locs
        assert any(a.get('property')=='og:image' and a.get('content','').startswith(base) for a in doc.all('meta'))
    assert 'Sitemap: '+base+'sitemap.xml' in (ROOT/'robots.txt').read_text()
    # Retired portal links must not be exposed in pages, search or editable data.
    legacy='sites.google.com/view/huajiangstan'
    assert all(legacy not in f.read_text() for f in [*html,*(ROOT/'data').glob('*.json'),ROOT/'assets/js/search-data.js'])
    assert '原官網聆聽' not in (ROOT/'pages/symbols.html').read_text()
    assert 'Xiao Jing-he, Yozi wu' in home
    assert any('Xiao Jing-he, Yozi wu' in x['keywords'] for x in index if x['href']=='index.html#trivia-5')
    main_css=(ROOT/'assets/css/main.css').read_text()
    for flag in ('dip-flag','former-flag'):
        match=re.search(r'\.'+flag+r'\{([^}]+)\}',main_css)
        assert match and 'border:0' in match[1] and 'background:transparent' in match[1]
    print(f'PASS: {len(html)} pages, {len(index)} search records, all local links and anchors, 6 division profiles, 9 flag/emblem displays, 5 royal portraits, 3 successive rulers.')
if __name__=='__main__':validate()
