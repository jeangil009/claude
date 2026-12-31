const W=1080,H=1920;
const c=document.getElementById('c'),x=c.getContext('2d');
const cl=(v,a=0,b=1)=>Math.max(a,Math.min(b,v)), ease=v=>{v=cl(v);return v*v*(3-2*v)};
const rr=(X,Y,w,h,r,f)=>{x.fillStyle=f;x.beginPath();x.roundRect(X,Y,w,h,r);x.fill()};
const el=(X,Y,a,b,f,r=0)=>{x.fillStyle=f;x.beginPath();x.ellipse(X,Y,a,b,r,0,7);x.fill()};
const poly=(p,f)=>{x.fillStyle=f;x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.closePath();x.fill()};
const line=(p,col,w)=>{x.strokeStyle=col;x.lineWidth=w;x.lineCap='round';x.lineJoin='round';x.beginPath();p.forEach((q,i)=>i?x.lineTo(...q):x.moveTo(...q));x.stroke()};
const grad=(y0,y1,st)=>{const g=x.createLinearGradient(0,y0,0,y1);st.forEach((s,i)=>g.addColorStop(i/(st.length-1),s));return g};

function sky(cols,sunY){x.fillStyle=grad(0,1400,cols);x.fillRect(-200,-200,W+400,H+400);
  el(820,sunY,230,230,'rgba(255,236,170,.25)');el(820,sunY,130,130,'#ffe9a8')}
function city(){for(let i=0;i<9;i++){const h=200+((i*137)%260);rr(i*135-40,1250-h,120,h+100,6,'rgba(60,50,90,.35)')}}
function building(){ // estructura en obra
  for(let f=0;f<4;f++){const y=520+f*230;rr(100,y,880,38,4,'#8c93a3');rr(100,y+38,880,10,0,'#666d7d');
    for(let k=0;k<4;k++)rr(130+k*270,y+48,46,182,3,'#a7adbb')}
  for(let k=0;k<4;k++)for(let j=0;j<3;j++)line([[138+k*270+j*15,520],[138+k*270+j*15,440]],'#7a4a35',7);
  line([[960,1400],[960,220]],'#e8a21c',26);line([[300,250],[1060,250]],'#e8a21c',22);
  for(let y=280;y<1380;y+=80)line([[948,y],[972,y+40],[948,y+80]],'#b97d0c',6);
  line([[420,250],[420,400]],'#333',4);rr(395,400,50,36,4,'#444')}
function ground(y=1400){rr(-200,y,W+400,H,0,'#b98a5e');rr(-200,y,W+400,30,0,'#d3a677');
  for(let i=0;i<60;i++)el((i*191)%1080,y+70+(i*83)%440,8+i%9,5+i%5,'rgba(90,60,40,.35)')}

// Sofía: personaje original; (X,Y)=pies
function sofia(X,Y,s,o={}){x.save();x.translate(X,Y);x.scale(s*(o.flip?-1:1),s);
  const wk=o.walk?Math.sin(o.t*7):0, bob=o.walk?Math.abs(Math.cos(o.t*7))*8:Math.sin(o.t*2.2)*3;
  el(0,4,120,18,'rgba(0,0,0,.2)');
  [[-32,wk],[32,-wk]].forEach(([dx,k])=>{line([[dx*.8,-270],[dx+k*45,-150],[dx+k*75,-28-Math.max(0,k)*22]],'#2e3a5c',48);
    rr(dx+k*75-30,-42-Math.max(0,k)*22,82,40,16,'#5a3a26')});
  x.translate(0,-bob);
  // cabello detras
  poly([[-70,-610],[-118,-500],[-105,-400],[-60,-430],[-50,-560]],'#2a1b22');
  poly([[-78,-470],[78,-470],[92,-255],[-92,-255]],'#3f7f8c');
  poly([[-82,-465],[-34,-475],[-14,-255],[-96,-255]],'#ff7a1a');poly([[82,-465],[34,-475],[14,-255],[96,-255]],'#ff7a1a');
  rr(-93,-340,80,18,4,'#e9f4a0');rr(13,-340,80,18,4,'#e9f4a0');
  const arm=(sx,pts)=>{line([[sx,-440],...pts],'#3f7f8c',38);el(...pts[pts.length-1],22,22,'#e0a57e')};
  if(o.pose==='point'){arm(-70,[[-105,-360],[-95,-290]]);arm(70,[[145,-415],[228,-470]])}
  else if(o.pose==='phone'){arm(-70,[[-105,-360],[-95,-290]]);arm(70,[[132,-430],[76,-540]]);rr(62,-592,34,70,9,'#1c1c24')}
  else if(o.pose==='stop'){arm(-70,[[-105,-360],[-95,-290]]);arm(70,[[150,-480],[175,-590]]);el(175,-612,32,40,'#e0a57e')}
  else{arm(-70,[[-108-wk*20,-360],[-100-wk*45,-285]]);arm(70,[[108+wk*20,-360],[100+wk*45,-285]])}
  rr(-22,-505,44,45,8,'#cf9470');
  el(0,-575,88,96,'#e8b08a');
  // flequillo
  poly([[-88,-590],[-70,-650],[0,-668],[72,-648],[88,-585],[46,-628],[30,-600],[4,-636],[-40,-606],[-58,-625]],'#2a1b22');
  const blink=(o.t%3.1)<.12;const worry=o.worry;
  [-32,36].forEach(ex=>{if(blink)line([[ex-18,-570],[ex+18,-570]],'#2a1b22',6);else{
    el(ex,-568,21,28,'#fff');el(ex+3,-565,14,21,'#4a2f86');el(ex+3,-562,7,11,'#16101f');el(ex+9,-576,6,8,'#fff')}
    line([[ex-22,-611+(worry&&ex>0?-10:0)],[ex+20,-611+(worry&&ex<0?-10:0)]],'#2a1b22',7)});
  line([[2,-545],[8,-530]],'#b9775a',4);
  if(o.talk)el(6,-505,13,9+Math.abs(Math.sin(o.t*11))*7,'#7c2f3a');
  else line(worry?[[-12,-502],[6,-509],[22,-502]]:[[-12,-509],[6,-500],[22,-509]],'#8a3b3b',6);
  el(-56,-528,17,9,'rgba(240,100,100,.35)');el(64,-528,17,9,'rgba(240,100,100,.35)');
  // casco
  x.fillStyle='#ffc928';x.beginPath();x.ellipse(0,-642,108,92,0,Math.PI,0);x.fill();
  rr(-122,-652,244,26,13,'#f0ad0c');rr(-18,-738,36,86,16,'#ffd95c');
  x.restore()}

