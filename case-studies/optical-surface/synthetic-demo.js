/* Original synthetic illustration; no source images are accepted. */
const WIDTH=96, HEIGHT=64;
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
function densityAt(x,y) {
  if(x<0 || y<0 || x>=WIDTH || y>=HEIGHT) return 0;
  const bar = x>=12 && x<=40 && y>=15 && y<=21 ? 190 : 0;
  const ring = Math.abs(Math.hypot(x-67,y-34)-10)<=2 ? 130 : 0;
  const box = x>=20 && x<=32 && y>=40 && y<=50 ? 220 : 0;
  return Math.max(bar,ring,box);
}
function regionStats(x,y,w,h){
  if(![x,y,w,h].every(Number.isInteger)||w<=0||h<=0||x<0||y<0||x+w>WIDTH||y+h>HEIGHT) throw new RangeError('Region outside synthetic canvas');
  let sum=0,nonzero=0,min=255,max=0;
  for(let iy=y;iy<y+h;iy++) for(let ix=x;ix<x+w;ix++){
    let d=densityAt(ix,iy);sum+=d;min=Math.min(min,d);max=Math.max(max,d);if(d>0)nonzero++;
  }
  return {pixels:w*h,nonzero,mean:sum/(w*h),min,max};
}
function attach(doc){
  const flat=doc.getElementById('flat'), relief=doc.getElementById('relief'), out=doc.getElementById('stats');
  const zoom=doc.getElementById('zoom'), rx=doc.getElementById('rx'), ry=doc.getElementById('ry');
  function draw(){
    const scale=Number(zoom.value), x=Number(rx.value), y=Number(ry.value), w=12,h=12;
    const s=regionStats(x,y,w,h);
    const ctx=flat.getContext('2d'), rc=relief.getContext('2d');
    ctx.clearRect(0,0,flat.width,flat.height);ctx.fillStyle='#fbfbfc';ctx.fillRect(0,0,flat.width,flat.height);
    // A zoomed view of the selected synthetic patch; integer pixels stay sharp.
    for(let iy=0;iy<h;iy++) for(let ix=0;ix<w;ix++){
      const d=densityAt(x+ix,y+iy), b=255-d;
      ctx.fillStyle='rgb('+b+','+b+','+b+')';ctx.fillRect(ix*scale,iy*scale,scale,scale);
    }
    rc.clearRect(0,0,relief.width,relief.height);rc.fillStyle='#eff3f7';rc.fillRect(0,0,relief.width,relief.height);
    // Isometric bars represent intensity values, never physical depth.
    for(let iy=0;iy<h;iy++) for(let ix=0;ix<w;ix++){
      const d=densityAt(x+ix,y+iy), bx=150+(ix-iy)*10, by=84+(ix+iy)*5;
      rc.fillStyle='#b4c8d4';rc.fillRect(bx,by,9,4);
      const height=Math.round(d/4);
      rc.fillStyle='#236557';rc.fillRect(bx,by-height,9,height);
    }
    out.textContent='Region ('+x+', '+y+') | '+s.pixels+' pixels | '+s.nonzero+' marked pixels | mean darkness '+s.mean.toFixed(2)+'/255 | range '+s.min+'–'+s.max+'/255';
  }
  [zoom,rx,ry].forEach(el=>el.addEventListener('input',draw));draw();
}
if(typeof document!=='undefined') attach(document);
