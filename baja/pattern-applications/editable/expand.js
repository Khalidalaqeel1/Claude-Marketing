// Replace every pattern fill with real, clipped vector copies of the pattern tile, so each shape is editable.
const { chromium } = require('playwright'); const fs=require('fs');
(async()=>{
  const [inp,out]=process.argv.slice(2);
  const br=await chromium.launch(); const p=await br.newPage();
  await p.setContent('<html><body>'+fs.readFileSync(inp,'utf8')+'</body></html>');
  const svg=await p.evaluate(()=>{
    const NS='http://www.w3.org/2000/svg'; const root=document.querySelector('svg'); let n=0;
    const els=[...root.querySelectorAll('[fill^="url(#"]')];
    for(const el of els){
      const id=el.getAttribute('fill').slice(5,-1); const pat=root.querySelector('pattern#'+CSS.escape(id)); if(!pat) continue;
      const w=+pat.getAttribute('width'), h=+pat.getAttribute('height');
      const m=/scale\(([\d.]+)\)/.exec(pat.getAttribute('patternTransform')||''); const s=m?+m[1]:1;
      const bb=el.getBBox(); const tw=w*s, th=h*s; n++;
      const cp=document.createElementNS(NS,'clipPath'); cp.id='clip-'+n;
      const shape=el.cloneNode(); shape.removeAttribute('fill'); shape.removeAttribute('opacity'); shape.removeAttribute('transform'); cp.appendChild(shape);
      const g=document.createElementNS(NS,'g'); g.setAttribute('id','pattern-fill-'+n); g.setAttribute('clip-path','url(#clip-'+n+')');
      if(el.getAttribute('transform')) g.setAttribute('transform',el.getAttribute('transform'));
      if(el.getAttribute('opacity')) g.setAttribute('opacity',el.getAttribute('opacity'));
      g.appendChild(cp);
      for(let j=Math.floor(bb.y/th); j*th<bb.y+bb.height; j++) for(let i=Math.floor(bb.x/tw); i*tw<bb.x+bb.width; i++){
        const t=document.createElementNS(NS,'g'); t.setAttribute('transform',`translate(${(i*tw).toFixed(2)},${(j*th).toFixed(2)}) scale(${s})`);
        for(const c of pat.children) t.appendChild(c.cloneNode(true)); g.appendChild(t);
      }
      el.replaceWith(g);
    }
    root.querySelectorAll('pattern').forEach(x=>x.remove());
    root.querySelectorAll('defs').forEach(d=>{ if(!d.children.length) d.remove(); });
    return new XMLSerializer().serializeToString(root);
  });
  fs.writeFileSync(out,'<?xml version="1.0" encoding="UTF-8"?>\n'+svg); await br.close();
})();
