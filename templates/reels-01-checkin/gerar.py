import random
r=random.Random(7); N=21; s=18; cells=[]
def finder(x,y): return (f'<rect x="{x*s}" y="{y*s}" width="{7*s}" height="{7*s}" rx="10" fill="#052f4a"/><rect x="{x*s+s}" y="{y*s+s}" width="{5*s}" height="{5*s}" rx="6" fill="#fff"/><rect x="{x*s+2*s}" y="{y*s+2*s}" width="{3*s}" height="{3*s}" rx="4" fill="#052f4a"/>')
for i in range(N):
    for j in range(N):
        if (i<8 and j<8) or (i<8 and j>12) or (i>12 and j<8): continue
        if r.random()<.5: cells.append(f'<rect x="{j*s+1.5}" y="{i*s+1.5}" width="{s-3}" height="{s-3}" rx="3" fill="#052f4a"/>')
qr=f'<svg width="378" height="378" viewBox="0 0 378 378" aria-hidden="true">{"".join(cells)}{finder(0,0)}{finder(14,0)}{finder(0,14)}</svg>'
CHK=lambda sz,c,w: f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
rows=[("13:30","Carlos Exemplo","Concluído","done"),("14:00","João Exemplo","Em atendimento","prog"),("14:15","Ana Exemplo","Na fila","fila")]
def chip(label,kind,id=""):
    st={"done":"background:#e6f4f7;color:#2f7f96","prog":"background:#e3f4fb;color:#0069a8","fila":"background:#fff4e0;color:#9a5b00","ag":"background:#eef1f4;color:#4a5a68"}[kind]
    return f'<span {id} style="padding:10px 18px;border-radius:999px;font-weight:700;font-size:22px;{st}">{label}</span>'
rowhtml="".join(f'<div style="display:flex;align-items:center;gap:22px;padding:26px 30px;border-top:1px solid rgba(5,47,74,.1)"><span class="mono" style="font-size:20px;color:rgba(5,47,74,.55);width:80px">{h}</span><span style="flex:1;font-weight:600;font-size:30px;color:#052f4a">{n}</span>{chip(l,k)}</div>' for h,n,l,k in rows)
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Reels 01 — check-in por QR Code</title>
<link rel="stylesheet" href="../brand.css"><script src="../brand.js"></script>
<style>html,body{{width:1080px;height:1920px}} .sc{{position:absolute;inset:0;opacity:0}} .c{{position:absolute;left:0;right:0;text-align:center}}</style></head>
<body><div id="root" style="position:relative;width:1080px;height:1920px;overflow:hidden;background:#f0f9ff">

<div id="A" class="sc" style="background:#f0f9ff">
 <div id="scatter" style="position:absolute;left:60px;top:250px"></div><div id="scatter2" style="position:absolute;left:60px;top:1330px"></div>
 <p id="Alab" class="c mono" style="top:700px;font-size:24px;color:rgba(5,47,74,.55)">Recepção de muita clínica</p>
 <div class="c" style="top:770px;font-weight:800;font-size:150px;line-height:1.0;letter-spacing:-.05em;color:#052f4a">
  <div id="A1">Ainda tem</div><div id="A2">fila na</div><div id="A3" style="color:#0069a8">recepção?</div></div>
</div>

