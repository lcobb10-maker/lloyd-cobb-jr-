'use strict';
const grid=[
'################',
'#....#....#....#',
'#....#....#....#',
'#..............#',
'#....#....#....#',
'#....#....#....#',
'################'
];
const exhibits=[
{id:'signal',name:'Signal / Arrival',info:'A conceptual beacon: position and room membership share a single source of truth.',x:3.9,y:3.2,color:'#88f2cb'},
{id:'form',name:'Form / Workshop',info:'A conceptual material sample: projected depth controls whether this target is visible.',x:8.6,y:3.2,color:'#e8b995'},
{id:'proof',name:'Proof / Review',info:'A conceptual proof marker: selection is valid only when a clear ray reaches its exhibit.',x:13.4,y:3.2,color:'#a7caff'}
];
const rooms=['01 · Arrival','02 · Workshop','03 · Review'];
const world=document.getElementById('world'),ctx=world.getContext('2d'),mini=document.getElementById('map'),mc=mini.getContext('2d');
const W=world.width,H=world.height,FOV=Math.PI/3,step=.5,angleStep=Math.PI/12;let state={x:2.5,y:3.5,a:0},projected=[];
const $=id=>document.getElementById(id);
// Grid uses "." for walkable, "#" for solid, outside is solid.
function wall(x,y){return grid[Math.floor(y)]?.[Math.floor(x)]!=='.'}
const room=x=>x<5?0:x<10?1:2;
function free(x,y){return [[-.18,-.18],[-.18,.18],[.18,-.18],[.18,.18],[0,0]].every(([a,b])=>!wall(x+a,y+b))}
function cast(x,y,a,max=30){const dx=Math.cos(a),dy=Math.sin(a);let d=.02;while(d<max){const px=x+dx*d,py=y+dy*d;if(wall(px,py))return {d,x:px,y:py};d+=.025}return {d:max,x:x+dx*max,y:y+dy*max}}
function grad(y1,y2,a,b){let g=ctx.createLinearGradient(0,y1,0,y2);g.addColorStop(0,a);g.addColorStop(1,b);return g}
function render(){ctx.fillStyle=grad(0,H/2,'#20392e','#667d6c');ctx.fillRect(0,0,W,H/2);ctx.fillStyle=grad(H/2,H,'#34463d','#111d18');ctx.fillRect(0,H/2,W,H/2);
ctx.strokeStyle='#587469';for(let y=H/2+15;y<H;y+=Math.max(8,(y-H/2)*.28)){ctx.globalAlpha=.32;ctx.beginPath();ctx.moveTo(0,y);ctx.lineTo(W,y);ctx.stroke()}ctx.globalAlpha=1;
const z=new Float64Array(W);let focal=W/(2*Math.tan(FOV/2));
for(let col=0;col<W;col+=2){const offset=Math.atan((col-W/2)/focal),ray=cast(state.x,state.y,state.a+offset),d=Math.max(.07,ray.d*Math.cos(offset)),height=Math.min(H*4,H/d),top=(H-height)/2;const r=room(ray.x),palette=[[126,168,143],[172,128,94],[108,143,184]][r];
const side=Math.abs(ray.x-Math.round(ray.x))<.045?ray.y:ray.x,frac=side-Math.floor(side),panel=frac<.025||frac>.975?.57:1,light=Math.max(.24,1/(1+d*.17))*panel;
ctx.fillStyle='rgb('+palette.map(c=>Math.round(c*light)).join(',')+')';ctx.fillRect(col,top,2,height);ctx.fillStyle='#c4e4ca';ctx.globalAlpha=.15;ctx.fillRect(col,top+.04*height,2,Math.max(1,height*.013));ctx.fillStyle='#111d19';ctx.fillRect(col,top+.91*height,2,Math.max(1,height*.035));ctx.globalAlpha=1;z[col]=d;z[col+1]=d}
projected=[];
for(const e of [...exhibits].sort((a,b)=>Math.hypot(b.x-state.x,b.y-state.y)-Math.hypot(a.x-state.x,a.y-state.y))){
 let dx=e.x-state.x,dy=e.y-state.y,depth=dx*Math.cos(state.a)+dy*Math.sin(state.a),side=-dx*Math.sin(state.a)+dy*Math.cos(state.a);
 if(depth<.25)continue;let x=W/2+side*focal/depth,y=H/2,rad=Math.min(58,Math.max(9,55/depth));if(x<rad||x>W-rad||depth>z[Math.floor(x)]-.03)continue;
 let d=Math.hypot(dx,dy);const hit=cast(state.x,state.y,Math.atan2(dy,dx),d+.05);if(hit.d<d-.03)continue;
 ctx.fillStyle=e.color;ctx.globalAlpha=.22;ctx.beginPath();ctx.arc(x,y,rad*1.55,0,Math.PI*2);ctx.fill();ctx.globalAlpha=1;
 ctx.strokeStyle=e.color;ctx.fillStyle='#1b3029';ctx.lineWidth=2;ctx.beginPath();ctx.moveTo(x,y-rad);ctx.lineTo(x+rad,y);ctx.lineTo(x,y+rad);ctx.lineTo(x-rad,y);ctx.closePath();ctx.fill();ctx.stroke();ctx.fillStyle=e.color;ctx.beginPath();ctx.arc(x,y,Math.max(2,rad*.14),0,Math.PI*2);ctx.fill();
 ctx.font='bold '+Math.max(11,Math.min(17,rad*.6))+'px system-ui';ctx.textAlign='center';if(d<=3.5)ctx.fillText(e.id.toUpperCase(),x,y+rad+16);projected.push({...e,xScreen:x,yScreen:y,r:rad,d});
}
ctx.fillStyle='#ffd29b';ctx.fillRect(W/2-6,H/2,12,1);ctx.fillRect(W/2,H/2-6,1,12);
drawMap();$('room').textContent=rooms[room(state.x)];$('position').textContent='Coordinate '+state.x.toFixed(1)+' · '+state.y.toFixed(1)}
function drawMap(){const unit=19,ox=8,oy=11;mc.fillStyle='#0b1c19';mc.fillRect(0,0,320,156);for(let y=0;y<grid.length;y++)for(let x=0;x<grid[y].length;x++){mc.fillStyle=grid[y][x]==='#'?'#47625a':['#224e3b','#563e34','#293e59'][room(x)];mc.fillRect(ox+x*unit,oy+y*unit,unit-1,unit-1)}
 for(const e of exhibits){mc.fillStyle=e.color;mc.fillRect(ox+e.x*unit-3,oy+e.y*unit-3,6,6)}mc.fillStyle='#ffd29b';const x=ox+state.x*unit,y=oy+state.y*unit;mc.beginPath();mc.arc(x,y,4,0,Math.PI*2);mc.fill();mc.strokeStyle='#ffd29b';mc.beginPath();mc.moveTo(x,y);mc.lineTo(x+Math.cos(state.a)*14,y+Math.sin(state.a)*14);mc.stroke()}
