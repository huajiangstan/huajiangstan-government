import fs from 'node:fs';
import vm from 'node:vm';
import assert from 'node:assert/strict';
const code=fs.readFileSync('assets/js/main.js','utf8');
function fixture({reduced=false,seen=false,clipboard=true,fallback=false}={}){
 const state={textContent:''};let written=null;let ended=false;const pref=seen?{'hjst-entry-seen':'1'}:{};
 const btn={dataset:{copyEmail:'Huajiangstan@gmail.com'},addEventListener(k,f){this[k]=f}};
 const intro={hidden:true,addEventListener(k,f){this[k]=f}};
 const nodes={'.email-copy':btn,'#email-copy-status':state,'.entry-intro':intro,'#government-email':{}};
 const selection={removeAllRanges(){},addRange(){}};
 const ctx={document:{querySelector:s=>nodes[s]||null,querySelectorAll:()=>[],createRange:()=>({selectNodeContents(){}}),execCommand:()=>fallback},window:{matchMedia:()=>({matches:reduced}),getSelection:()=>selection},navigator:{clipboard:clipboard?{writeText:async v=>{written=v}}:undefined},sessionStorage:{getItem:k=>pref[k],setItem:(k,v)=>pref[k]=v},setTimeout:fn=>{ended=fn}};
 vm.runInNewContext(code,ctx);
 return {state,btn,intro,pref,get written(){return written},get ended(){return ended}};
}
let f=fixture();assert.equal(f.intro.hidden,false);f.intro.animationend();assert.equal(f.intro.hidden,true);
await f.btn.click();assert.equal(f.written,'Huajiangstan@gmail.com');assert.match(f.state.textContent,/已複製/);
f=fixture({seen:true,clipboard:false,fallback:true});assert.equal(f.intro.hidden,true);await f.btn.click();assert.match(f.state.textContent,/已複製/);
f=fixture({reduced:true,clipboard:false});assert.equal(f.intro.hidden,true);await f.btn.click();assert.match(f.state.textContent,/手動複製/);
console.log('PASS: clipboard success/fallback/manual instruction; entry animation once per tab and reduced motion');
