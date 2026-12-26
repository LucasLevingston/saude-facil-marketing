/* Saúde Fácil — motion.js
   Biblioteca de movimento determinística, no espírito do Framer Motion, para páginas filmadas quadro a quadro
   por render(t). Nada aqui usa relógio próprio (sem CSS transition/animation, setTimeout ou requestAnimationFrame):
   todo estado sai do tempo que você passa. Mesmo t → mesmo quadro.

   Uso numa página: <script src="../motion.js"></script>  →  objeto global M.

   Convenção de tempo
   - dt = t - início do efeito, em segundos. dt <= 0 → estado inicial; dt grande → estado final.
   - Os efeitos devolvem um "fragmento" de estilo {opacity, transform, filter, clipPath};
     M.apply(el, ...fragmentos) junta tudo: opacidades se multiplicam, transforms e filtros se encadeiam.
     Use {transform:'translateX(-50%)'} como PRIMEIRO fragmento quando o elemento já depende de um transform base
     (assim scale/translate do efeito ficam centrados no elemento).
   - Atalhos que já aplicam: M.fadeUp(el, dt, o), M.scaleIn(el, dt, o), M.blurIn(el, dt, o), M.maskReveal(el, dt, o).
   - Efeitos que desenham filhos (lightSweep, ripple, particles) recebem o elemento hospedeiro e criam os filhos
     uma única vez (idempotente); depois só atualizam estilo.
*/
(function (g) {
  const M = {};
  const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
  M.clamp = cl;
  M.mix = (a, b, p) => a + (b - a) * p;
  M.seg = (t, a, b) => cl((t - a) / (b - a));               // progresso linear 0..1 de t entre a e b
  M.ease = {
    linear: x => cl(x),
    out: x => 1 - Math.pow(1 - cl(x), 3),
    in: x => Math.pow(cl(x), 3),
    inOut: x => { x = cl(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; },
    outExpo: x => { x = cl(x); return x === 1 ? 1 : 1 - Math.pow(2, -10 * x); },
    sine: x => .5 - .5 * Math.cos(Math.PI * cl(x)),
  };

  /* ---------- spring analítica ----------
     Mola massa–mola–amortecedor partindo de 0 (velocidade 0) rumo a 1, resolvida em forma fechada.
     spring(dt, {stiffness, damping, mass}) → posição (pode passar de 1 nas molas elásticas). */
  M.presets = {
    suave:        { stiffness: 120, damping: 20, mass: 1 },  // ~0,55 s, sem overshoot visível (ζ≈0,91)
    firme:        { stiffness: 260, damping: 30, mass: 1 },  // ~0,35 s, decidido (ζ≈0,93)
    elasticoLeve: { stiffness: 190, damping: 17, mass: 1 },  // ~0,6 s, overshoot ~8% (ζ≈0,62)
    lento:        { stiffness: 70,  damping: 16, mass: 1 },  // ~0,7 s, para entradas grandes (ζ≈0,96)
  };
  M.presets['elástico-leve'] = M.presets.elasticoLeve;
  function cfgOf(c) { return typeof c === 'string' ? (M.presets[c] || M.presets.suave) : Object.assign({}, M.presets.suave, c || {}); }
  M.spring = function (dt, c) {
    if (dt <= 0) return 0;
    const { stiffness: k, damping: d, mass: m } = cfgOf(c);
    const w0 = Math.sqrt(k / m), z = d / (2 * Math.sqrt(k * m));
    let x;
    if (z < 1) {            // subamortecida
      const wd = w0 * Math.sqrt(1 - z * z);
      x = 1 - Math.exp(-z * w0 * dt) * (Math.cos(wd * dt) + (z * w0 / wd) * Math.sin(wd * dt));
    } else if (z === 1) {   // crítica
      x = 1 - (1 + w0 * dt) * Math.exp(-w0 * dt);
    } else {                // superamortecida
      const s = Math.sqrt(z * z - 1), r1 = -w0 * (z - s), r2 = -w0 * (z + s);
      const c2 = r1 / (r2 - r1), c1 = -1 - c2;               // x(0)=0, x'(0)=0
      x = 1 + c1 * Math.exp(r1 * dt) + c2 * Math.exp(r2 * dt);
    }
    return Math.abs(1 - x) < 1e-4 && dt > .05 ? 1 : x;
  };
  /* tempo aproximado para assentar (|1-x| < 0,5%) — útil para planejar a tabela de cues */
  M.settle = function (c) { const { stiffness: k, damping: d, mass: m } = cfgOf(c); const w0 = Math.sqrt(k / m), z = d / (2 * Math.sqrt(k * m)); return Math.log(200) / (Math.min(z, 1) * w0); };

  /* stagger: atraso do i-ésimo item (gap em s). from='center' espalha a partir do meio de n itens. */
  M.stagger = (i, gap = .06, o = {}) => (o.from === 'center' && o.n ? Math.abs(i - (o.n - 1) / 2) : i) * gap;

  /* ---------- composição ---------- */
  M.apply = function (el, ...frags) {
    let op = 1, tr = [], fi = [], clip = null;
    for (const f of frags) {
      if (!f) continue;
      if (f.opacity != null) op *= f.opacity;
      if (f.transform) tr.push(f.transform);
      if (f.filter) fi.push(f.filter);
      if (f.clipPath) clip = f.clipPath;
    }
    el.style.opacity = +cl(op).toFixed(4);
    el.style.transform = tr.join(' ');
    el.style.filter = fi.join(' ');
    if (clip !== null) el.style.clipPath = clip;
    return el;
  };

  /* ---------- efeitos (fragmentos) ---------- */
  const fx = M.fx = {};
  // sobe e aparece com mola
  fx.fadeUp = (dt, o = {}) => { const v = M.spring(dt, o.spring || 'suave'), dy = o.dy ?? 40;
    return { opacity: cl(dt / (o.fade ?? .28)), transform: `translateY(${((1 - v) * dy).toFixed(2)}px)` }; };
  // cresce a partir de "from" com mola (elástico-leve por padrão)
  fx.scaleIn = (dt, o = {}) => { const v = M.spring(dt, o.spring || 'elasticoLeve'), f = o.from ?? .85;
    return { opacity: cl(dt / (o.fade ?? .2)), transform: `scale(${(f + (1 - f) * v).toFixed(4)})` }; };
  // foco: desfoque que some (curto: o texto fica nítido rápido)
  fx.blurIn = (dt, o = {}) => { const p = M.ease.out(dt / (o.dur ?? .4)), b = o.blur ?? 10;
    return { opacity: o.keepOpacity ? 1 : cl(dt / ((o.dur ?? .4) * .7)), filter: p >= 1 ? '' : `blur(${((1 - p) * b).toFixed(2)}px)` }; };
  // saída simétrica do blurIn
  fx.blurOut = (dt, o = {}) => { const p = M.ease.inOut(dt / (o.dur ?? .3)), b = o.blur ?? 8;
    return dt <= 0 ? {} : { opacity: 1 - p, filter: `blur(${(p * b).toFixed(2)}px)`, transform: `translateY(${(-p * (o.dy ?? 12)).toFixed(2)}px)` }; };
  // máscara que abre: dir = 'up' (de baixo pra cima), 'down', 'left', 'right', 'center'
  fx.maskReveal = (dt, o = {}) => { const p = M.ease.inOut(dt / (o.dur ?? .55)), q = ((1 - p) * 100).toFixed(2), h = ((1 - p) * 50).toFixed(2);
    const m = { up: `inset(${q}% 0 0 0)`, down: `inset(0 0 ${q}% 0)`, right: `inset(0 ${q}% 0 0)`, left: `inset(0 0 0 ${q}%)`, center: `inset(${h}% ${h}% ${h}% ${h}% round ${o.round ?? 0}px)` };
    return { clipPath: p >= 1 ? 'none' : m[o.dir || 'up'] }; };
  // deriva lenta contínua (parallax): profundidade maior → move mais. Use em fundos, nunca em texto.
  fx.drift = (t, o = {}) => { const d = o.depth ?? 1, s = o.speed ?? .35;
    return { transform: `translate(${(Math.sin(t * s + (o.phase || 0)) * 6 * d).toFixed(2)}px, ${(Math.cos(t * s * .8 + (o.phase || 0)) * 8 * d - (o.rise || 0) * t * d).toFixed(2)}px)` }; };

  /* transição de cena: fragmento para uma cena visível em [a, b]. Entra em [a, a+xf] e sai em [b, b+xf]
     com crossfade + leve zoom + blur curto. o.first: visível antes de a; o.last: não sai. */
  fx.scene = (t, a, b, o = {}) => {
    const xf = o.xf ?? .4, zIn = o.zoomIn ?? .03, zOut = o.zoomOut ?? .04, bl = o.blur ?? 6;
    if (t < a) return o.first ? {} : { opacity: 0 };
    if (!o.first && t < a + xf) { const p = (t - a) / xf, e = M.ease.out(p);   // entra um pouco maior e assenta (>1: nunca deixa borda à mostra)
      return { opacity: M.ease.sine(p), transform: `scale(${(1 + zIn - zIn * e).toFixed(4)})`, filter: p < .7 ? `blur(${((1 - p / .7) * bl).toFixed(2)}px)` : '' }; }
    if (o.last || t < b) return {};
    if (t < b + xf) { const p = (t - b) / xf, e = M.ease.in(p);
      return { opacity: 1 - M.ease.sine(p), transform: `scale(${(1 + zOut * M.ease.inOut(p)).toFixed(4)})`, filter: p > .3 ? `blur(${(((p - .3) / .7) * bl * e * 1.5).toFixed(2)}px)` : '' }; }
    return { opacity: 0 };
  };

  /* ---------- atalhos que aplicam ---------- */
  for (const k of ['fadeUp', 'scaleIn', 'blurIn', 'maskReveal'])
    M[k] = (el, dt, o = {}) => M.apply(el, o.base ? { transform: o.base } : null, fx[k](dt, o));
  // entrada de destaque: fadeUp + blurIn juntos (títulos)
  M.focusIn = (el, dt, o = {}) => M.apply(el, o.base ? { transform: o.base } : null, fx.fadeUp(dt, o), fx.blurIn(dt, Object.assign({ keepOpacity: true }, o)));
  M.crossfade = (elOut, elIn, t, at, o = {}) => { M.apply(elOut, fx.scene(t, -1e9, at, Object.assign({ first: true }, o))); M.apply(elIn, fx.scene(t, at, 1e9, Object.assign({ last: true }, o))); };

  /* ---------- efeitos que desenham filhos ---------- */
  function child(host, key, css) {
    host.__mo = host.__mo || {};
    if (!host.__mo[key]) { const d = document.createElement('div'); d.setAttribute('aria-hidden', 'true'); d.style.cssText = css; host.appendChild(d); host.__mo[key] = d; }
    return host.__mo[key];
  }
  /* lightSweep: faixa de luz que atravessa o elemento uma vez. O elemento precisa de position e overflow:hidden
     (a função garante). o: dur (s), color, width (fração), angle (graus). */
  M.lightSweep = (el, dt, o = {}) => {
    if (getComputedStyle(el).position === 'static') el.style.position = 'relative';
    el.style.overflow = 'hidden';
    const w = o.width ?? .22, c = o.color || 'rgba(255,255,255,.55)', a = o.angle ?? 105;
    const s = child(el, 'sweep', `position:absolute;inset:0;pointer-events:none;border-radius:inherit;background-repeat:no-repeat;background-size:250% 100%;mix-blend-mode:${o.blend || 'normal'};background-image:linear-gradient(${a}deg, transparent ${50 - w * 50}%, ${c} 50%, transparent ${50 + w * 50}%)`);
    const p = M.ease.inOut(dt / (o.dur ?? .7));
    s.style.opacity = dt > 0 && p < 1 ? Math.sin(Math.PI * p).toFixed(3) : 0;
    s.style.backgroundPosition = `${(110 - p * 120).toFixed(2)}% 0`;
  };
  /* ripple: anéis que expandem e somem a partir do centro do hospedeiro (o hospedeiro é um ponto: position absolute,
     sem tamanho, no centro do alvo). o: rings, gap (s entre anéis), dur, w/h/radius (forma inicial), scale (final),
     color, width (espessura), op (opacidade inicial). */
  M.ripple = (host, dt, o = {}) => {
    const n = o.rings ?? 2, gap = o.gap ?? .14, dur = o.dur ?? .7, w = o.w ?? 200, h = o.h ?? w, r = o.radius ?? 999, sc = o.scale ?? 1.7;
    for (let i = 0; i < n; i++) {
      const d = child(host, 'ring' + i, 'position:absolute;pointer-events:none;opacity:0;box-sizing:border-box');
      Object.assign(d.style, { left: -w / 2 + 'px', top: -h / 2 + 'px', width: w + 'px', height: h + 'px', borderRadius: r + 'px', border: `${o.width ?? 3}px solid ${o.color || '#59a7be'}` });  // geometria a cada quadro
      const p = (dt - i * gap) / dur;
      if (p <= 0 || p >= 1) { d.style.opacity = 0; continue; }
      const e = M.ease.out(p);
      d.style.opacity = ((o.op ?? .55) * Math.pow(1 - p, 1.6) * cl(p / .12)).toFixed(3);
      d.style.transform = `scale(${(1 + (sc - 1) * e).toFixed(4)})`;
    }
  };
  /* particles: poucos pontos que se espalham do centro e somem. Semente fixa → mesmo desenho.
     o: n (6–12), seed, r0 (raio de partida), dist, size, color, op (≤ .6), dur. */
  M.particles = (host, dt, o = {}) => {
    const n = o.n ?? 10, dur = o.dur ?? .9;
    let s = (o.seed ?? 7) >>> 0; const R = () => ((s = (s * 1664525 + 1013904223) >>> 0) / 4294967296);
    for (let i = 0; i < n; i++) {
      const ang = (i / n) * Math.PI * 2 + (R() - .5) * .9, dist = (o.dist ?? 120) * (.6 + R() * .6), size = (o.size ?? 9) * (.6 + R() * .7), delay = R() * .12, r0 = o.r0 ?? 60;
      const d = child(host, 'pt' + i, `position:absolute;left:${-size / 2}px;top:${-size / 2}px;width:${size}px;height:${size}px;border-radius:${size}px;background:${o.color || '#59a7be'};pointer-events:none;opacity:0`);
      const p = (dt - delay) / dur;
      if (p <= 0 || p >= 1) { d.style.opacity = 0; continue; }
      const e = M.ease.out(p), rr = r0 + dist * e;
      d.style.opacity = ((o.op ?? .5) * Math.pow(1 - p, 1.3) * cl(p / .1)).toFixed(3);
      d.style.transform = `translate(${(Math.cos(ang) * rr).toFixed(2)}px, ${(Math.sin(ang) * rr - 10 * e).toFixed(2)}px) scale(${(1 - .5 * p).toFixed(3)})`;
    }
  };
  /* pulso único e suave (ex.: botão confirmado): escala 1 → 1+amp → 1 em dur s */
  M.pulse = (dt, o = {}) => ({ transform: `scale(${(1 + (o.amp ?? .12) * Math.sin(Math.PI * cl(dt / (o.dur ?? .4)))).toFixed(4)})` });
  /* respiração lenta contínua para indicadores "ao vivo": nunca pisca, só varia opacidade devagar */
  M.breathe = (t, o = {}) => (o.min ?? .45) + (1 - (o.min ?? .45)) * (.5 + .5 * Math.sin(t * Math.PI * 2 / (o.period ?? 1.8)));

  g.M = M;
})(window);
