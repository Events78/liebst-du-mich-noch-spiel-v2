const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({});const p=await b.newPage();
await p.goto('file://'+require('path').join(__dirname,'spiel.html'));await p.waitForTimeout(800);
// overflow check
const of=await p.evaluate(()=>[...document.querySelectorAll('.card .cb')].map((e,i)=>e.scrollHeight>e.clientHeight+1?i+':'+e.innerText.slice(0,40):null).filter(Boolean));
console.log('overflow',JSON.stringify(of));
await p.pdf({path:require('path').join(__dirname,'..','Liebst-du-mich-noch-Das-Spiel-V2.pdf'),format:'A4',printBackground:true,preferCSSPageSize:true});await b.close();})();
