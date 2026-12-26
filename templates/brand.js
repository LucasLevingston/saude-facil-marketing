// Saúde Fácil — gerador do motivo "cruz que vira check".
// markField(el, opts): desenha uma grade de cruzes (+) que viram checks conforme opts.t(col,row) ∈ [0,1].
// scatterField(el, opts): cruzes soltas, giradas e desalinhadas (o "antes", o caos).
// Determinístico: mesma semente, mesmo desenho.
function rng(seed){let s=seed>>>0;return()=>{s=(s*1664525+1013904223)>>>0;return s/4294967296}}
const NS="http://www.w3.org/2000/svg";
function svgEl(w,h){const s=document.createElementNS(NS,"svg");s.setAttribute("width",w);s.setAttribute("height",h);s.setAttribute("viewBox",`0 0 ${w} ${h}`);s.setAttribute("aria-hidden","true");return s}
function line(s,x1,y1,x2,y2,c,sw,op){const l=document.createElementNS(NS,"path");l.setAttribute("d",`M${x1} ${y1}L${x2} ${y2}`);l.setAttribute("stroke",c);l.setAttribute("stroke-width",sw);l.setAttribute("stroke-linecap","round");l.setAttribute("fill","none");if(op!=null)l.setAttribute("opacity",op);s.appendChild(l)}
function plus(s,x,y,r,c,sw,op){line(s,x-r,y,x+r,y,c,sw,op);line(s,x,y-r,x,y+r,c,sw,op)}
function check(s,x,y,r,c,sw,op){const p=document.createElementNS(NS,"path");p.setAttribute("d",`M${x-r} ${y+r*.05}L${x-r*.3} ${y+r*.72}L${x+r} ${y-r*.62}`);p.setAttribute("stroke",c);p.setAttribute("stroke-width",sw);p.setAttribute("stroke-linecap","round");p.setAttribute("stroke-linejoin","round");p.setAttribute("fill","none");if(op!=null)p.setAttribute("opacity",op);s.appendChild(p)}
function markField(el,o){
  const {cols,rows,gap,r=7,sw=2,seed=1,plusColor="#74d4ff",plusOp=.35,checkColor="#59a7be",checkOp=1,t}=o;
  const w=(cols-1)*gap+2*r+4,h=(rows-1)*gap+2*r+4,s=svgEl(w,h),R=rng(seed);
  for(let j=0;j<rows;j++)for(let i=0;i<cols;i++){
    const x=r+2+i*gap,y=r+2+j*gap,v=t(i,j,cols,rows);
    if(R()<v)check(s,x,y,r*1.05,checkColor,sw*1.1,checkOp);else plus(s,x,y,r,plusColor,sw,plusOp);
  }
  el.appendChild(s);return s}
function scatterField(el,o){
  const {w,h,n,r=8,sw=2,seed=3,color="#052f4a",op=.18}=o,s=svgEl(w,h),R=rng(seed);
  for(let k=0;k<n;k++){const x=r+R()*(w-2*r),y=r+R()*(h-2*r),a=R()*90,g=document.createElementNS(NS,"g");
    g.setAttribute("transform",`rotate(${a} ${x} ${y})`);s.appendChild(g);plus(g,x,y,r*(.7+R()*.6),color,sw,op*(.5+R()))}
  el.appendChild(s);return s}
