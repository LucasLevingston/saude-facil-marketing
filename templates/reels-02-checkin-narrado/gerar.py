import random, json, sys
TL=json.load(open(sys.argv[1]))  # {"lines":[{"s":..,"d":..,"pause":..}], "end":..}
L=TL["lines"]
r=random.Random(7); N=21; s=18; cells=[]
def finder(x,y): return (f'<rect x="{x*s}" y="{y*s}" width="{7*s}" height="{7*s}" rx="10" fill="#052f4a"/><rect x="{x*s+s}" y="{y*s+s}" width="{5*s}" height="{5*s}" rx="6" fill="#fff"/><rect x="{x*s+2*s}" y="{y*s+2*s}" width="{3*s}" height="{3*s}" rx="4" fill="#052f4a"/>')
for i in range(N):
    for j in range(N):
        if (i<8 and j<8) or (i<8 and j>12) or (i>12 and j<8): continue
        if r.random()<.5: cells.append(f'<rect x="{j*s+1.5}" y="{i*s+1.5}" width="{s-3}" height="{s-3}" rx="3" fill="#052f4a"/>')
qr=f'<svg width="378" height="378" viewBox="0 0 378 378" aria-hidden="true">{"".join(cells)}{finder(0,0)}{finder(14,0)}{finder(0,14)}</svg>'
CHK=lambda sz,c,w: f'<svg width="{sz}" height="{sz}" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
rows=[("13:30","Carlos Exemplo","Concluído","background:#e6f4f7;color:#2f7f96"),("14:00","João Exemplo","Em atendimento","background:#e3f4fb;color:#0069a8"),("14:15","Ana Exemplo","Na fila","background:#fff4e0;color:#9a5b00")]
rowhtml="".join(f'<div style="display:flex;align-items:center;gap:22px;padding:26px 30px;border-top:1px solid rgba(5,47,74,.1)"><span class="mono" style="font-size:20px;color:rgba(5,47,74,.55);width:80px">{h}</span><span style="flex:1;font-weight:600;font-size:30px;color:#052f4a">{n}</span><span style="padding:10px 18px;border-radius:999px;font-weight:700;font-size:22px;{st}">{l}</span></div>' for h,n,l,st in rows)
LOGO='''<svg width="300" height="300" viewBox="0 0 120 120" aria-hidden="true"><defs>
<linearGradient id="lg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#00a6f4"/><stop offset=".5" stop-color="#0069a8"/><stop offset="1" stop-color="#052f4a"/></linearGradient>
<linearGradient id="lk" x1="0" y1="1" x2="1" y2="0"><stop offset="0" stop-color="#59a7be"/><stop offset="1" stop-color="#00a6f4"/></linearGradient></defs>
<g id="lcross" fill="url(#lg)"><rect x="38" y="10" width="36" height="100" rx="12"/><rect x="6" y="42" width="100" height="36" rx="12"/></g>
<path id="lgap" d="M33 60l16 16 52-55" fill="none" stroke="#f0f9ff" stroke-width="17" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/>
<path id="lchk" d="M33 60l16 16 52-55" fill="none" stroke="url(#lk)" stroke-width="9" stroke-linecap="round" stroke-linejoin="round" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1"/></svg>'''
html=f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Reels 02 — check-in narrado</title>
<link rel="stylesheet" href="../brand.css"><script src="../brand.js"></script>
<style>html,body{{width:1080px;height:1920px}} .sc{{position:absolute;inset:0;opacity:0}} .c{{position:absolute;left:0;right:0;text-align:center}}
.chipq{{display:flex;align-items:center;gap:14px;padding:22px 34px;border-radius:999px;background:#fff;border:2px solid rgba(5,47,74,.12);font-weight:700;font-size:34px;color:#052f4a;box-shadow:0 14px 30px rgba(5,47,74,.08)}}
.dot{{width:22px;height:22px;border-radius:22px;border:2.5px solid #0069a8}}</style></head>
<body><div id="root" style="position:relative;width:1080px;height:1920px;overflow:hidden;background:#f0f9ff">

<div id="A" class="sc" style="background:#f0f9ff">
 <div id="scatter" style="position:absolute;left:60px;top:250px"></div><div id="scatter2" style="position:absolute;left:60px;top:1420px"></div>
 <p id="Alab" class="c mono" style="top:660px;font-size:24px;color:rgba(5,47,74,.55)">Pergunta rápida</p>
 <div class="c" style="top:730px;font-weight:800;font-size:124px;line-height:1.0;letter-spacing:-.05em;color:#052f4a">
  <div id="A1">Sua recepção</div><div id="A2">ainda tem fila</div><div id="A3" style="color:#0069a8">e ficha de papel?</div></div>
 <div style="position:absolute;left:0;right:0;top:1150px;display:flex;justify-content:center;gap:26px">
  <div id="q1" class="chipq"><span class="dot"></span>Sim, todo dia</div><div id="q2" class="chipq"><span class="dot"></span>Já resolvi</div></div>
 <p id="Aq" class="c mono" style="top:1290px;font-size:22px;color:rgba(5,47,74,.55)">Responde aqui nos comentários</p>
</div>

<div id="L" class="sc" style="background:#f0f9ff">
 <div id="logo" style="position:absolute;left:390px;top:620px">{LOGO}</div>
 <p class="c" style="top:990px;font-size:96px;line-height:1;letter-spacing:-.04em"><span id="w1" style="font-weight:800;color:#052f4a">Saúde</span> <span id="w2" style="font-weight:500;color:#0069a8">Fácil</span></p>
 <p id="Llab" class="c mono" style="top:1130px;font-size:24px;color:rgba(5,47,74,.55)">Olha só como fica</p>
</div>

<div id="B" class="sc" style="background:#f0f9ff">
 <div id="Bh1" class="c h-l" style="top:330px;color:#052f4a">O paciente chega e<br><span class="accent-light">mostra o QR Code.</span></div>
 <div id="Bh2" class="c h-l" style="top:330px;opacity:0;color:#052f4a">A recepção lê<br><span class="accent-light">o código.</span></div>
 <div id="Bh3" class="c h-l" style="top:330px;opacity:0;color:#052f4a">E pronto:<br><span class="accent-light">já está na fila.</span></div>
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
 <div class="c h-l" style="top:330px;color:#fff">E o painel atualiza<br><span class="accent-dark">na hora, pra equipe toda.</span></div>
 <div id="panel" style="position:absolute;left:90px;right:90px;top:720px;border-radius:40px;background:#fff;overflow:hidden">
  <div style="display:flex;justify-content:space-between;align-items:center;padding:30px">
   <span style="font-weight:800;font-size:34px;color:#052f4a;letter-spacing:-.02em">Fila de hoje</span>
   <span id="live" class="mono" style="display:flex;align-items:center;gap:10px;font-size:18px;color:rgba(5,47,74,.55)"><span id="livedot" style="width:12px;height:12px;border-radius:12px;background:#59a7be"></span>Tempo real</span></div>
  {rowhtml}
  <div id="newrow" style="display:flex;align-items:center;gap:22px;padding:0 30px;height:0;overflow:hidden;border-top:1px solid rgba(5,47,74,.1);background:#f0f9ff">
   <span class="mono" style="font-size:20px;color:rgba(5,47,74,.55);width:80px">14:30</span><span style="flex:1;font-weight:700;font-size:30px;color:#052f4a">Maria Exemplo</span>
   <span id="mchip" style="padding:10px 18px;border-radius:999px;font-weight:700;font-size:22px;background:#fff4e0;color:#9a5b00">Na fila</span></div>
 </div>
 <p id="Dlab" class="c mono" style="top:1430px;font-size:22px;color:rgba(183,211,227,.8)">Recepção · profissional · gestor</p>
</div>

<div id="E" class="sc" style="background:#052f4a">
 <div id="grid" style="position:absolute;left:72px;top:330px"></div>
 <div class="c" style="top:690px;font-weight:800;font-size:116px;line-height:1.0;letter-spacing:-.05em;color:#fff"><div id="E1">Quer isso na</div><div id="E2" style="color:#74d4ff">sua clínica?</div></div>
 <div id="cbox" style="position:absolute;left:150px;right:150px;top:1010px;height:110px;border-radius:999px;background:#fff;display:flex;align-items:center;padding:0 22px 0 40px;gap:18px">
  <span style="font-weight:500;font-size:34px;color:rgba(5,47,74,.4)" id="cph">Adicione um comentário…</span>
  <span id="ctxt" style="font-weight:800;font-size:44px;color:#052f4a;letter-spacing:.02em"></span><span id="caret" style="width:4px;height:46px;background:#0069a8"></span>
  <span style="flex:1"></span>
  <span id="csend" style="width:72px;height:72px;border-radius:72px;background:#59a7be;display:flex;align-items:center;justify-content:center"><svg width="34" height="34" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="#052f4a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></span></div>
 <p id="Ehint" class="c mono" style="top:1150px;font-size:24px;color:rgba(183,211,227,.85)">Comenta FILA aqui embaixo</p>
 <div id="Ecta" style="position:absolute;left:50%;top:1250px;transform:translateX(-50%);display:flex;align-items:center;gap:14px;padding:24px 40px;border-radius:999px;border:2px solid #59a7be;color:#fff;font-weight:700;font-size:32px;white-space:nowrap">Comece grátis · link na bio</div>
 <img id="Elogo" src="../../assets/logo/logo-horizontal-dark.svg" style="position:absolute;left:50%;top:1400px;height:56px;transform:translateX(-50%)">
</div>
</div>
<script>
const TL={json.dumps(TL)}; const Ln=TL.lines;
const $=id=>document.getElementById(id);
scatterField($('scatter'),{{w:960,h:360,n:38,r:14,sw:3,seed:4,color:'#052f4a',op:.18}});scatterField($('scatter2'),{{w:960,h:300,n:32,r:14,sw:3,seed:8,color:'#052f4a',op:.18}});
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), E=x=>1-Math.pow(1-cl(x),3), EIO=x=>{{x=cl(x);return x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}}, B=x=>{{x=cl(x);const c1=1.70158,c3=c1+1;return 1+c3*Math.pow(x-1,3)+c1*Math.pow(x-1,2)}};
const seg=(t,a,b)=>cl((t-a)/(b-a));
function rise(el,p,dy=50,extra=''){{el.style.opacity=p;el.style.transform=`${{extra}} translateY(${{(1-E(p))*dy}}px)`}}
const gridEl=$('grid'); let lastG=-1;
function drawGrid(v){{const q=Math.round(v*30)/30; if(q===lastG)return; lastG=q; gridEl.innerHTML='';markField(gridEl,{{cols:14,rows:4,gap:71,r:10,sw:2.6,seed:9,plusOp:.32,t:(i,j,c,r)=>((q*1.25)*(c+6)-i-j*.35-1)>0.5?1:0}})}}
// cena i começa um pouco antes da fala i
const S=Ln.map(l=>l.s-0.25); S.push(TL.end); const xf=.32;
function vis(k,t){{const a=S[k],b=S[k+1]; if(t<a-xf||t>b+xf)return 0; if(t<a)return k===0?1:0; if(t<a+xf&&k>0)return seg(t,a,a+xf); if(t>b&&k<S.length-2)return 1-seg(t,b,b+xf); return 1}}
function render(t){{
 const sceneOf=[ 'A','L','B','B','D','E'];
 const op={{A:0,L:0,B:0,D:0,E:0}};
 for(let k=0;k<6;k++){{op[sceneOf[k]]=Math.max(op[sceneOf[k]],vis(k,t))}}
 // B ocupa as falas 2 e 3 sem fade entre elas
 if(t>=S[2]&&t<S[4]) op.B=Math.max(op.B, (t<S[2]+xf?seg(t,S[2],S[2]+xf):1));
 for(const k in op) $(k).style.opacity=op[k];
 const l0=Ln[0],l1=Ln[1],l2=Ln[2],l3=Ln[3],l4=Ln[4],l5=Ln[5];
 // A
 $('scatter').style.transform=`rotate(${{Math.sin(t*2)*1.2}}deg) translateY(${{Math.sin(t*1.7)*8}}px)`;$('scatter2').style.transform=`rotate(${{-Math.sin(t*1.8)*1.2}}deg) translateY(${{Math.cos(t*1.5)*8}}px)`;
 rise($('Alab'),seg(t,.05,.45),24); rise($('A1'),seg(t,l0.s,l0.s+.45)); rise($('A2'),seg(t,l0.s+l0.d*.33,l0.s+l0.d*.33+.45)); rise($('A3'),seg(t,l0.s+l0.d*.62,l0.s+l0.d*.62+.45));
 const qa=l0.s+l0.d+.05; const q1=seg(t,qa,qa+.35), q2=seg(t,qa+.15,qa+.5);
 $('q1').style.opacity=q1; $('q1').style.transform=`scale(${{.85+.15*B(q1)}})`; $('q2').style.opacity=q2; $('q2').style.transform=`scale(${{.85+.15*B(q2)}})`;
 rise($('Aq'),seg(t,qa+.4,qa+.8),16);
 // L — logo se desenha
 const la=l1.s-.1; const cr=seg(t,la,la+.45); $('lcross').style.opacity=cr; $('lcross').style.transformOrigin='56px 60px'; $('lcross').style.transform=`scale(${{.7+.3*B(cr)}})`;
 const ck=EIO(seg(t,la+.45,la+1.05)); $('lgap').style.strokeDashoffset=1-ck; $('lchk').style.strokeDashoffset=1-ck;
 rise($('w1'),seg(t,la+.7,la+1.1),20); rise($('w2'),seg(t,la+.85,la+1.25),20); rise($('Llab'),seg(t,la+1.1,la+1.5),16);
 // B
 const bh=seg(t,l2.s-.1,l2.s+.35); $('Bh1').style.opacity=bh*(1-seg(t,l3.s-.2,l3.s+.1)); $('Bh1').style.transform=`translateY(${{(1-E(bh))*40}}px)`;
 const p3=l3.s+l3.pause; // instante da pausa dentro da fala 4
 $('Bh2').style.opacity=seg(t,l3.s-.05,l3.s+.3)*(1-seg(t,p3-.05,p3+.2)); $('Bh3').style.opacity=seg(t,p3+.1,p3+.4);
 const cp=E(seg(t,l2.s,l2.s+1.0)); $('card').style.transform=`translateY(${{(1-cp)*700}}px)`;
 const sp=seg(t,l3.s+.15,p3-.05); $('scan').style.opacity=sp>0&&sp<1?1:0; $('scan').style.top=(EIO(sp)*370)+'px';
 const ok=seg(t,p3,p3+.35); $('ok').style.opacity=ok; $('ok').style.transform=`scale(${{.6+.4*B(ok)}})`;
 const pl=seg(t,p3+.45,p3+.8); $('pill').style.opacity=pl; $('pill').style.transform=`scale(${{.9+.1*B(pl)}})`;
 // D
 const nr=EIO(seg(t,l4.s+.35,l4.s+.95)); $('newrow').style.height=(nr*104)+'px';
 $('mchip').style.transform=`scale(${{1+.12*Math.sin(Math.PI*seg(t,l4.s+.95,l4.s+1.4))}})`;
 $('livedot').style.opacity=.45+.55*Math.abs(Math.sin(t*3));
 rise($('Dlab'),seg(t,l4.s+1.2,l4.s+1.6),16);
 // E
 if(t>=l5.s-.6) drawGrid(Math.max(0,t-(l5.s-.4)));
 rise($('E1'),seg(t,l5.s-.1,l5.s+.3)); rise($('E2'),seg(t,l5.s+.15,l5.s+.55));
 const cb=seg(t,l5.s+.7,l5.s+1.05); $('cbox').style.opacity=cb; $('cbox').style.transform=`translateY(${{(1-E(cb))*30}}px)`;
 const ty0=TL.typeAt; const nch=Math.floor(cl((t-ty0)/.6)*4.0001); const word='FILA'.slice(0,nch);
 $('ctxt').textContent=word; $('cph').style.display=nch>0?'none':'inline'; $('caret').style.opacity=(Math.floor(t*2.4)%2===0||nch<4)?1:0;
 const sent=seg(t,ty0+.85,ty0+1.1); $('csend').style.transform=`scale(${{1+.18*Math.sin(Math.PI*sent)}})`;
 rise($('Ehint'),seg(t,ty0-.3,ty0+.1),16);
 rise($('Ecta'),seg(t,TL.ctaAt,TL.ctaAt+.4),20,'translateX(-50%)'); rise($('Elogo'),seg(t,TL.ctaAt+.35,TL.ctaAt+.75),16,'translateX(-50%)');
}}
render(0);
</script></body></html>'''
open(sys.argv[2],'w').write(html); print('ok')
