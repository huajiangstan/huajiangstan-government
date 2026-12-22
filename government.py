"""Static government directory; portraits, honourifics and agencies are data-driven."""
def build_government(g, bi, ext, internal, title, heading, layout, root, e):
    members={m['id']:m for m in g['members']}
    entries=[]
    def entry(zh,en,anchor,keywords=''):
        entries.append(dict(title=zh,en=en,href='pages/government.html#'+anchor,keywords=keywords))
    def para(zh,en):return '<p class="country-description">'+bi(zh,en)+'</p>'
    def styled(m):
        honor='<sup>'+e(m['honor'])+'</sup>'
        zh=honor+e(m['zh']) if m.get('honorBefore') else e(m['zh'])+honor
        en='<sup>'+e(m['honorEn'])+'</sup> '+e(m['en'])
        return '<span class="bilingual"><span lang="zh-Hant">'+zh+'</span><span lang="en">'+en+'</span></span>'
    def card(m):
        entry(m['zh'],m['en'],'member-'+m['id'],m['role']+' '+m['roleEn']+' '+m['honor'])
        return '<article class="gov-person" id="member-'+e(m['id'])+'"><img loading="lazy" src="../assets/images/'+e(m['image'])+'" alt="'+e(m['zh'])+'" width="480" height="600"><div class="gov-person-info"><h3>'+styled(m)+'</h3>'+para(m['role'],m['roleEn'])+'</div></article>'
    def flow_node(zh,en,small,small_en,cls=''):
        return '<div class="flow-node '+cls+'"><h3>'+bi(zh,en)+'</h3>'+para(small,small_en)+'</div>'
    def arrows(down,down_en,up,up_en):
        return '<div class="gov-arrows"><div><span aria-hidden="true">↓</span>'+bi(down,down_en)+'</div><div><span aria-hidden="true">↑</span>'+bi(up,up_en)+'</div></div>'
    intro=heading('國家政府','Government','政府體制、統治會議及一級行政機關','Government system, Supreme Governing Council and executive agencies')
    nav='<div class="country-nav-wrap"><div class="container country-nav gov-nav">'+''.join('<a href="#'+k+'">'+bi(z,n)+'</a>' for k,z,n in [('structure','憲政架構','Government system'),('council','統治會議','Governing Council'),('cabinet','內閣成員','Cabinet'),('agencies','一級行政機關','Executive agencies')])+'</div></div>'
    structure='<section id="structure" class="gov-block">'+title('憲政架構','Constitutional structure')+'<div class="gov-flow">'+flow_node('國家最高統治者','His Majesty the Sultan','統治會議當然成員；於會議無法形成決議時參與表決，御准重要國政案件。','Ex officio member; votes when the Council cannot reach a decision and approves major state matters.','dark')+arrows('提出需審議事項','Submit matters for deliberation','呈報會議決議並請求御准','Submit resolutions for royal approval')+flow_node('聯邦首席執政官','Prime Minister','由最高統治者任免，主持國家最高統治會議。','Appointed by the Sultan; chairs the Council.','gold')+arrows('主持議事與審議','Chair deliberations','提交會議結果','Report resolutions')+flow_node(g['council'],g['councilEn'],'由國家最高統治委員組成；最高主權機關，合議處理全國事務。','Supreme organ of governance; members deliberate collectively.','dark')+'</div></section>'
    council='<section id="council" class="gov-block">'+title(g['council'],g['councilEn'])+'<div class="gov-council"><div><p class="gov-malay" lang="ms">'+e(g['councilMalay'])+'</p>'+para('國家最高統治會議是華江斯坦的最高主權機關，採委員會合議制處理全國政務，行使行政、立法、考試、監察及其他法定職權。會議由聯邦首席執政官主持，最高統治者為當然成員。','The Supreme Governing Council is Huajiangstan’s highest organ of governance. It deliberates collectively and exercises executive, legislative, examination, supervisory and other statutory functions. The Prime Minister chairs it; the Sultan is an ex officio member.')+para('各部門首長依慣例為統治委員；內閣各機關均為一級行政機關。委員任期及員額無固定限制。','By convention, agency heads are Supreme Governing Councillors. Cabinet agencies are first-level executive agencies. The Council has no fixed term or membership limit.')+'<dl class="gov-dates"><div><dt>'+bi('前身機關起源','Institutional origins')+'</dt><dd>2021.07.08</dd></div><div><dt>'+bi('現行體制改制','Reorganised')+'</dt><dd>2024.12.15</dd></div></dl>'+ext(g['source'],'制度沿革與職掌','Institutional background','source-link')+' '+ext('https://huajiangstan.github.io/index.html','國家總法與法規','Basic Law and legislation','source-link')+'</div><figure class="gov-flag"><img src="../assets/images/government/flag.webp" alt="國家政府旗 Government flag"><figcaption>'+bi('國家政府旗','Government flag')+' <a href="../assets/images/government/flag.webp" download>下載 Download ↓</a></figcaption></figure></div></section>'
    cabinet='<section id="cabinet" class="gov-block">'+title(g['cabinet'],g['cabinetEn'])+'<p class="record-note">'+bi('2026年9月21日就任之原編制。2026年12月14日內閣改組，預計2027年1月下旬歸建；本名錄非改組期間即時任職狀態。','Original composition appointed 21 September 2026. A temporary reshuffle began on 14 December; restoration is anticipated in late January 2027. This is not a live roster of interim appointments.')+'</p><div class="gov-people">'+''.join(card(m) for m in g['members'])+'</div>'+ext(g['cabinetSource'],'內閣原編制','Original cabinet composition','source-link')+'</section>'
    def agency(a):
        entry(a['zh'],a['en'],'agency-'+a['id'],a['description']+' '+a['descriptionEn'])
        head=members[a['head']]
        lead=('總裁','Governor') if a['id']=='bank' else ('院長','Director') if a['id']=='nitri' else ('部長','Minister')
        heads='<div>'+bi(*lead)+'<a href="#member-'+head['id']+'">'+styled(head)+'</a></div>'
        if a['deputy']:
            deputy=members[a['deputy']]
            heads+='<div>'+bi('次長','Deputy Minister')+'<a href="#member-'+deputy['id']+'">'+styled(deputy)+'</a></div>'
        subs='<div class="agency-sub"><h4>'+bi('下轄機關','Subordinate bodies')+'</h4><ul>'+''.join('<li>'+bi(*s)+'</li>' for s in a['subs'])+'</ul></div>' if a['subs'] else ''
        detail=ext(a['source'],'機關沿革','Institutional history','source-link') if a.get('source') else ''
        return '<article id="agency-'+a['id']+'" class="gov-agency"><header><img class="agency-emblem" src="../assets/images/emblem.png" alt="" width="58" height="58"><h3>'+bi(a['zh'],a['en'])+'</h3></header><p class="gov-since">'+bi('首設 '+a['established'],'Established '+a['established'])+'</p>'+para(a['description'],a['descriptionEn'])+'<div class="agency-leads">'+heads+'</div>'+subs+detail+'</article>'
    agencies='<section id="agencies" class="gov-block">'+title('一級行政機關','First-level executive agencies')+'<div class="gov-agencies">'+''.join(agency(a) for a in g['agencies'])+'</div></section>'
    for zh,en,k in [(g['council'],g['councilEn'],'council'),(g['cabinet'],g['cabinetEn'],'cabinet'),('憲政架構','Constitutional structure','structure')]:entry(zh,en,k)
    main=intro+nav+'<div class="container section gov-content">'+structure+council+cabinet+agencies+'</div>'
    (root/'pages/government.html').write_text(layout('../','government',main,'國家政府'),encoding='utf-8')
    return entries
