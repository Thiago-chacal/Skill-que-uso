const {chromium}=require('playwright-core');
const fs=require('fs');const {execSync}=require('child_process');
// RMS envelope from wav (16-bit PCM assumed; convert first)
execSync(`ffmpeg -y -v error -i ${process.env.HOME}/workspace/live2d-studio/prova/fala.wav -ac 1 -ar 16000 -sample_fmt s16 /tmp/fala16.wav`);
const buf=fs.readFileSync('/tmp/fala16.wav');
// find data chunk
let off=12,dataOff=0,dataLen=0;
while(off<buf.length-8){const id=buf.toString('ascii',off,off+4),sz=buf.readUInt32LE(off+4);
 if(id==='data'){dataOff=off+8;dataLen=sz;break;} off+=8+sz+(sz%2);}
const sr=16000,fps=30,start=0.8,total=7.6,frames=Math.round(total*fps);
let mouths=[];
for(let f=0;f<frames;f++){const t=f/fps-start;
 if(t<0||t>dataLen/2/sr){mouths.push(0);continue;}
 const c=Math.floor(t*sr),win=Math.floor(sr/fps);let sum=0,n=0;
 for(let i=Math.max(0,Math.floor(c-win/2));i<Math.min(Math.floor(dataLen/2),Math.floor((buf.length-dataOff)/2)-1,Math.floor(c+win/2));i++){const v=buf.readInt16LE(dataOff+i*2)/32768;sum+=v*v;n++;}
 mouths.push(Math.sqrt(sum/Math.max(1,n)));}
const peak=Math.max(...mouths);
// smooth + normalize with floor
let sm=0;mouths=mouths.map(m=>{const v=Math.min(1,Math.max(0,(m/peak-0.06)/0.75));sm=sm*0.45+v*0.55;return +sm.toFixed(3);});
fs.writeFileSync(process.env.HOME+'/workspace/live2d-studio/prova/mouth-envelope.json',JSON.stringify({fps,start,peak,mouths}));
(async()=>{
 const b=await chromium.launch({executablePath:process.env.HOME+'/.cache/ms-playwright/chromium_headless_shell-1255/chrome-headless-shell-linux64/chrome-headless-shell'});
 const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+process.env.HOME+'/workspace/live2d-studio/prova/personagem.html');
 fs.mkdirSync('/tmp/live2d-frames',{recursive:true});
 for(let f=0;f<frames;f++){await p.evaluate(([t,m])=>window.draw(t,m),[f/fps,mouths[f]]);
  await p.screenshot({path:`/tmp/live2d-frames/f${String(f).padStart(4,'0')}.png`});}
 await b.close();console.log('frames',frames,'peakRMS',peak.toFixed(3));
})();
