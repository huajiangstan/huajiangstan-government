"""National profile pages and search entries."""
def build_country(country, sources, bi, ext, internal, title, heading, layout, root, e, media):
    about, divisions_source = [a['url'] for a in sources]
    pages = [('about','認識華江斯坦','About Huajiangstan'),('symbols','國家象徵','National symbols'),('history','國家歷史','National history'),('divisions','行政區劃','Administrative divisions')]
    def subnav(active):
        return '<div class="country-nav-wrap"><div class="container country-nav" aria-label="國家資訊分區 National information sections">'+''.join(f'<a href="{k}.html"'+(' aria-current="location"' if k==active else '')+'>'+bi(zh,en)+'</a>' for k,zh,en in pages)+'</div></div>'
    def source(link,zh,en, note=False):
        words=bi('依官方資料與微國家百科整理（2026年12月）；未有正式英文名稱者採暫譯。','Compiled from official material and Micropedia (December 2026); names without official English forms are provisional translations.')
        if note: words+=bi('現實地名僅表示微國家活動或設定所關聯的地理位置，不代表對當地的主權或管轄。','Real-world locations indicate geographical associations of the micronational project, not claims of actual sovereignty or jurisdiction.')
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
    overview='<div class="profile-intro"><div><h2>'+bi('國家概況','National profile')+'</h2>'+description(profile['zh'],profile['en'])+'</div><div class="profile-art"><img src="../assets/images/emblem.png" alt="華江斯坦國徽 National emblem" width="240" height="220"></div></div>'+facts(profile['facts'])+'<div class="country-block">'+title('更多國家資訊','Explore national information')+'<div class="country-cards">'+cards+'</div></div>'+'<p class="record-note">'+bi('國家概況為華江斯坦官方自述。','The national profile reflects Huajiangstan’s own official description.')+'</p>'+source(about,'原官網國家概況','Previous national profile')
    save('about','認識華江斯坦','About Huajiangstan',overview,'國家基本資訊與國家制度','National profile and system of government')
    syms=''
    for item in country['symbols']:
        img=f'<div class="symbol-art"><img src="../assets/images/{e(item["image"])}" alt="{e(item["zh"])}" loading="lazy"></div>' if item.get('image') else ''
        action='' if item['id']=='motto' else media(country['anthemVideo'],'播放國歌','Play national anthem') if item['id']=='anthem' else f'<a href="../assets/images/{e(item["image"])}" download class="source-link">{bi("下載原始圖檔","Download original artwork")} ↓</a>'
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
            links=''.join(ext(h,z,n,'source-link') for z,n,h in country.get('historyLinks',{}).get(zh,[]))
            events+=f'<article class="history-event" id="{e(event_id)}"><div class="history-date">{e(date)}</div><div><h3>{bi(zh,en)}</h3>{description(summary,summary_en)}<div class="history-links">{links}</div></div></article>'
            entry(zh,en,'history.html#'+event_id,date+' '+summary+' '+summary_en)
        timeline+=f'<section class="history-period" id="{e(period["id"])}"><header><p>{e(period["period"])}</p><h2>{bi(period["zh"],period["en"])}</h2></header><div class="history-events">{events}</div></section>'
    chart='<figure class="history-chart"><a href="../assets/images/'+e(country['historyChart'])+'"><img src="../assets/images/'+e(country['historyChart'])+'" alt="華江斯坦年表：2012年至2027年；政權沿革詳見下方文字時間軸"></a><figcaption>'+bi('華江斯坦年表（2026年12月18日修訂）','Chronology of Huajiangstan (revised 18 December 2026)')+'<div class="media-actions"><a class="source-link" href="../assets/images/'+e(country['historyChart'])+'">'+bi('查看大圖','View full size')+'</a><a class="source-link" href="../assets/images/'+e(country['historyChart'])+'" download>'+bi('下載年表','Download chronology')+'</a></div></figcaption></figure>'
    save('history','國家歷史','National history',chart+jump+timeline+source(country['historySource'],'微國家百科：歷史沿革（以官方年表為準）','Micropedia: historical background (official chart takes precedence)'),'從創作起源、聯邦憲政至當代發展','From creative origins and federal constitutionalism to the present')
    cards=''
    for d in country['divisions']:
        ident=d['id']
        rows=[('行政中心','Administrative seat',d['seat'],d['seatEn']),('地理關聯','Geographical association',d['area'],d['areaEn'])]+d['facts']
        href='division-'+ident+'.html'
        flag=f'<img class="division-flag" src="../assets/images/{e(d["flag"])}" alt="{e(d["zh"])}旗">'
        cards+=f'<article id="{e(ident)}" class="division-card division-overview"><a href="{href}" class="division-flag-link">{flag}</a><div class="division-type">{bi(d["type"],d["typeEn"])}</div><h2>{bi(d["zh"],d["en"])}</h2><p class="division-seat">{bi(d["seat"],d["seatEn"])}</p>{description(d["description"],d["descriptionEn"])}{internal(href,"詳細資料","View profile","source-link")}</article>'
        entry(d['zh'],d['en'],href,d['seat']+' '+d['seatEn']+' '+d['description']+' '+d['area'])
        def division_media(path,label,en):
            return f'<figure class="division-symbol"><a href="../assets/images/{e(path)}"><img src="../assets/images/{e(path)}" alt="{e(label)}"></a><figcaption>{bi(label,en)}<a class="source-link" href="../assets/images/{e(path)}" download>{bi("下載圖檔","Download artwork")} ↓</a></figcaption></figure>'
        art=division_media(d['flag'],'領地旗' if ident=='lyudpolya' else '州旗','Territorial flag' if ident=='lyudpolya' else 'State flag')
        if d.get('emblem'):
            art+=division_media(d['emblem'],'州徽','State emblem')
        sub=''
        for k,(zh,en) in enumerate(d['subdivisions']):
            sub+=f'<li id="subdivision-{k}">{bi(zh,en)}</li>'
            entry(zh,en,href+'#subdivision-'+str(k),d['zh']+' '+d['en'])
        subs=('<section class="division-detail-section">'+title('下級行政區','Subdivisions')+'<ul class="subdivision-list">'+sub+'</ul></section>') if sub else ''
        if ident=='huajiangnesia':subs+= '<p class="record-note">'+bi('另一堡名稱尚待確認。','The name of the other fort is pending confirmation.')+'</p>'
        if ident=='lyudpolya':subs='<section>'+title('中央駐地機關','Central institutions')+description('丹絨拉納皇宮、國家最高統治會議及中央政府機構以柳京為法定駐地。','The palace, Supreme Governing Council and central institutions are based in Lyudpolya in the micronational framework.')+'</section>'
        events='<section class="division-detail-section">'+title('歷史沿革','History')+'<ol class="local-timeline">'+''.join(f'<li><time>{e(date)}</time>{bi(zh,en)}</li>' for date,zh,en in d['history'])+'</ol></section>'
        foot=source(d['source'],'微國家百科：'+d['zh'],'Micropedia: '+d['en'],True)
        if d.get('extraSource'):foot+=ext(d['extraSource'],'諾客齊堡（Rantau Noctchill）','Rantau Noctchill reference','source-link')
        main=heading(d['zh'],d['en'],d['type'],d['typeEn'])+subnav('divisions')+'<section class="container section country-content"><a class="breadcrumb" href="divisions.html">← 行政區總覽 / All divisions</a><div class="division-assets">'+art+'</div>'+description(d['description'],d['descriptionEn'])+facts(rows)+subs+events+foot+'</section>'
        (root/'pages'/href).write_text(layout('../','about',main,d['zh']),encoding='utf-8')
    save('divisions','行政區劃','Administrative divisions','<div class="division-summary"><strong>1 + 5</strong>'+bi('一皇冠領地・五州','One crown territory · Five states')+ext(divisions_source,'原官網區劃與地圖','Previous official divisions and map','source-link')+'</div><div class="division-grid">'+cards+'</div>'+source(divisions_source,'原官網行政區劃','Previous administrative divisions',True),'華江斯坦一級行政區','First-level administrative divisions of Huajiangstan')
    return entries
