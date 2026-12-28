let D;const $=id=>document.getElementById(id);
fetch('data/aggregates.json').then(r=>r.json()).then(d=>{D=d;
 $('sample').textContent=`Sample: ${d.sample.ability_casts.toLocaleString()} ability casts · ${d.sample.series} series · ${d.sample.operator_kills.toLocaleString()} Operator kills`;
 const maps=[...new Set(d.heat.map(h=>h.map))].sort();$('map').innerHTML=maps.map(m=>`<option>${m}</option>`).join('');
 $('ability').innerHTML=Object.keys(d.abilities).map(a=>`<option>${a}</option>`).join('');
 ['map','ability','layer'].forEach(i=>$(i).onchange=draw);draw();});
function draw(){const m=$('map').value,ab=$('ability').value,layer=$('layer').value;
 const pts=layer==='operator'?D.operator.heat.filter(h=>h.map.toLowerCase()===m):D.heat.filter(h=>h.map===m&&h.ability===ab);
 const c=$('heat'),x=c.getContext('2d');x.clearRect(0,0,c.width,c.height);
 x.strokeStyle='#24365c';for(let i=0;i<18;i++){x.beginPath();x.moveTo(i*40,0);x.lineTo(i*40,520);x.stroke();x.beginPath();x.moveTo(0,i*40);x.lineTo(720,i*40);x.stroke();}
 if(!pts.length){x.fillStyle='#fff';x.fillText('No sample cells for this filter — try another map/ability.',20,40);}
 const xs=pts.map(p=>p.gx),ys=pts.map(p=>p.gy),mx=Math.max(...pts.map(p=>p.n),1);
 const x0=Math.min(...xs,0),x1=Math.max(...xs,1),y0=Math.min(...ys,0),y1=Math.max(...ys,1);
 pts.forEach(p=>{const px=40+(p.gx-x0)/Math.max(x1-x0,1)*620,py=480-(p.gy-y0)/Math.max(y1-y0,1)*420;
  x.fillStyle=`rgba(255,${180-Math.round(p.n/mx*140)},60,${0.35+p.n/mx*0.6})`;
  x.beginPath();x.arc(px,py,8+p.n/mx*22,0,7);x.fill();x.fillStyle='#fff';x.fillText(p.n,px-4,py+3);});
 const total=pts.reduce((s,p)=>s+p.n,0),top=[...pts].sort((a,b)=>b.n-a.n)[0];
 $('cards').innerHTML=`<div class="card"><h3>Evidence</h3><p>Filter: ${m} · ${layer==='operator'?'Operator':ab}</p><p>Sample in view: <b>${total}</b> across ${pts.length} grid cells (800 game-units each).</p>${top?`<p>Hottest cell: grid (${top.gx}, ${top.gy}) with ${top.n} observations (${(top.n/Math.max(total,1)*100).toFixed(1)}% of view).</p>`:''}<p>Cells with &lt;2 observations are suppressed. Treat small samples as scouting hints, not proof.</p></div>
 <div class="card"><h3>RAG evidence card</h3><p>Retrieved aggregate: map=${m}, layer=${layer}, n=${total}. Source: official GRID starter sample, aggregated by aggregate.py; raw records excluded per license.</p></div>`;}
