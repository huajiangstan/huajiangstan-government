import { createRequire } from 'node:module';
const { chromium } = createRequire(import.meta.url)('playwright');
import {pathToFileURL} from 'node:url';
import {resolve} from 'node:path';
import assert from 'node:assert/strict';
const browser=await chromium.launch({...(process.env.CHROMIUM_PATH ? {executablePath:process.env.CHROMIUM_PATH} : {}),headless:true,args:['--no-sandbox']});
const page=await browser.newPage({viewport:{width:1365,height:1000}});
const errors=[];page.on('pageerror',err=>errors.push(err.message));page.on('console',msg=>{if(msg.type()==='error')errors.push(msg.text())});
const root=pathToFileURL(resolve('index.html')).href;
await page.goto(root);
assert.equal(await page.locator('h1').count(),1);
assert.equal(await page.locator('.hero-art img').evaluate(img=>img.naturalWidth),2048);
await page.screenshot({path:'../desktop.png',fullPage:true});
await page.locator('.search-trigger').click();
await page.locator('#site-search').fill('外交');
assert.ok(await page.locator('#search-results a').count()>0);
await page.locator('input#site-search').fill('zxzxzxzx');
assert.match(await page.locator('#search-results').innerText(),/No matching results/);
await page.keyboard.press('Escape');
assert.equal(await page.locator('dialog').isVisible(),false);
for(const section of ['about','palace','government','foreign','news','services','resources']){
 await page.goto(new URL('pages/'+section+'.html',root).href);
 assert.equal(await page.locator('h1').count(),1);
 assert.equal(await page.locator('nav a[aria-current="page"]').count(),1);
 assert.ok(await page.locator('body').evaluate(el=>el.scrollWidth<=innerWidth));
}
await page.goto(new URL('pages/news.html',root).href);
await page.locator('[data-filter="foreign"]').click();
assert.equal(await page.locator('.news-card:visible').count(),0);
assert.equal(await page.locator('#no-news').isVisible(),true);
await page.locator('[data-filter="all"]').click();
assert.equal(await page.locator('.news-card:visible').count(),2);
await page.setViewportSize({width:390,height:844});
await page.goto(root);
await page.screenshot({path:'../mobile.png',fullPage:true});
assert.ok(await page.locator('body').evaluate(el=>el.scrollWidth<=innerWidth));
assert.equal(await page.locator('nav').isVisible(),false);
await page.locator('.menu-trigger').click();
assert.equal(await page.locator('nav').isVisible(),true);
await page.locator('nav a').filter({hasText:'外交事務'}).click();
assert.match(page.url(),/foreign.html/);
assert.equal(await page.locator('nav').isVisible(),false);
for (const width of [320,390,768,1024,1365]){
 await page.setViewportSize({width,height:800});await page.goto(root);
 assert.ok(await page.locator('body').evaluate(el=>el.scrollWidth<=innerWidth),'overflow at '+width);
}
assert.deepEqual(errors,[]);
console.log('PASS: 8 pages, local images, desktop/mobile nav, search, news filters, 5 widths, no browser console errors.');
await browser.close();
