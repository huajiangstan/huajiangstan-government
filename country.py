"""National profile pages and search entries."""
def build_country(country, sources, bi, ext, internal, title, heading, layout, root, e):
    about, divisions_source = [a['url'] for a in sources]
    pages = [('about','認識華江斯坦','About Huajiangstan'),('symbols','國家象徵','National symbols'),('history','國家歷史','National history'),('divisions','行政區劃','Administrative divisions')]
    def subnav(active):
        return '<div class="country-nav-wrap"><div class="container country-nav" aria-label="國家資訊分區 National information sections">'+''.join(f'<a href="{k}.html"'+(' aria-current="location"' if k==active else '')+'>'+bi(zh,en)+'</a>' for k,zh,en in pages)+'</div></div>'
    def source(link,zh,en, note=False):
        words=bi('依既有官網資料整理（2026年12月遷移）；英文敘述為本次網站遷移翻譯，專名及資料待主管機關校訂。','Compiled from the previous official website (December 2026 migration). English descriptions were translated for this migration; proper names and records are subject to official review.')
        if note: words+=bi('行政區依本次遷移所見版本編列；名稱、區劃與下級單位尚待核定。現實地名僅表示微國家活動或設定所關聯的地理位置，不代表對當地的主權或管轄。','Divisions reflect the version consulted during migration; names, boundaries and subdivisions are subject to confirmation. Real-world locations indicate geographical associations of the micronational project, not claims of actual sovereignty or jurisdiction.')
        return '<aside class="country-source"><p>'+words+'</p>'+ext(link,zh,en,'source-link')+'</aside>'
    def description(zh,en):
        return '<p class="country-description">'+bi(zh,en)+'</p>'
    def facts(rows):
        return '<dl class="profile-data">'+''.join('<div><dt>'+bi(a,b)+'</dt><dd>'+bi(c,d)+'</dd></div>' for a,b,c,d in rows)+'</dl>'
    entries=[]
    def entry(zh,en,href,keywords=''):
        entries.append({'title':zh,'en':en,'href':'pages/'+href,'keywords':keywords})
    def save(k,zh,en,body,desc='',desc_en=''):
        full=heading(zh,en,desc,desc_en)+subnav(k)+'<section class="container section country-content">'+body+'</section>'
        (root/'pages'/f'{k}.html').write_text(layout('../','about',full,zh),encoding='utf-8')
        entry(zh,en,k+'.html',desc+' '+desc_en)
    profile=country['profile']
    cards=''
    for k,zh,en,detail,detail_en in [
        ('symbols','國家象徵','National symbols','國旗、國徽及國歌','Flag, emblem and anthem'),
        ('history','國家歷史','National history','從早期創作至當代的沿革','From creative origins to the present'),
        ('divisions','行政區劃','Administrative divisions','皇冠領地及五州','Crown territory and five states')
    ]:
        cards+=f'<a class="country-card" href="{k}.html"><h3>{bi(zh,en)}</h3>{description(detail,detail_en)}<span class="arrow" aria-hidden="true">→</span></a>'
    overview='<div class="profile-intro"><div><h2>'+bi('國家概況','National profile')+'</h2>'+description(profile['zh'],profile['en'])+'</div><div class="profile-art"><img src="../assets/images/emblem.png" alt="華江斯坦國徽 National emblem" width="240" height="220"></div></div>'+facts(profile['facts'])+'<div class="country-block">'+title('更多國家資訊','Explore national information')+'<div class="country-cards">'+cards+'</div></div>'+source(about,'原官網國家概況','Previous national profile')
    save('about','認識華江斯坦','About Huajiangstan',overview,'國家基本資訊與國家制度','National profile and system of government')
    syms=''
    for item in country['symbols']:
        img=f'<div class="symbol-art"><img src="../assets/images/{e(item["image"])}" alt="{e(item["zh"])}" loading="lazy"></div>' if item.get('image') else ''
        action=ext(about,'前往原官網聆聽國歌','Listen on the previous website','source-link') if item['id']=='anthem' else f'<a href="../assets/images/{e(item["image"])}" download class="source-link">{bi("下載原始圖檔","Download original artwork")} ↓</a>'
        syms+=f'<article class="symbol-card" id="{e(item["id"])}">{img}<div><h2>{bi(item["zh"],item["en"])}</h2>{description(item["description"],item["descriptionEn"])}{action}</div></article>'
        entry(item['zh'],item['en'],'symbols.html#'+item['id'],item['description']+' '+item['descriptionEn'])
    save('symbols','國家象徵','National symbols',syms+source(about,'原官網國家象徵','Previous official symbols'),'旗幟、徽章及國歌','Flag, emblem and anthem')
    periods=country['history']
    jump='<div class="country-jump"><span>'+bi('跳轉時期','Jump to period')+'</span>'+''.join(f'<a href="#{e(x["id"])}">{e(x["period"])}</a>' for x in periods)+'</div>'
    timeline=''
    for period in periods:
        events=''
        for i,(date,zh,en,summary,summary_en) in enumerate(period['events']):
            event_id=f'{period["id"]}-{i+1}'
            events+=f'<article class="history-event" id="{e(event_id)}"><div class="history-date">{e(date)}</div><div><h3>{bi(zh,en)}</h3>{description(summary,summary_en)}</div></article>'
            entry(zh,en,'history.html#'+event_id,date+' '+summary+' '+summary_en)
        timeline+=f'<section class="history-period" id="{e(period["id"])}"><header><p>{e(period["period"])}</p><h2>{bi(period["zh"],period["en"])}</h2></header><div class="history-events">{events}</div></section>'
    save('history','國家歷史','National history',jump+timeline+source(about,'原官網歷史沿革','Previous official history'),'從創作起源、聯邦憲政至當代發展','From creative origins and federal constitutionalism to the present')
    cards=''
    for d in country['divisions']:
        rows=[('行政中心','Administrative seat',d['seat'],d['seatEn']),('地理關聯','Geographical association',d['area'],d['areaEn'])]
        if d.get('units'): rows.append(('下級區劃','Subdivisions',d['units'],d['unitsEn']))
        cards+=f'<article id="{e(d["id"])}" class="division-card"><div class="division-type">{bi(d["type"],d["typeEn"])}</div><h2>{bi(d["zh"],d["en"])}</h2>{facts(rows)}{description(d["description"],d["descriptionEn"])}</article>'
        entry(d['zh'],d['en'],'divisions.html#'+d['id'],d['seat']+' '+d['seatEn']+' '+d['description']+' '+d['area'])
    save('divisions','行政區劃','Administrative divisions','<div class="division-summary"><strong>1 + 5</strong>'+bi('一皇冠領地・五州','One crown territory · Five states')+ext(divisions_source,'原官網區劃與地圖','Previous official divisions and map','source-link')+'</div><div class="division-grid">'+cards+'</div>'+source(divisions_source,'原官網行政區劃','Previous administrative divisions',True),'華江斯坦一級行政區','First-level administrative divisions of Huajiangstan')
    return entries