function worker(X,Y,s,t,vest){x.save();x.translate(X,Y);x.scale(s,s);const k=Math.sin(t*8+X);
  line([[-20,-160],[-30-k*35,-10]],'#333a50',34);line([[20,-160],[30+k*35,-10]],'#333a50',34);
  rr(-52,-320,104,170,30,vest);el(0,-370,48,52,'#b97e5c');x.fillStyle='#fff';x.beginPath();x.ellipse(0,-395,62,50,0,Math.PI,0);x.fill();
  rr(-68,-402,136,14,7,'#ddd');x.restore()}

function column(){rr(250,-100,580,1800,0,'#b9b7b2');rr(250,-100,70,1800,0,'#cfcdc7');rr(760,-100,70,1800,0,'#9a9893');
  for(let i=0;i<420;i++)el(265+(i*137)%550,(i*269)%1650,2+i%5,2+i%4,i%2?'rgba(80,78,74,.28)':'rgba(255,255,255,.25)');
  [430,1180].forEach(y=>line([[250,y],[830,y]],'rgba(90,88,84,.45)',4))}
const CR=[[505,560],[522,620],[510,668],[540,730],[532,795],[566,850],[558,930],[596,990],[590,1070],[624,1140],[618,1230]];
function crack(p,w){const n=(CR.length-1)*cl(p),i=Math.floor(n),f=n-i,pts=CR.slice(0,i+1);
  if(i<CR.length-1)pts.push([CR[i][0]+(CR[i+1][0]-CR[i][0])*f,CR[i][1]+(CR[i+1][1]-CR[i][1])*f]);
  line(pts,'rgba(255,255,255,.35)',w+6);line(pts,'#2b2320',w)}
function bg(){x.fillStyle=grad(0,H,['#6d6a78','#4a4757']);x.fillRect(-200,-200,W+400,H+400)}

