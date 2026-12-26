import pathlib
D=pathlib.Path('.')
def page(n,body,script="",title=""):
    return f'''<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><title>Slide {n:02d} — {title}</title>
<link rel="stylesheet" href="../brand.css"><script src="../brand.js"></script></head>
<body>{body}
<script>{script}</script></body></html>'''
def meta(n,label): return f'<div class="meta"><span>Saúde Fácil</span><span class="rule"></span><span>{label}</span><span class="rule" style="flex:0 0 40px"></span><span>{n:02d} / 06</span></div>'
def foot(left,right="Arraste →"): return f'<div class="foot"><span>{left}</span><span class="rule"></span><span>{right}</span></div>'
CHK='<svg width="{s}" height="{s}" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7" fill="none" stroke="{c}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round"/></svg>'
def chk(s,c,w=2.4): return CHK.format(s=s,c=c,w=w)

# 1 — capa
s1=page(1,f'''<div class="slide dark">{meta(1,"Apresentação")}
<img class="abs" src="../../assets/logo/logo-horizontal-dark.svg" style="left:72px;top:150px;height:58px">
<div class="abs" style="left:72px;right:72px;top:286px">
<h1 class="h-xl">Sua clínica<br>organizada.</h1>
<p class="h-xl soft accent-dark" style="margin-top:18px">Seu paciente<br>sem fila.</p></div>
<div id="f" class="abs" style="left:72px;top:862px"></div>
{foot("Fig. 01 — da espera à confirmação")}</div>''',
"markField(document.getElementById('f'),{cols:21,rows:8,gap:46.2,r:7,sw:2,seed:11,t:(i,j,c,r)=>Math.pow(i/(c-1),1.6)});",title="capa")

# 2 — antes
rows=[("01","Agenda no caderno."),("02","WhatsApp um por um."),("03","Fila na recepção.")]
lines="".join(f'''<div style="display:flex;align-items:baseline;gap:36px;padding:34px 0;border-top:1px solid rgba(5,47,74,.14)">
<span class="mono" style="font-size:18px;color:rgba(5,47,74,.5);width:40px">{i}</span>
<span style="position:relative;font-weight:700;font-size:62px;letter-spacing:-.035em;color:rgba(5,47,74,.42)">{t}<span style="position:absolute;left:-4px;right:-4px;top:54%;height:3px;background:#052f4a;opacity:.55"></span></span></div>''' for i,t in rows)
s2=page(2,f'''<div class="slide light">{meta(2,"Antes")}
<div id="sc" class="abs" style="left:540px;top:130px"></div>
<p class="mono abs" style="left:72px;top:190px;font-size:18px;color:rgba(5,47,74,.55)">A rotina de muita clínica</p>
<div class="abs" style="left:72px;right:72px;top:470px">{lines}<div style="border-top:1px solid rgba(5,47,74,.14)"></div></div>
<p class="abs h-l" style="left:72px;right:72px;top:1048px;color:#0069a8">Dá para ser<br>mais fácil.</p>
{foot("Fig. 02 — sinais dispersos")}</div>''',
"scatterField(document.getElementById('sc'),{w:470,h:300,n:46,r:9,sw:2,seed:5,color:'#052f4a',op:.22});",title="antes")

# 3 — paciente marca
SC=412/390
ys=[289,402,598]
call=[("01","Escolhe o profissional"),("02","Data e horário"),("03","Presencial ou on-line")]
px=560; screen_top=470+14
callouts="".join(f'''<div class="abs" style="left:72px;top:{screen_top+int(y*SC)-22}px;width:{px-72}px;display:flex;align-items:center;gap:18px">
<span class="mono" style="font-size:17px;color:#0069a8">{i}</span><span style="font-weight:600;font-size:27px;color:#052f4a;white-space:nowrap">{t}</span>
<span style="flex:1;height:1px;background:#0069a8;opacity:.55;margin-left:6px"></span><span style="width:9px;height:9px;border-radius:9px;background:#0069a8"></span></div>''' for (i,t),y in zip(call,ys))
s3=page(3,f'''<div class="slide white">{meta(3,"Paciente")}
<h2 class="abs h-l" style="left:72px;right:72px;top:150px">O paciente marca<br>e paga <span class="accent-light">pelo celular.</span></h2>
<div class="abs" style="left:{px}px;top:470px;width:440px;height:730px;border-radius:54px;background:#052f4a;padding:14px;box-shadow:0 30px 70px rgba(5,47,74,.18)">
<div style="width:412px;height:702px;border-radius:42px;overflow:hidden;background:#fff">
<img src="../../assets/telas/03_create_appointment_mobile.png" style="width:412px;display:block"></div></div>
{callouts}
<p class="abs" style="left:72px;top:{screen_top+int(598*SC)+44}px;width:440px;font-weight:500;font-size:24px;line-height:1.4;color:rgba(5,47,74,.7)">Pagamento por Pix ou cartão,<br>via Mercado Pago.</p>
{foot("Fig. 03 — agendamento")}</div>''',title="paciente")

