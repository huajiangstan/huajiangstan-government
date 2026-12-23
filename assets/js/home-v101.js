(() => {
  'use strict';
  // No remote dependency for the carousel. Automatic motion respects visitor preferences.
  const carousel=document.querySelector('#trivia');
  if(carousel){
    const slides=[...carousel.querySelectorAll('.trivia-slide')],dots=[...carousel.querySelectorAll('.trivia-dot')];
    const controls=carousel.querySelector('.trivia-controls'),pause=carousel.querySelector('.trivia-pause'),status=carousel.querySelector('#trivia-status');
    const reduce=window.matchMedia('(prefers-reduced-motion: reduce)');
    let current=0,paused=reduce.matches,hover=false,focused=false,inView=true,timer=null;
    const show=(n,manual=false)=>{
      current=(n+slides.length)%slides.length;
      slides.forEach((s,i)=>{s.hidden=i!==current;s.classList.remove('is-changing')});
      slides[current].classList.add('is-changing');
      dots.forEach((d,i)=>d.setAttribute('aria-current',String(i===current)));
      if(manual)status.textContent='第 '+(current+1)+' 則 / Item '+(current+1)+' of '+slides.length;
      schedule();
    };
    function schedule(){clearTimeout(timer);if(!paused&&!hover&&!focused&&inView&&!document.hidden&&slides.length>1)timer=setTimeout(()=>show(current+1),8000)}
    function pauseLabel(){
      pause.setAttribute('aria-pressed',String(paused));
      pause.querySelector('[lang="zh-Hant"]').textContent=paused?'播放':'暫停';
      pause.querySelector('[lang="en"]').textContent=paused?'Play':'Pause';
    }
    function revealHash(){
      const n=slides.findIndex(s=>'#'+s.id===location.hash);
      if(n>=0){paused=true;pauseLabel();show(n,true);slides[n].scrollIntoView({block:'start'});}
    }
    controls.hidden=false;pauseLabel();
    carousel.querySelector('.trivia-prev').addEventListener('click',()=>show(current-1,true));
    carousel.querySelector('.trivia-next').addEventListener('click',()=>show(current+1,true));
    dots.forEach((d,i)=>d.addEventListener('click',()=>show(i,true)));
    pause.addEventListener('click',()=>{paused=!paused;pauseLabel();schedule()});
    carousel.addEventListener('mouseenter',()=>{hover=true;schedule()});
    carousel.addEventListener('mouseleave',()=>{hover=false;schedule()});
    carousel.addEventListener('focusin',()=>{focused=true;schedule()});
    carousel.addEventListener('focusout',e=>{focused=carousel.contains(e.relatedTarget);schedule()});
    carousel.addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();show(current+(e.key==='ArrowRight'?1:-1),true)}});
    document.addEventListener('visibilitychange',schedule);
    reduce.addEventListener('change',e=>{if(e.matches){paused=true;pauseLabel();schedule()}});
    if('IntersectionObserver' in window){inView=false;new IntersectionObserver(entries=>{inView=entries[0].isIntersecting;schedule()}).observe(carousel)}
    window.addEventListener('hashchange',revealHash);revealHash();schedule();
  }
  const region=document.querySelector('#weather');
  if(!region)return;
  const status=region.querySelector('#weather-status'),days=region.querySelector('#weather-days');
  const scroller=region.querySelector('.weather-scroll'),updated=region.querySelector('#weather-updated');
  const weatherCode=code=>{
    if(code===0)return ['☀','晴朗','Clear'];
    if(code===1||code===2)return ['⛅','晴時多雲','Partly cloudy'];
    if(code===3)return ['☁','陰天','Overcast'];
    if(code===45||code===48)return ['≋','霧','Fog'];
    if(code>=51&&code<=57)return ['☂','毛毛雨','Drizzle'];
    if(code>=61&&code<=67)return ['☂','雨','Rain'];
    if(code>=71&&code<=77)return ['❄','雪','Snow'];
    if(code>=80&&code<=82)return ['☂','陣雨','Showers'];
    if(code===85||code===86)return ['❄','陣雪','Snow showers'];
    if(code>=95&&code<=99)return ['⚡','雷雨','Thunderstorms'];
    return ['—','未提供','Unavailable'];
  };
  const today=()=>new Intl.DateTimeFormat('en-CA',{timeZone:region.dataset.tz,year:'numeric',month:'2-digit',day:'2-digit'}).format(new Date());
  const valid=d=>Array.isArray(d?.time)&&d.time.length===7&&d.time.every(x=>/^\d{4}-\d{2}-\d{2}$/.test(x))&&['weather_code','temperature_2m_max','temperature_2m_min'].every(k=>Array.isArray(d[k])&&d[k].length===7);
  const span=(text,cls)=>{const el=document.createElement('span');el.textContent=text;if(cls)el.className=cls;return el};
  const languagePair=(zh,en)=>{
    const wrap=span('','bilingual'),a=span(zh),b=span(en);a.lang='zh-Hant';b.lang='en';
    const english=document.querySelector('.language-order')?.getAttribute('aria-pressed')==='true';
    wrap.append(...(english?[b,a]:[a,b]));return wrap
  };
  const render=(d,stamp)=>{
    days.replaceChildren();d.time.forEach((date,i)=>{
      const [sym,zh,en]=weatherCode(d.weather_code[i]??-1);
      const li=document.createElement('li');li.className='weather-day';
      const dt=new Date(date+'T12:00:00+08:00'),label=span('','weather-date');
      label.append(languagePair(new Intl.DateTimeFormat('zh-TW',{timeZone:region.dataset.tz,weekday:'short',month:'numeric',day:'numeric'}).format(dt),new Intl.DateTimeFormat('en',{timeZone:region.dataset.tz,weekday:'short',month:'short',day:'numeric'}).format(dt)));
      const icon=span(sym,'weather-sym');icon.setAttribute('aria-hidden','true');
      const description=span('','weather-desc');description.append(languagePair(zh,en));
      const temp=span('','weather-temp'),hi=d.temperature_2m_max[i],lo=d.temperature_2m_min[i];
      temp.append(span(Number.isFinite(hi)?Math.round(hi)+'°':'—'),span(' / '));
      const low=document.createElement('small');low.textContent=Number.isFinite(lo)?Math.round(lo)+'°':'—';temp.append(low);temp.setAttribute('aria-label','最高 '+(hi??'—')+' °C；最低 '+(lo??'—')+' °C / High and low');
      li.append(label,icon,description,temp);days.append(li);
    });
    status.hidden=true;scroller.hidden=false;
    updated.textContent='取得時間 / Retrieved: '+new Intl.DateTimeFormat('zh-TW',{timeZone:region.dataset.tz,month:'numeric',day:'numeric',hour:'2-digit',minute:'2-digit',hour12:false}).format(new Date(stamp))+' (UTC+8)';
  };
  const cacheKey='hjst-forecast-v101-'+region.dataset.lat+'-'+region.dataset.lon;
  let loading=false;
  async function load(force=false){
    if(loading)return;loading=true;
    try{
      let cached;try{cached=JSON.parse(sessionStorage.getItem(cacheKey))}catch{}
      if(!force&&cached&&Date.now()-cached.stamp<1800000&&cached.day===today()&&valid(cached.data)){render(cached.data,cached.stamp);return}
      const url=new URL('https://api.open-meteo.com/v1/forecast');url.search=new URLSearchParams({latitude:region.dataset.lat,longitude:region.dataset.lon,timezone:region.dataset.tz,forecast_days:'7',daily:'weather_code,temperature_2m_max,temperature_2m_min',temperature_unit:'celsius'});
      const ac=new AbortController(),timeout=setTimeout(()=>ac.abort(),10000);
      let response,json;
      try{response=await fetch(url,{signal:ac.signal});if(!response.ok)throw Error('HTTP '+response.status);json=await response.json()}finally{clearTimeout(timeout)}
      if(!valid(json.daily))throw Error('Invalid forecast');
      const stamp=Date.now();render(json.daily,stamp);
      try{sessionStorage.setItem(cacheKey,JSON.stringify({day:today(),stamp,data:json.daily}))}catch{}
    }catch{
      status.hidden=false;status.replaceChildren(languagePair('暫時無法取得天氣預報，請前往中央氣象署查詢。','Forecast currently unavailable. Please visit the Central Weather Administration.'));
      scroller.hidden=true;updated.textContent='';
    }finally{loading=false}
  }
  load();
  setInterval(()=>{if(!document.hidden)load(true)},3600000);
  document.addEventListener('visibilitychange',()=>{if(!document.hidden)load()});
})();
