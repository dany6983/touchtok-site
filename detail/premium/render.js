const {chromium}=require('/home/claude/raytok-site/node_modules/playwright');
(async()=>{const v=process.argv[2];const b=await chromium.launch();const p=await b.newPage({viewport:{width:860,height:1200}});
await p.goto('file://'+__dirname+'/tt_'+v+'.html',{waitUntil:'networkidle'});
const cuts=await p.evaluate(()=>[...document.querySelectorAll('section')].map(s=>s.offsetTop).concat([document.body.scrollHeight]));
await p.screenshot({path:__dirname+'/full_'+v+'.png',fullPage:true});console.log(JSON.stringify(cuts));await b.close()})();
