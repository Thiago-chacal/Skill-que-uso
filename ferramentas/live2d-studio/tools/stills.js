const {chromium}=require('playwright-core');
(async()=>{
 const b=await chromium.launch({executablePath:process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell'});
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+process.env.HOME+'/workspace/live2d-studio/prova/personagem.html');
 const shots=[[0.4,0,'still-fechado'],[2.2,0.85,'still-falando'],[3.18,0.3,'still-piscando'],[5.0,0.5,'still-olhar']];
 for(const [t,m,n] of shots){await p.evaluate(([t,m])=>window.draw(t,m),[t,m]);
  await p.screenshot({path:process.env.HOME+`/workspace/live2d-studio/prova/${n}.png`});}
 await b.close();console.log('ok');
})();
