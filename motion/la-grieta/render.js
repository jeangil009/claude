const {chromium}=require('playwright'),fs=require('fs'),{spawn}=require('child_process');
const CFG=JSON.parse(fs.readFileSync(__dirname+'/cfg.json'));
const only=process.argv[2];
(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
 await p.setContent('<body style="margin:0"><canvas id="c" width="1080" height="1920"></canvas></body>');
 await p.addScriptTag({path:__dirname+'/escenas.js'});
 await p.evaluate(async()=>{await document.fonts.load('800 50px "Inter Display"');await document.fonts.load('800 50px "Inter"')});
 const shot=async t=>Buffer.from((await p.evaluate(([t,C])=>{draw(t,C);return document.getElementById('c').toDataURL('image/jpeg',.93)},[t,CFG])).split(',')[1],'base64');
 if(only){for(let i=0;i<CFG.cortes.length;i++){const a=CFG.cortes[i],e=CFG.cortes[i+1]??CFG.dur;fs.writeFileSync(`${__dirname}/prev${i}.jpg`,await shot(a+(e-a)*.75))}}
 else{const f=spawn('ffmpeg',['-y','-v','error','-f','image2pipe','-framerate','30','-i','-','-i',__dirname+'/voz.wav','-af','adelay=2000:all=1,apad,loudnorm=I=-16:TP=-1.5','-c:v','libx264','-crf','21','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-ar','48000','-t',String(CFG.dur),__dirname+'/la_grieta.mp4'],{stdio:['pipe','inherit','inherit']});
  for(let n=0;n<Math.round(CFG.dur*30);n++){if(!f.stdin.write(await shot(n/30)))await new Promise(r=>f.stdin.once('drain',r))}
  f.stdin.end();await new Promise(r=>f.on('close',r))}
 await b.close()})();
