"""Diplomatic relations and missions: data-driven, offline-capable pages."""
from collections import Counter
from datetime import date
def build_diplomacy(d,bi,ext,internal,title,heading,layout,root,e):
    entries=[]
    def entry(zh,en,href,keywords=''):
        entries.append(dict(title=zh,en=en,href='pages/'+href,keywords=keywords))
    def para(z,n):return '<p class="country-description">'+bi(z,n)+'</p>'
    def dt(s):return '<time datetime="'+e(s)+'">'+e(s.replace('-','.') if len(s)>4 else s+'年')+'</time>'
    def nav(items):return '<div class="country-nav-wrap"><div class="container country-nav">'+''.join('<a href="'+e(k)+'">'+bi(z,n)+'</a>' for k,z,n in items)+'</div></div>'
    records={r['id']:r for r in d['records']}
    cats={'diplomatic':('邦交國','Diplomatic partners'),'office':('駐外代表處關係','Representative office relations'),'recognized':('已承認國家','Recognized countries'),'former':('已斷交國家','Former diplomatic partners'),'organization':('國際組織','International organizations')}
    states={'active':('有效','Active'),'terminated':('已斷交','Relations severed'),'frozen':('凍結','Frozen')}
    translations={'建交':'Diplomatic relations established','繼承':'Succession','相互設館':'Mutual offices established','設總大使館':'General embassy established','廢總大使館':'General embassy closed','更動':'Change','復交':'Relations restored','斷交':'Relations severed','凍結':'Frozen','設館':'Office established','承認':'Recognition','封鎖':'Blocked (historical)','加入':'Joined','成為正式成員國':'Full membership','中止外交關係':'Relations severed'}
    def en_action(v):
        for key in sorted(translations,key=len,reverse=True):
            if v.startswith(key):return translations[key]
        return v
    def thumb(r,cls='dip-flag'):
        if not r.get('image'):return ''
        return '<img class="'+cls+'" src="../assets/images/'+e(r['image'])+'" alt="'+e(r['zh'])+'" loading="lazy" decoding="async">'
    def hist(r):
        return '<ol class="dip-history">'+''.join('<li>'+dt(ev['date'])+bi(ev['action'],en_action(ev['action']))+'</li>' for ev in r['history'])+'</ol>'
    def first_date(r):
        if r['category'] in ('diplomatic','former'):
            for ev in r['history']:
                if ev['action'].startswith('建交'):return ev['date'],('初次建交','First established')
        a={'office':('首設代表處','First office'),'recognized':('承認日期','Recognized'),'organization':('加入日期','Joined')}
        return r['history'][0]['date'],a.get(r['category'],('最早紀錄','Earliest record'))
    def card(r):
        record_id=r['id']; zh=r['zh']; en=r['en']; cat=r['category']; state=r['status']
        keywords=' '.join([zh,en,r.get('fullZh',''),*r.get('aliases',[]),cats[cat][0],cats[cat][1],*states[state],*(' '.join(ev.values()) for ev in r['history'])])
        entry(zh,en,'foreign.html#'+record_id,keywords)
        date0,lab=first_date(r)
        full='<p class="dip-full">'+bi('正式國名：'+r['fullZh'],'Full/current name')+'</p>' if r.get('fullZh') else ''
        if r.get('aliases'):full+='<p class="dip-full">其他名稱：'+e('、'.join(r['aliases']))+'</p>'
        missions=[m for m in d['missions'] if m['partner']==record_id]
        related=''.join(internal('missions.html#'+m['id'],m['zh'],'Mission details','source-link') for m in missions)
        status='<span class="dip-status '+state+'">'+bi(*states[state])+'</span>' if state!='active' else ''
        # Organization membership is independent of diplomatic status.
        if cat=='organization':
            status='<span class="dip-status membership">'+bi(*r['membership'])+'</span>'
        group=cat if state in ('active','frozen') else 'historical'
        if state=='terminated':
            end=r['history'][-1]['date']
            name_detail='<p class="dip-full" lang="en">'+e(en)+'</p>' if en else ''
            dates='<div class="former-dates"><div><span>'+e(lab[0])+'</span>'+dt(date0)+'</div><div><span>斷交日期</span>'+dt(end)+'</div></div>'
            history='<ol class="dip-history">'+''.join('<li>'+dt(ev['date'])+'<span>'+e(ev['action'])+'</span></li>' for ev in r['history'])+'</ol>'
            return '<article class="dip-card former-row" id="'+e(record_id)+'" data-dip-group="historical" data-dip-search="'+e(keywords,quote=True)+'"><details><summary><div class="former-name">'+thumb(r,'former-flag')+'<h3 lang="zh-Hant">'+e(zh)+'</h3></div>'+dates+'<span class="dip-status terminated">已斷交</span><span class="dip-expand" aria-hidden="true">+</span></summary><div class="dip-card-detail">'+name_detail+full+history+related+'</div></details></article>'
        return '<article class="dip-card" id="'+e(record_id)+'" data-dip-group="'+group+'" data-dip-search="'+e(keywords,quote=True)+'"><details><summary><div class="dip-card-main">'+thumb(r)+'<div class="dip-card-text"><h3>'+bi(zh,en)+'</h3><div class="dip-date">'+bi(*lab)+dt(date0)+'</div>'+status+'</div></div><span class="dip-expand" aria-hidden="true">+</span></summary><div class="dip-card-detail">'+full+hist(r)+related+'</div></details></article>'
    counts=Counter(r['category'] if r['status'] in ('active','frozen') else 'historical' for r in records.values())
    filter_labels=[('diplomatic','邦交國','Diplomatic partners'),('office','代表處關係','Office relations'),('recognized','已承認國家','Recognized countries'),('historical','已斷交國家','Former diplomatic partners'),('all','全部','All')]
    groups=''.join('<option value="'+k+'"'+(' selected' if k=='diplomatic' else '')+'>'+e(z+' · '+n)+' ('+str(counts[k] if k!='all' else sum(counts[x] for x in ('diplomatic','office','recognized','historical')))+')</option>' for k,z,n in filter_labels)
    parties=[r for r in records.values() if r['category']!='organization']
    parties.sort(key=lambda r: (r['status']=='terminated', r['history'][-1]['date'] if r['status']=='terminated' else ''))
    organizations=[r for r in records.values() if r['category']=='organization']
    policy=[('獨立自主','Independence and Autonomy'),('不受干涉','Non-interference'),('協作共榮','Cooperation and Shared Prosperity'),('廣結善緣','Fostering Friendly Relations')]
    navigation=nav([('#policy','外交政策','Foreign policy'),('#relations','外交關係','Diplomatic relations'),('missions.html','駐外領事使館','Foreign missions'),('#organizations','國際組織','International organizations')])
    intro=heading('外交事務','Foreign Affairs','外交政策、外交關係、領務及國際合作','Foreign policy, diplomatic relations, consular affairs and international cooperation')
    top='<section class="dip-intro"><div class="dip-service"><h2>'+bi('外交及國際事務部','Ministry of Foreign and International Affairs')+'</h2>'+para('主管外交、領務及僑務事務，為政府對外事務的權責機關。','The Ministry is the government authority for diplomatic, consular and overseas affairs.')+'<div class="dip-actions">'+ext(d['application'],'外交事務表單','Diplomatic application form','primary-button')+internal('government.html#agency-foreign','機關及首長資訊','Ministry and leadership','directory-link')+'</div></div><aside class="dip-warning"><h2>'+bi('旅遊警示','Travel advisories')+'</h2><div class="dip-warning-grid">'+''.join('<div><span class="warning-dot '+c+'" aria-hidden="true"></span>'+bi(z,n)+'<strong>'+bi('無','None')+'</strong></div>' for c,z,n in [('yellow','黃燈','Yellow'),('orange','橘燈','Orange'),('red','紅燈','Red')])+'</div></aside></section>'
    policy_block='<section id="policy" class="dip-section">'+title('外交政策','Foreign policy')+'<div class="dip-policy"><div><h3>'+bi('多元治理，協作共榮','Diverse Governance, Shared Prosperity')+'</h3>'+para('堅持外交自主，以鞏固既有邦誼為優先，放緩拓展新邦交；採取彈性議題協作，推動文化交流與歷史保存。','Prioritize existing diplomatic relationships, pursue measured expansion, and promote flexible cooperation, cultural exchanges and historical preservation.')+'<div class="dip-principles">'+''.join('<div>'+bi(z,n)+'</div>' for z,n in policy)+'</div></div><div class="dip-whitepaper"><div class="dip-paper-year">2026—2027</div><h3>'+bi('統一曆八年外交政策白皮書','Foreign Policy White Paper')+'</h3>'+ext(d['whitePaper'],'閱讀白皮書','Read the white paper (PDF)','primary-button')+'</div></div><p class="record-note">'+bi('國際條約及相關文獻由國家圖書館統一收錄。','Treaties and related documents are held by the National Library.')+' '+ext(d['library'],'前往國家圖書館','National Library','source-link')+'</p></section>'
    rel='<section id="relations" class="dip-section">'+title('外交關係','Diplomatic relations')+'<div class="dip-stats">'+''.join('<div><strong>'+str(counts[k])+'</strong>'+bi(z,n)+'</div>' for k,z,n in filter_labels[:4])+'</div><p class="record-note">'+bi('依官方外交紀錄及截至2026年12月23日提供的更正整理；凍結關係仍按原等級列入；歷史斷交名錄含百科及後續更正。','Compiled from official diplomatic records and corrections supplied through 23 December 2026; Frozen relationships retain their original status; historical severance records include the encyclopedia and later corrections.')+'</p><div class="dip-toolbar"><label for="dip-query">'+bi('搜尋國名','Search country names')+'<input id="dip-query" type="search" placeholder="國名 / Country" autocomplete="off"></label><label for="dip-filter">'+bi('關係類型','Relationship type')+'<select id="dip-filter">'+groups+'</select></label><button type="button" id="dip-reset" class="filter">'+bi('重設','Reset')+'</button></div><p id="dip-count" class="record-note" aria-live="polite"></p><div id="dip-list" class="dip-grid">'+''.join(card(r) for r in parties)+'</div><p id="dip-empty" hidden>'+bi('找不到符合條件的資料。','No matching records.')+'</p><div class="country-source">'+ext(d['relationsSource'],'歷史斷交名錄參考資料','Historical relations source','source-link')+'</div></section>'
    org='<section id="organizations" class="dip-section">'+title('參與之國際組織','Participating international organizations')+'<div class="dip-grid">'+''.join(card(r) for r in organizations)+'</div></section>'
    (root/'pages/foreign.html').write_text(layout('../','foreign',intro+navigation+'<div class="container section dip-content">'+top+policy_block+rel+org+'</div>','外交事務'),encoding='utf-8')
    for z,n,h in [('外交政策','Foreign policy','policy'),('外交關係','Diplomatic relations','relations'),('國際組織','International organizations','organizations')]:entry(z,n,'foreign.html#'+h)
    entry('外交事務表單','Diplomatic application form','foreign.html','申請 外交')
    entry('統一曆八年外交政策白皮書','Foreign Policy White Paper','foreign.html#policy','2026 2027')
    # Mission directory
    mission_types={'general':('總大使館','General embassies','總代表','Chief representative'),'embassy':('大使館','Embassies','全權代表','Plenipotentiary representative'),'office':('經濟及文化協會代表處','Economic and cultural association offices','高級領事','Senior consul')}
    def mission_card(m):
        r=records[m['partner']];typ=mission_types[m['type']]
        keywords=' '.join([m['zh'],r['zh'],r['en'],r.get('fullZh',''),m['city'],m['representative'],m['coverage'],typ[0],typ[1]])
        entry(m['zh'],r['en']+' — '+typ[1],'missions.html#'+m['id'],keywords)
        def row(z,n,v):return '<div><dt>'+bi(z,n)+'</dt><dd>'+e(v)+'</dd></div>'
        coverage='<details class="mission-coverage"><summary>'+bi('兼轄國家或地區','Areas of responsibility')+'</summary><p>'+e(m['coverage'])+'</p></details>' if m['coverage'] else ''
        return '<article class="mission-card" id="'+m['id']+'" data-mission-search="'+e(keywords,quote=True)+'" data-mission-type="'+m['type']+'"><header>'+thumb(r)+'<h3>'+bi(m['zh'],r['en'])+'</h3></header><dl>'+row('駐在國／地區','Host',r.get('fullZh',r['zh']))+row('法定所在城市','Legal seat',m['city'])+row(typ[2],typ[3],m['representative'])+row('設立日期','Established',m['established'].replace('-','.'))+(row('升格日期','Elevated',m['promoted'].replace('-','.')) if m['promoted'] else '')+'</dl>'+coverage+internal('foreign.html#'+m['partner'],'外交關係','Diplomatic relations','source-link')+'</article>'
    mc=Counter(m['type'] for m in d['missions'])
    mi=heading('駐外領事使館','Consulates and Embassies Abroad','總大使館、大使館與經濟文化代表處','General embassies, embassies and representative offices')
    mi_nav=nav([('foreign.html','外交事務','Foreign affairs'),('#general','總大使館','General embassies'),('#embassy','大使館','Embassies'),('#office','代表處','Representative offices')])
    stats='<div class="dip-stats mission-stats">'+''.join('<div><strong>'+str(mc[k])+'</strong>'+bi(*v[:2])+'</div>' for k,v in mission_types.items())+'</div>'
    descriptions={'general':('總大使館由既有大使館升格，處理駐在國及兼轄地區外交、領務與行政事務。','Elevated from existing embassies; oversee diplomatic and consular matters in their host and other assigned areas.'),'embassy':('在邦交國設置的外交代表機關。','Diplomatic missions in partner countries.'),'office':('促進雙邊交流及往來的代表機構。','Offices facilitating bilateral exchange and communication.')}
    blocks=''.join('<section id="'+k+'" class="dip-section mission-group">'+title(*v[:2])+para(*descriptions[k])+'<div class="mission-grid">'+''.join(mission_card(m) for m in d['missions'] if m['type']==k)+'</div></section>' for k,v in mission_types.items())
    mission_content='<div class="container section dip-content">'+stats+'<p class="record-note">'+bi('機構名錄以2026年12月16日駐外機構資料為基準，已移除萊其亞聯邦總大使館。','Directory based on the missions list dated 16 December 2026; the Lechia mission is excluded.')+'</p><label class="mission-search" for="mission-query">'+bi('搜尋機構、駐在國、代表或兼轄地區','Search missions, hosts, representatives or coverage')+'<input id="mission-query" type="search" placeholder="使館 / Mission" autocomplete="off"></label><p id="mission-count" class="record-note" aria-live="polite"></p>'+blocks+'<p id="mission-empty" hidden>'+bi('找不到符合條件的機構。','No matching missions.')+'</p><div class="country-source">'+ext(d['missionsSource'],'駐外機構資料來源','Mission directory source','source-link')+'</div></div>'
    (root/'pages/missions.html').write_text(layout('../','foreign',mi+mi_nav+mission_content,'駐外領事使館'),encoding='utf-8')
    entry('駐外領事使館','Consulates and Embassies Abroad','missions.html','總大使館 代表處')
    return entries