function inspect(e){if(!e){$('selected').textContent='No visible exhibit';$('detail').textContent='Turn toward a diamond or move through an opening.';return}if(e.d>3.5){$('selected').textContent='Exhibit too far';$('detail').textContent='Move closer before selecting.';return}$('selected').textContent=e.name;$('detail').textContent=e.info}
function action(k){if(k==='reset'){state={x:2.5,y:3.5,a:0};$('motion').textContent='Reset to Arrival';$('selected').textContent='No exhibit selected';$('detail').textContent='Move through the opening to see the next gallery.'}
else if(k==='left'||k==='right'){state.a+=(k==='left'?-1:1)*angleStep;$('motion').textContent='Turned'}
else if(k==='forward'||k==='back'){const dist=(k==='forward'?1:-1)*step,nx=state.x+Math.cos(state.a)*dist,ny=state.y+Math.sin(state.a)*dist;if(free(nx,ny)){state.x=nx;state.y=ny;$('motion').textContent='Moved · clear route'}else $('motion').textContent='Blocked · wall retained'}
else if(k==='inspect'){inspect([...projected].sort((a,b)=>((a.d<=3.5?0:1)-(b.d<=3.5?0:1))||Math.abs(a.xScreen-W/2)-Math.abs(b.xScreen-W/2))[0]);return}render()}
document.querySelectorAll('[data-act]').forEach(b=>b.addEventListener('click',()=>action(b.dataset.act)));
world.addEventListener('click',e=>{let r=world.getBoundingClientRect(),x=(e.clientX-r.x)*W/r.width,y=(e.clientY-r.y)*H/r.height;inspect(projected.findLast(v=>Math.hypot(x-v.xScreen,y-v.yScreen)<=v.r*1.2))});
const keys={ArrowLeft:'left',a:'left',ArrowRight:'right',d:'right',ArrowUp:'forward',w:'forward',ArrowDown:'back',s:'back',Enter:'inspect'};document.addEventListener('keydown',e=>{if(keys[e.key]&&!(e.key==='Enter'&&e.target.tagName==='BUTTON')){e.preventDefault();action(keys[e.key])}});render();
