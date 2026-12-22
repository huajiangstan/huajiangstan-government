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
  const filters=document.querySelectorAll('[data-filter]');
  const newsCards=document.querySelectorAll('[data-category]');
  filters.forEach(btn=>btn.addEventListener('click',()=>{
    filters.forEach(b=>{b.classList.toggle('active',b===btn);b.setAttribute('aria-pressed',String(b===btn));});
    let count=0;newsCards.forEach(card=>{const show=btn.dataset.filter==='all'||card.dataset.category===btn.dataset.filter;card.hidden=!show;if(show)count++;});
    const empty=document.querySelector('#no-news');if(empty)empty.hidden=count>0;
  }));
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