# 4 — QR code
import random
r=random.Random(7); N=21; s=16; cells=[]
def finder(x,y): return (f'<rect x="{x*s}" y="{y*s}" width="{7*s}" height="{7*s}" rx="9" fill="#052f4a"/><rect x="{x*s+s}" y="{y*s+s}" width="{5*s}" height="{5*s}" rx="5" fill="#fff"/><rect x="{x*s+2*s}" y="{y*s+2*s}" width="{3*s}" height="{3*s}" rx="4" fill="#052f4a"/>')
for i in range(N):
    for j in range(N):
        if (i<8 and j<8) or (i<8 and j>12) or (i>12 and j<8): continue
        if r.random()<.5: cells.append(f'<rect x="{j*s+1.5}" y="{i*s+1.5}" width="{s-3}" height="{s-3}" rx="3" fill="#052f4a"/>')
qr=f'<svg width="336" height="336" viewBox="0 0 336 336" role="img" aria-label="QR Code ilustrativo">{"".join(cells)}{finder(0,0)}{finder(14,0)}{finder(0,14)}</svg>'
steps=["Agendado","Na fila","Em atendimento","Concluído"]
xs=[72+i*312 for i in range(4)]
cx=[150,410,670,930]
pipe='<div class="abs" style="left:150px;width:780px;top:1131px;height:2px;background:rgba(116,212,255,.35)"></div>'+"".join(
 f'''<div class="abs" style="left:{cx[i]-24}px;top:1108px;width:48px;height:48px;border-radius:48px;display:flex;align-items:center;justify-content:center;{('background:#59a7be' if i==3 else 'background:#052f4a;border:2px solid '+('#74d4ff' if i==1 else 'rgba(116,212,255,.45)'))}">{chk(26,'#052f4a',3) if i==3 else ('<span style="width:12px;height:12px;border-radius:12px;background:#74d4ff"></span>' if i==1 else '')}</div>
<p class="abs mono" style="left:{cx[i]-120}px;width:240px;top:1176px;text-align:center;font-size:16px;color:{'#ffffff' if i==1 else 'rgba(183,211,227,.75)'}">{t}</p>''' for i,t in enumerate(steps))
s4=page(4,f'''<div class="slide dark">{meta(4,"Recepção")}
<h2 class="abs h-l" style="left:72px;right:72px;top:150px">Na chegada, mostra<br>o QR Code e <span class="accent-dark">entra<br>na fila.</span></h2>
<div class="abs" style="left:322px;top:520px;width:436px;height:510px;border-radius:40px;background:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:30px">
{qr}<div style="display:flex;align-items:center;gap:10px;padding:12px 22px;border-radius:999px;background:#e3f4fb;color:#0069a8;font-weight:700;font-size:23px">{chk(24,'#0069a8',3)}Você está na fila</div></div>
{pipe}
{foot("Fig. 04 — status em tempo real")}</div>''',title="recepcao")