<div id="B" class="sc" style="background:#f0f9ff">
 <div id="Bh1" class="c h-l" style="top:330px;color:#052f4a">O paciente chega e<br><span class="accent-light">mostra o QR Code.</span></div>
 <div id="Bh2" class="c h-l" style="top:330px;opacity:0;color:#052f4a">A recepção lê<br><span class="accent-light">o código.</span></div>
 <div id="card" style="position:absolute;left:250px;top:640px;width:580px;height:860px;border-radius:64px;background:#052f4a;padding:16px;box-shadow:0 40px 90px rgba(5,47,74,.22)">
  <div style="position:relative;width:548px;height:828px;border-radius:50px;background:#fff;display:flex;flex-direction:column;align-items:center;padding-top:70px;gap:34px;overflow:hidden">
   <img src="../../assets/logo/logo-horizontal.svg" style="height:44px">
   <p class="mono" style="font-size:20px;color:rgba(5,47,74,.55)">Seu check-in · 14:30</p>
   <div style="position:relative;width:378px;height:378px">{qr}
     <div id="scan" style="position:absolute;left:-20px;right:-20px;height:6px;border-radius:6px;background:#59a7be;box-shadow:0 0 28px 8px rgba(89,167,190,.45);opacity:0"></div>
     <div id="ok" style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center;opacity:0">
       <div style="width:220px;height:220px;border-radius:220px;background:#59a7be;display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 18px rgba(255,255,255,.9)">{CHK(130,"#ffffff",3)}</div></div>
   </div>
   <p style="font-weight:700;font-size:32px;color:#052f4a">Maria Exemplo</p>
   <div id="pill" style="display:flex;align-items:center;gap:12px;padding:16px 28px;border-radius:999px;background:#e3f4fb;color:#0069a8;font-weight:800;font-size:28px;opacity:0">{CHK(30,"#0069a8",3)}Você está na fila</div>
  </div></div>
</div>

<div id="D" class="sc" style="background:#052f4a">
 <div class="c h-l" style="top:330px;color:#fff">E aparece na hora<br><span class="accent-dark">no painel da recepção.</span></div>
 <div id="panel" style="position:absolute;left:90px;right:150px;top:700px;border-radius:40px;background:#fff;overflow:hidden">
  <div style="display:flex;justify-content:space-between;align-items:center;padding:30px">
   <span style="font-weight:800;font-size:34px;color:#052f4a;letter-spacing:-.02em">Fila de hoje</span>
   <span class="mono" style="font-size:18px;color:rgba(5,47,74,.5)">Tempo real</span></div>
  {rowhtml}
  <div id="newrow" style="display:flex;align-items:center;gap:22px;padding:0 30px;height:0;overflow:hidden;border-top:1px solid rgba(5,47,74,.1);background:#f0f9ff">
   <span class="mono" style="font-size:20px;color:rgba(5,47,74,.55);width:80px">14:30</span><span style="flex:1;font-weight:700;font-size:30px;color:#052f4a">Maria Exemplo</span>
   <span id="mchip" style="padding:10px 18px;border-radius:999px;font-weight:700;font-size:22px;background:#fff4e0;color:#9a5b00">Na fila</span></div>
 </div>
 <p id="Dlab" class="c mono" style="top:1420px;font-size:22px;color:rgba(183,211,227,.8)">Sem ficha de papel · sem “qual seu nome?”</p>
</div>

<div id="E" class="sc" style="background:#052f4a">
 <div id="grid" style="position:absolute;left:72px;top:360px"></div>
 <div class="c" style="top:760px;font-weight:800;font-size:150px;line-height:.98;letter-spacing:-.05em;color:#fff"><div id="E1">Check-in</div><div id="E2" style="color:#74d4ff">em segundos.</div></div>
 <img id="Elogo" src="../../assets/logo/logo-horizontal-dark.svg" style="position:absolute;left:50%;top:1150px;height:64px;transform:translateX(-50%)">
 <div id="Ecta" style="position:absolute;left:50%;top:1290px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;padding:24px 40px;border-radius:999px;background:#59a7be;color:#052f4a;font-weight:800;font-size:34px;white-space:nowrap">Comece grátis · link na bio</div>
