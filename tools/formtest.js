const {chromium}=require('playwright');
(async()=>{
  const base=process.argv[2]; const b=await chromium.launch(); let fail=0;
  const ok=(n,c,x='')=>{console.log((c?'PASS ':'FAIL ')+n,x); if(!c) fail++;};
  for(const path of ['how-to-make-ad/','','tiktok-ads/']){
    const c=await b.newContext({viewport:{width:390,height:844},isMobile:true,hasTouch:true,locale:'ar-EG'});
    const pg=await c.newPage(); const reqs=[];
    await pg.addInitScript(()=>{window.__opened=[];window.open=u=>{window.__opened.push(u);return {}}});
    await pg.route(/googletagmanager|facebook\.net|google-analytics|facebook\.com/,r=>{reqs.push([Date.now(),r.request().url()]);r.fulfill({status:200,contentType:'application/javascript',body:'window.__ext=(window.__ext||0)+1;'})});
    let loadAt=0; pg.on('load',()=>loadAt=Date.now());
    await pg.goto(base+path,{waitUntil:'load'}); await pg.waitForTimeout(1900);
    ok(path+' trackers loaded once, after load', reqs.length===2 && reqs.every(r=>r[0]>=loadAt-5), JSON.stringify(reqs.map(r=>r[1].slice(8,45))));
    const q=await pg.evaluate(()=>({fb:fbq.queue.map(a=>[...a].slice(0,2)),dl:dataLayer.length}));
    ok(path+' init+PageView queued', JSON.stringify(q.fb)==='[["init","3745542455604817"],["track","PageView"]]', JSON.stringify(q));
    // empty submit shows an error
    await pg.click('.lform button[type=submit]'); 
    ok(path+' empty name error', await pg.isVisible('.lerr'), await pg.textContent('.lerr'));
    await pg.fill('[name=brand]','محل تجربة'); await pg.fill('[name=phone]','0123'); await pg.click('.lform button[type=submit]');
    ok(path+' bad phone error', await pg.isVisible('.lerr'), await pg.textContent('.lerr'));
    const col=await pg.evaluate(()=>getComputedStyle(document.querySelector('.lerr')).color); ok(path+' error is red',col==='rgb(198, 40, 40)',col);
    // package button fills the select
    await pg.click('.pk .btn >> nth=1'); await pg.waitForTimeout(700);
    ok(path+' package button fills form', await pg.inputValue('[name=pkg]')==='10,000', await pg.inputValue('[name=pkg]'));
    await pg.fill('[name=phone]','٠١٠١٢٣٤٥٦٧٨'); await pg.fill('[name=page]','facebook.com/test'); await pg.click('.lform button[type=submit]');
    const o=await pg.evaluate(()=>window.__opened); const msg=decodeURIComponent((o[0]||'').split('text=')[1]||'');
    ok(path+' WhatsApp message', /^https:\/\/wa\.me\/islammohamedx\?text=/.test(o[0]||'')&&/محل تجربة/.test(msg)&&/01012345678/.test(msg)&&/10,000 جنيه/.test(msg)&&/https:\/\/facebook\.com\/test/.test(msg)&&/شفت صفحة: /.test(msg),'\n'+msg);
    const ev=await pg.evaluate(()=>({fb:fbq.queue.map(a=>JSON.stringify([...a])).slice(2),gt:dataLayer.map(a=>JSON.stringify([...a])).filter(x=>/generate_lead/.test(x))}));
    ok(path+' Lead + generate_lead fired', ev.fb.some(x=>/"Lead"/.test(x))&&ev.gt.length===1, JSON.stringify(ev));
    await pg.evaluate(()=>{document.addEventListener('click',e=>{if(e.target.closest('a[href^="https://wa.me/"]'))e.preventDefault()})});
    await pg.click('.hdr .btn-wa'); const ev2=await pg.evaluate(()=>fbq.queue.map(a=>JSON.stringify([...a])).slice(-1)[0]); ok(path+' Contact on WhatsApp click',/"Contact"/.test(ev2),ev2);
    await c.close();
  }
  // first tap before load also starts the trackers
  await b.close(); console.log('failed',fail); process.exit(fail?1:0);
})();
