// Run the real JavaScript with a minimal DOM stand-in; does not test browser rendering.
import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const data=JSON.parse(fs.readFileSync('data/diplomacy.json','utf8'));
const control=(value='')=>({value,hidden:false,callbacks:{},addEventListener(k,fn){this.callbacks[k]=fn},fire(k){this.callbacks[k]?.()},focus(){}});
const query=control(), filter=control('diplomatic'), reset=control(), count=control(), empty=control();
const missionQuery=control(),missionCount=control(),missionEmpty=control();
const cards=data.records.filter(r=>r.category!=='organization').map(r=>({
 id:r.id,hidden:false,dataset:{dipGroup:['active','frozen'].includes(r.status)?r.category:'historical',dipSearch:[r.zh,r.en,r.fullZh,...(r.aliases||[])].filter(Boolean).join(' ')},details:{open:false},querySelector(){return this.details},scrollIntoView(){}
}));
const missions=data.missions.map(m=>({...m,hidden:false,dataset:{missionSearch:[m.zh,m.city,m.representative,m.coverage].join(' ')}}));
const groups=['general','embassy','office'].map(type=>({hidden:false,querySelectorAll(){return missions.filter(m=>m.type===type)}}));
const nodes={'#dip-query':query,'#dip-filter':filter,'#dip-list':{querySelectorAll(){return cards}},'#dip-count':count,'#dip-empty':empty,'#dip-reset':reset,'#mission-query':missionQuery,'#mission-count':missionCount,'#mission-empty':missionEmpty};
const handlers={};
const ctx={document:{querySelector(s){return nodes[s]||null},querySelectorAll(s){return s==='.mission-card'?missions:s==='.mission-group'?groups:[]}},window:{addEventListener(k,fn){(handlers[k]??=[]).push(fn)}},location:{hash:''},requestAnimationFrame(fn){fn()}};
vm.runInNewContext(fs.readFileSync('assets/js/main.js','utf8'),ctx);
const visible=list=>list.filter(x=>!x.hidden);
assert.equal(visible(cards).length,82);
query.value='波比民主主義人民聯邦王國';query.fire('input');assert.equal(visible(cards).length,1);
query.value='索菲亞';query.fire('input');assert.equal(visible(cards)[0].id,'partner-74');
query.value='no-match-123';query.fire('input');assert.equal(empty.hidden,false);
reset.fire('click');assert.equal(visible(cards).length,82);
filter.value='office';filter.fire('change');assert.equal(visible(cards).length,10);assert.equal(cards.find(c=>c.id==='partner-90').hidden,false);
filter.value='historical';filter.fire('change');assert.equal(visible(cards).length,35);
ctx.location.hash='#partner-94';handlers.hashchange.forEach(fn=>fn());assert.equal(cards.find(c=>c.id==='partner-94').details.open,true);assert.equal(cards.find(c=>c.id==='partner-94').hidden,false);
assert.equal(visible(missions).length,16);
missionQuery.value='克里斯蘭';missionQuery.fire('input');assert.equal(visible(missions).length,1);
missionQuery.value='zzz';missionQuery.fire('input');assert.equal(missionEmpty.hidden,false);
missionQuery.value='';missionQuery.fire('input');assert.equal(visible(missions).length,16);
console.log('PASS: default filters, alias search, empty state, reset, inactive list, direct-link reveal, mission coverage search');