# 5 — profissional
items=[("01","Resumo do dia"),("02","Consultas"),("03","Sem papel")]
cols="".join(f'''<div style="flex:1;border-top:1px solid rgba(5,47,74,.18);padding-top:22px;display:flex;flex-direction:column;gap:14px">
<span class="mono" style="font-size:16px;color:rgba(5,47,74,.5)">{i}</span>
<span style="display:flex;align-items:center;gap:12px;font-weight:700;font-size:34px;letter-spacing:-.02em">{chk(30,'#59a7be',3)}{t}</span></div>''' for i,t in items)
s5=page(5,f'''<div class="slide white">{meta(5,"Profissional")}
<h2 class="abs h-l" style="left:72px;right:72px;top:150px">E você vê o seu dia<br><span class="accent-light">num lugar só.</span></h2>
<div class="abs" style="left:72px;top:470px;width:936px;border-radius:22px;overflow:hidden;border:1px solid rgba(5,47,74,.14);box-shadow:0 30px 70px rgba(5,47,74,.12);background:#fff">
<div style="height:40px;background:#f0f9ff;border-bottom:1px solid rgba(5,47,74,.1);display:flex;align-items:center;gap:9px;padding:0 18px">
<span style="width:11px;height:11px;border-radius:11px;background:rgba(5,47,74,.18)"></span><span style="width:11px;height:11px;border-radius:11px;background:rgba(5,47,74,.18)"></span><span style="width:11px;height:11px;border-radius:11px;background:rgba(5,47,74,.18)"></span></div>
<div style="height:475px;overflow:hidden;position:relative"><div style="position:absolute;left:0;top:0;width:1920px;height:1080px;transform-origin:0 0;transform:scale(.6985) translate(-60px,-210px)"><img src="../../assets/telas/01_dashboard_desktop.png" style="width:1920px;display:block"><span style="position:absolute;left:136px;top:532px;width:300px;height:30px;background:#fff;font:600 16px Jakarta,sans-serif;color:#0f1720;display:flex;align-items:center;padding-left:8px">Ana Exemplo</span><span style="position:absolute;left:136px;top:603px;width:300px;height:30px;background:#fff;font:600 16px Jakarta,sans-serif;color:#0f1720;display:flex;align-items:center;padding-left:8px">Carlos Exemplo</span><span style="position:absolute;left:136px;top:674px;width:300px;height:30px;background:#fff;font:600 16px Jakarta,sans-serif;color:#0f1720;display:flex;align-items:center;padding-left:8px">Paciente Exemplo</span><span style="position:absolute;left:136px;top:745px;width:300px;height:30px;background:#fff;font:600 16px Jakarta,sans-serif;color:#0f1720;display:flex;align-items:center;padding-left:8px">Maria Exemplo</span><span style="position:absolute;left:136px;top:816px;width:300px;height:30px;background:#fff;font:600 16px Jakarta,sans-serif;color:#0f1720;display:flex;align-items:center;padding-left:8px">João Exemplo</span></div></div></div><p class="mono abs" style="right:72px;top:1000px;font-size:14px;color:rgba(5,47,74,.45)">Dados ilustrativos</p>
<div class="abs" style="left:72px;right:72px;top:1060px;display:flex;gap:40px">{cols}</div>
{foot("Fig. 05 — painel do profissional")}</div>''',title="profissional")

# 6 — CTA
circles="".join(f'<div style="width:148px;height:148px;border-radius:148px;border:2px solid #59a7be;display:flex;align-items:center;justify-content:center">{chk(70,"#59a7be",2.2)}</div>' for _ in range(5))
s6=page(6,f'''<div class="slide dark">{meta(6,"Comece agora")}
<h2 class="abs" style="left:72px;right:72px;top:210px;font-weight:800;font-size:150px;line-height:.98;letter-spacing:-.05em">Comece<br><span class="accent-dark">grátis.</span></h2>
<div class="abs" style="left:72px;right:72px;top:640px;display:flex;justify-content:space-between">{circles}</div>
<p class="abs" style="left:72px;right:72px;top:828px;font-weight:500;font-size:40px;letter-spacing:-.02em;color:#fff">5 agendamentos por profissional,<br><span style="color:rgba(183,211,227,.85)">sem pagar nada.</span></p>
<div class="abs" style="left:72px;top:1010px;display:inline-flex;align-items:center;gap:14px;padding:22px 36px;border-radius:999px;background:#59a7be;color:#052f4a;font-weight:800;font-size:32px">Toque no link da bio
<svg width="30" height="30" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="#052f4a" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
<img class="abs" src="../../assets/logo/logo-horizontal-dark.svg" style="right:72px;top:1024px;height:46px">
{foot("Fig. 06 — convite","Saúde Fácil")}</div>''',title="cta")
for i,c in enumerate([s1,s2,s3,s4,s5,s6],1): (D/f'slide-{i:02d}.html').write_text(c)
print('ok')
