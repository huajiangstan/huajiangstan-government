import fs from 'node:fs';import vm from 'node:vm';import assert from 'node:assert/strict';
const code=fs.readFileSync('assets/js/home-v101.js','utf8');
class El{
 constructor(tag=''){this.tag=tag;this.children=[];this.attrs={};this.events={};this.hidden=false;this.textContent='';this.classList={add(){},remove(){}};}
 append(...x){this.children.push(...x)} replaceChildren(...x){this.children=x}
 setAttribute(k,v){this.attrs[k]=v}getAttribute(k){return this.attrs[k]??null}
 addEventListener(k,f){this.events[k]=f}querySelector(k){return this.nodes?.[k]??null}querySelectorAll(k){return this.nodes?.[k]??[]}
 contains(){return false}scrollIntoView(){this.scrolled=true}
}
function fixture({reduced=false,fail=false,hash=''}={}){
 let pending=new Map(),lastTimer=0,calls=0;const nodes={};
 const carousel=new El(),region=new El(),pause=new El(),status=new El(),days=new El(),scroller=new El(),updated=new El();
 const slides=Array.from({length:5},(_,i)=>Object.assign(new El(),{id:'trivia-'+(i+1),hidden:i!==0})),dots=Array.from({length:5},()=>new El());
 pause.nodes={'[lang="zh-Hant"]':new El(),'[lang="en"]':new El()};
 carousel.nodes={'.trivia-slide':slides,'.trivia-dot':dots,'.trivia-controls':new El(),'.trivia-pause':pause,'#trivia-status':new El(),'.trivia-prev':new El(),'.trivia-next':new El()};
 region.dataset={lat:'24.935',lon:'121.37',tz:'Asia/Taipei'};region.nodes={'#weather-status':status,'#weather-days':days,'.weather-scroll':scroller,'#weather-updated':updated};
 const data={time:Array.from({length:7},(_,i)=>'2026-12-'+(20+i)),weather_code:[0,1,2,3,45,61,95],temperature_2m_max:[23,24,22,23,24,22,23],temperature_2m_min:[16,17,18,17,15,16,17]};
 const pref={};const doc=new El();doc.nodes={'#trivia':carousel,'#weather':region,'.language-order':new El()};doc.createElement=t=>new El(t);
 const win=new El();win.matchMedia=()=>Object.assign(new El(),{matches:reduced});
 const ctx={document:doc,window:win,location:{hash},Intl,Date,URL,URLSearchParams,AbortController,sessionStorage:{getItem:k=>pref[k]||null,setItem:(k,v)=>pref[k]=v},setTimeout:(f,delay)=>{pending.set(++lastTimer,{f,delay});return lastTimer},clearTimeout:id=>pending.delete(id),setInterval:()=>{},fetch:async url=>{calls++;assert.equal(url.searchParams.get('forecast_days'),'7');assert.equal(url.searchParams.get('timezone'),'Asia/Taipei');return {ok:!fail,json:async()=>({daily:data})}}};
 vm.runInNewContext(code,ctx);
 return {carousel,region,slides,dots,pause,status,days,scroller,updated,pending,doc,win,active:()=>slides.findIndex(x=>!x.hidden),tick:()=>{const a=[...pending.values()].find(x=>x.delay===8000);assert.ok(a);a.f()},get calls(){return calls}};
}
let f=fixture();assert.equal(f.active(),0);f.tick();assert.equal(f.active(),1);
f.carousel.nodes['.trivia-prev'].events.click();assert.equal(f.active(),0);
f.dots[4].events.click();assert.equal(f.active(),4);f.tick();assert.equal(f.active(),0);
f.pause.events.click();assert.equal(f.pause.getAttribute('aria-pressed'),'true');assert.ok(![...f.pending.values()].some(x=>x.delay===8000));
f.pause.events.click();f.carousel.events.mouseenter();assert.ok(![...f.pending.values()].some(x=>x.delay===8000));f.carousel.events.mouseleave();assert.ok([...f.pending.values()].some(x=>x.delay===8000));
await new Promise(r=>setImmediate(r));assert.equal(f.days.children.length,7);assert.equal(f.status.hidden,true);assert.equal(f.scroller.hidden,false);
f=fixture({reduced:true,fail:true});assert.equal(f.pause.getAttribute('aria-pressed'),'true');
await new Promise(r=>setImmediate(r));assert.equal(f.scroller.hidden,true);assert.equal(f.status.hidden,false);assert.equal(f.days.children.length,0);
f=fixture({hash:'#trivia-4'});assert.equal(f.active(),3);assert.equal(f.pause.getAttribute('aria-pressed'),'true');assert.equal(f.slides[3].scrolled,true);
console.log('PASS: carousel rotation, wrap, controls, hover pause, reduced motion, deep link, seven-day API mock and unavailable fallback.');