const SC=[
 (u,t)=>{sky(['#2d2b63','#d96c72','#ffc58a'],1050-u*260);city();building();ground();
   x.globalAlpha=ease(u*3);x.textAlign='center';x.font='800 150px "Inter Display"';
   x.lineWidth=16;x.strokeStyle='#2d1b3d';x.strokeText('LA GRIETA',540,340);x.fillStyle='#fff';x.fillText('LA GRIETA',540,340);x.globalAlpha=1},
 (u,t)=>{sky(['#6fb7e8','#ffe2bd'],520);city();x.save();x.translate(-u*120+40,0);building();x.restore();ground();
   sofia(180+u*620,1530,1.15,{t,walk:true})},
 (u,t)=>{bg();column();crack(ease((u-.15)*2.2)*.55,7);sofia(150,1900,1.45,{t,pose:'point',worry:u>.35});
   if(u>.5){x.textAlign='center';x.font='800 170px "Inter Display"';x.fillStyle='#ffc928';x.fillText('!',175,700)}},
 (u,t)=>{bg();column();const g=ease((u-.45)*2.4);crack(.55+g*.45,7+g*7);
   // marca de lapiz y regla
   line([[452,862],[500,862]],'#d22',8);line([[610,862],[662,862]],'#d22',8);
   rr(680,560,86,700,8,'#f4d35e');for(let i=0;i<34;i++)line([[680,580+i*20],[680+(i%5?26:46),580+i*20]],'#3b3320',4);
   el(230,340,150,150,'#fff');el(230,340,132,132,'#f4f1ea');const a=-Math.PI/2+ease((u-.35)*2)*Math.PI/6;
   line([[230,340],[230+Math.cos(a+Math.PI*1.0)*0+Math.cos(a)*70,340+Math.sin(a)*70]],'#222',14);
   line([[230,340],[230,230]],'#c0392b',8);el(230,340,12,12,'#222');
   if(u>.7){x.textAlign='center';x.font='800 84px "Inter Display"';x.fillStyle='#ff5a4f';x.fillText('¡Creció!',820,420)}},
 (u,t)=>{bg();column();crack(1,14);const k=u<.55?ease(u*1.8):1-ease((u-.6)*2.5);
   x.save();x.translate(1150-k*430,900+Math.sin(t*3)*8);x.rotate(-.35);
   poly([[-190,-70],[90,-90],[90,90],[-190,70]],'#c9ced6');rr(-160,-40,200,80,30,'#8d877c');
   line([[90,0],[190,0]],'#555',26);rr(180,-38,240,76,34,'#8a4b2a');el(330,0,70,60,'#e0a57e');x.restore();
   sofia(190,1940,1.4,{t,worry:true})},
 (u,t)=>{sky(['#7fc0ea','#ffe7c4'],480);city();building();ground();
   for(let i=0;i<3;i++)worker(560-u*520-i*190+260,1470+i*45,1,t,['#ff7a1a','#7bc043','#ff7a1a'][i]);
   for(let i=-200;i<1200;i+=130)poly([[i,1620],[i+65,1620],[i+25,1680],[i-40,1680]],'#ffcc00');
   line([[-50,1650],[1130,1650]],'rgba(30,30,30,.25)',8);
   if(u<.55)sofia(790,1640,1.1,{t,pose:'stop',talk:true,flip:true,worry:true});
   else sofia(700,1700,1.45,{t,pose:'phone',talk:true,worry:true});
   const p=ease(u*5);x.save();x.translate(540,250);x.scale(p,p);
   poly([...Array(8)].map((_,i)=>[170*Math.cos((i+.5)*Math.PI/4),170*Math.sin((i+.5)*Math.PI/4)]),'#d8322a');
   x.textAlign='center';x.fillStyle='#fff';x.font='800 92px "Inter Display"';x.fillText('ALTO',0,32);x.restore()},
 (u,t)=>{sky(['#2d2b63','#d96c72','#ffc58a'],800);city();building();ground();
   sofia(540,1600,1.2,{t});x.fillStyle='rgba(20,14,40,.45)';x.fillRect(-200,-200,W+400,560);
   x.textAlign='center';x.fillStyle='#fff';x.font='800 72px "Inter Display"';
   x.fillText('Una grieta que crece',540,150);x.fillStyle='#ffc928';x.fillText('no se tapa. Se revisa.',540,250)}
];

window.draw=(t,CFG)=>{const i=Math.max(0,CFG.cortes.findIndex((c,k)=>t<(CFG.cortes[k+1]??1e9)));
  const a=CFG.cortes[i],b=CFG.cortes[i+1]??CFG.dur,u=(t-a)/(b-a);
  x.clearRect(0,0,W,H);x.save();const z=1.02+.07*(i%2?1-u:u);x.translate(540,960);x.scale(z,z);x.translate(-540,-960);SC[i](u,t);x.restore();
  const s=CFG.subs.find(s=>t>=s[0]&&t<s[1]);
  if(s&&i<6){x.font='800 58px "Inter"';x.textAlign='center';const ws=s[2].split(' '),ls=[''];
    ws.forEach(w=>{const k=ls.length-1,n=(ls[k]+' '+w).trim();x.measureText(n).width>880?ls.push(w):ls[k]=n});
    const y=1760-ls.length*40;rr(60,y-78,960,ls.length*80+44,28,'rgba(15,10,30,.78)');x.fillStyle='#fff';ls.forEach((l,k)=>x.fillText(l,540,y+k*80))}
  const f=Math.min(1,(t-a)/.18);if(i>0&&f<1){x.fillStyle=`rgba(10,8,20,${1-f})`;x.fillRect(0,0,W,H)}};
