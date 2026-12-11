const { chromium } = require('playwright'); const path=require('path');
(async()=>{const br=await chromium.launch();const p=await br.newPage({viewport:{width:2000,height:1414},deviceScaleFactor:1.68});
await p.goto('file://'+path.join(__dirname,'sheet_real.html'),{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);
await p.screenshot({path:path.join(__dirname,'Baja-Mushakkal-Mockups.jpg'),type:'jpeg',quality:90});
await p.pdf({path:path.join(__dirname,'Baja-Mushakkal-Mockups.pdf'),width:'2000px',height:'1414px',printBackground:true,pageRanges:'1'});await br.close();})();