</div>
</div>
<script>
const $=id=>document.getElementById(id);
scatterField($('scatter'),{{w:960,h:390,n:40,r:14,sw:3,seed:4,color:'#052f4a',op:.18}});scatterField($('scatter2'),{{w:960,h:380,n:40,r:14,sw:3,seed:8,color:'#052f4a',op:.18}});
const G=markField($('grid'),{{cols:14,rows:5,gap:71,r:10,sw:2.6,seed:9,t:()=>0}});
// pre-build wave grid manually for animation
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), E=x=>1-Math.pow(1-cl(x),3), EIO=x=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}};
const seg=(t,a,b)=>cl((t-a)/(b-a));
function rise(el,p,dy=60){{el.style.opacity=p;el.style.transform=`translateY(${{(1-E(p))*dy}}px)`}}
// grid wave: rebuild marks per frame
const gridEl=$('grid');
function drawGrid(t){{gridEl.innerHTML='';markField(gridEl,{{cols:14,rows:5,gap:71,r:10,sw:2.6,seed:9,plusOp:.32,t:(i,j,c,r)=>cl((t*1.25)*(c+6)-i-j*.35-1)>0.5?1:0}})}}
function render(t){{
 const T=[0,2.8,10,14.6,18.5], xf=.35;
 const op=(a,b)=>cl(Math.min((t-a)/xf+1, (b-t)/xf+ (b>=18.5?99:0)));
 $('A').style.opacity=t<2.8+xf?(t<2.8?1:1-seg(t,2.8,2.8+xf)):0;
 $('B').style.opacity=t>=2.8&&t<10+xf?(t<2.8+xf?seg(t,2.8,2.8+xf):(t<10?1:1-seg(t,10,10+xf))):0;
 $('D').style.opacity=t>=10&&t<14.6+xf?(t<10+xf?seg(t,10,10+xf):(t<14.6?1:1-seg(t,14.6,14.6+xf))):0;
 $('E').style.opacity=t>=14.6?seg(t,14.6,14.6+xf):0;
 // A
 $('scatter').style.transform=`rotate(${{Math.sin(t*2)*1.2}}deg) translateY(${{Math.sin(t*1.7)*8}}px)`;$('scatter2').style.transform=`rotate(${{-Math.sin(t*1.8)*1.2}}deg) translateY(${{Math.cos(t*1.5)*8}}px)`;
 rise($('Alab'),seg(t,.1,.6),30); rise($('A1'),seg(t,.2,.75)); rise($('A2'),seg(t,.55,1.1)); rise($('A3'),seg(t,.9,1.45));
 // B
 const bh=seg(t,3.0,3.6); $('Bh1').style.opacity=bh*(1-seg(t,6.1,6.45)); $('Bh1').style.transform=`translateY(${{(1-E(bh))*40}}px)`;
 $('Bh2').style.opacity=seg(t,6.45,6.85); 
 const cp=E(seg(t,3.2,4.3)); $('card').style.transform=`translateY(${{(1-cp)*700}}px)`;
 const sp=seg(t,6.6,7.9); $('scan').style.opacity=sp>0&&sp<1?1:0; $('scan').style.top=(EIO(sp)*370)+'px';
 const ok=seg(t,7.95,8.35); $('ok').style.opacity=ok; $('ok').style.transform=`scale(${{.6+.4*E(ok)+.06*Math.sin(Math.PI*ok)}})`;
 rise($('pill'),seg(t,8.4,8.9),30);
 // D
 const nr=EIO(seg(t,10.9,11.6)); $('newrow').style.height=(nr*104)+'px'; $('newrow').style.paddingTop='0';
 const hl=seg(t,11.6,12.4); $('newrow').style.background=`rgba(240,249,255,${{1-hl*.0}})`;
 rise($('Dlab'),seg(t,12.4,13),20);
 const chipP=seg(t,12.9,13.1); // status changes to "Na fila" already; pulse
 $('mchip').style.transform=`scale(${{1+.12*Math.sin(Math.PI*seg(t,11.6,12.1))}})`;
 // E
 if(t>=14.5){{drawGrid(Math.max(0,t-14.8));}}
 rise($('E1'),seg(t,15.0,15.5)); rise($('E2'),seg(t,15.3,15.8)); rise($('Elogo'),seg(t,16.0,16.5),20);
 $('Elogo').style.transform+=' translateX(-50%)'; $('Elogo').style.transform=`translateX(-50%) translateY(${{(1-E(seg(t,16,16.5)))*20}}px)`;
 const c=seg(t,16.4,16.9); $('Ecta').style.opacity=c; $('Ecta').style.transform=`translateX(-50%) translateY(${{(1-E(c))*20}}px)`;
}}
render(0);
</script></body></html>'''
open('reels.html','w').write(html); print('ok')
