(() => {
  'use strict';
  const menu = document.querySelector('.menu-trigger');
  const nav = document.querySelector('.nav');
  if(menu && nav) {
    menu.addEventListener('click', () => {
      const open = nav.classList.toggle('is-open');
      menu.setAttribute('aria-expanded', String(open));
    });
    window.matchMedia('(min-width:701px)').addEventListener('change', e => {
      if(e.matches) {nav.classList.remove('is-open');menu.setAttribute('aria-expanded','false');}
    });
  }
  const dialog = document.querySelector('.search-dialog');
  const input = document.querySelector('#site-search');
  const results = document.querySelector('#search-results');
  const searchButton = document.querySelector('.search-trigger');
  const renderSearch = () => {
    results.replaceChildren();
    const q = input.value.trim().toLocaleLowerCase();
    if(!q) {results.textContent='輸入關鍵字以查找網站資訊。 Enter a keyword to search the portal.';return;}
    const entries=(window.SEARCH_INDEX||[]).filter(x => q.split(/\s+/).every(t=>(x.title+' '+x.en+' '+x.keywords).toLocaleLowerCase().includes(t)));
    if(!entries.length){results.textContent='找不到相符資料。 No matching results.';return;}
    for(const item of entries){
      const link=document.createElement('a');
      link.href=/^https?:\/\//.test(item.href)?item.href:document.body.dataset.base+item.href;
      link.textContent=item.title;
      const en=document.createElement('span');en.lang='en';en.textContent=item.en;link.append(en);
      results.append(link);
    }
  };
  if(dialog && searchButton){
    searchButton.addEventListener('click',()=>{dialog.showModal();input.value='';renderSearch();input.focus();});
    dialog.querySelector('.search-close').addEventListener('click',()=>dialog.close());
    dialog.addEventListener('click',e=>{if(e.target===dialog)dialog.close();});
    input.addEventListener('input',renderSearch);
  }
})();

// Load the external media only after the visitor chooses playback.
document.querySelectorAll('.video-load').forEach(button=>{
  button.addEventListener('click',()=>{
    const id=button.dataset.youtube;
    if(!/^[A-Za-z0-9_-]{11}$/.test(id)) return;
    const frame=document.createElement('iframe');
    frame.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1';
    frame.title=button.getAttribute('aria-label')||'YouTube video';
    frame.allow='accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share';
    frame.allowFullscreen=true;
    frame.referrerPolicy='strict-origin-when-cross-origin';
    frame.className='video-frame';
    button.replaceWith(frame);
  },{once:true});
});

// Diplomatic directory: type/name filters and direct-link reveal.
(() => {
  const query=document.querySelector('#dip-query');
  const filter=document.querySelector('#dip-filter');
  const list=document.querySelector('#dip-list');
  if(!query||!filter||!list)return;
  const cards=[...list.querySelectorAll('.dip-card')];
  const count=document.querySelector('#dip-count');
  const empty=document.querySelector('#dip-empty');
  function render(){
    const terms=query.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let n=0;
    for(const card of cards){
      const match=(filter.value==='all'||filter.value===card.dataset.dipGroup)&&terms.every(t=>card.dataset.dipSearch.toLocaleLowerCase().includes(t));
      card.hidden=!match;if(match)n++;
    }
    count.textContent=n+' 筆資料 / '+n+' records';
    empty.hidden=n!==0;
  }
  function reveal(){
    const id=location.hash.slice(1);
    const target=cards.find(c=>c.id===id);
    if(!target)return;
    query.value='';filter.value=target.dataset.dipGroup;render();
    target.querySelector('details').open=true;
    requestAnimationFrame(()=>target.scrollIntoView({block:'start'}));
  }
  query.addEventListener('input',()=>{filter.value=query.value.trim()?'all':'diplomatic';render();});
  filter.addEventListener('change',render);
  document.querySelector('#dip-reset').addEventListener('click',()=>{query.value='';filter.value='diplomatic';render();query.focus();});
  window.addEventListener('hashchange',reveal);
  render();reveal();
})();

(() => {
  const query=document.querySelector('#mission-query');if(!query)return;
  const cards=[...document.querySelectorAll('.mission-card')];
  const groups=[...document.querySelectorAll('.mission-group')];
  const count=document.querySelector('#mission-count');
  const empty=document.querySelector('#mission-empty');
  function render(){
    const terms=query.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let n=0;
    for(const card of cards){const match=terms.every(t=>card.dataset.missionSearch.toLocaleLowerCase().includes(t));card.hidden=!match;if(match)n++;}
    groups.forEach(g=>g.hidden=![...g.querySelectorAll('.mission-card')].some(c=>!c.hidden));
    count.textContent=n+' 個機構 / '+n+' missions';empty.hidden=n!==0;
  }
  query.addEventListener('input',render);
  window.addEventListener('hashchange',()=>{if(cards.some(c=>'#'+c.id===location.hash)){query.value='';render();}});
  render();
})();


// Language order is a preference, not machine translation. Retain both languages.
(() => {
  const toggle=document.querySelector('.language-order');
  if(!toggle)return;
  let english=false;
  try{english=localStorage.getItem('hjst-language-order')==='en';}catch{}
  function apply(){
    document.querySelectorAll('.bilingual').forEach(item=>{
      const children=[...item.children];
      const zh=children.find(el=>el.getAttribute('lang')==='zh-Hant');
      const en=children.find(el=>el.getAttribute('lang')==='en');
      if(zh&&en){item.insertBefore(english?en:zh,english?zh:en);}
    });
    toggle.textContent=english?'中文優先':'English first';
    toggle.setAttribute('aria-pressed',String(english));
    toggle.setAttribute('aria-label',english?'中文優先 / Chinese first':'English first / 英文優先');
  }
  toggle.hidden=false;apply();
  toggle.addEventListener('click',()=>{english=!english;try{localStorage.setItem('hjst-language-order',english?'en':'zh');}catch{}apply();});
})();

// Copy the displayed address; no mail application required.
(() => {
  const btn=document.querySelector('.email-copy');
  if(!btn)return;
  const status=document.querySelector('#email-copy-status');
  const address=btn.dataset.copyEmail;
  btn.addEventListener('click',async()=>{
    let copied=false;
    try{if(navigator.clipboard?.writeText){await navigator.clipboard.writeText(address);copied=true;}}catch{}
    if(!copied){
      try{
        const range=document.createRange();
        range.selectNodeContents(document.querySelector('#government-email'));
        const selection=window.getSelection();selection.removeAllRanges();selection.addRange(range);
        copied=document.execCommand('copy');
        if(copied)selection.removeAllRanges();
      }catch{}
    }
    status.textContent=copied?'已複製電子郵件 / Email copied':'請選取並手動複製電子郵件 / Select and copy the address';
  });
})();

// First home visit per tab; never intercept navigation or delay content.
(() => {
  const intro=document.querySelector('.entry-intro');
  if(!intro)return;
  try{
    if(window.matchMedia('(prefers-reduced-motion: reduce)').matches||sessionStorage.getItem('hjst-entry-seen'))return;
    sessionStorage.setItem('hjst-entry-seen','1');
  }catch{return;}
  intro.hidden=false;
  const finish=()=>{intro.hidden=true;};
  intro.addEventListener('animationend',finish,{once:true});
  setTimeout(finish,850);
})();
