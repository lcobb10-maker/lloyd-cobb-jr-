const fs=require('node:fs');const path=require('node:path');const assert=require('node:assert/strict');
const src=fs.readFileSync(path.join(__dirname,'synthetic-demo.js'),'utf8');
const run=new Function(src+'\nreturn {densityAt,regionStats,attach};')();
let count=0;function check(name,ok){assert.ok(ok,name);count++}
check('background',run.densityAt(0,0)===0);
check('bar',run.densityAt(12,15)===190);
check('box',run.densityAt(20,40)===220);
check('ring',run.densityAt(77,34)===130);
const r=run.regionStats(12,15,12,12);
check('mixed exact count',r.nonzero===84&&r.pixels===144&&r.min===0&&r.max===190);
check('mixed exact mean',Math.abs(r.mean-110.83333333333333)<1e-9);
check('blank',run.regionStats(0,0,12,12).mean===0);
for(const p of [[85,0,12,12],[0,0,0,12],[-1,0,12,12],[0,0,2.1,12]]){let failed=false;try{run.regionStats(...p)}catch(e){failed=e instanceof RangeError}check('reject '+p,failed)}
const calls=[];const contexts=()=>({clearRect(){calls.push('clear')},fillRect(){calls.push('rect')}});
const elements={flat:{width:320,height:300,getContext:contexts},relief:{width:320,height:220,getContext:contexts},stats:{textContent:''},zoom:{value:'16'},rx:{value:'12'},ry:{value:'15'}};
for(const id of ['zoom','rx','ry'])elements[id].addEventListener=(event,fn)=>elements[id].handler=fn;
run.attach({getElementById:id=>elements[id]});
check('initial demo entry point',elements.stats.textContent.includes('84 marked pixels'));
elements.rx.value='0';elements.ry.value='0';elements.rx.handler();
check('interaction refresh',elements.stats.textContent.includes('0 marked pixels'));
check('canvas operations',calls.filter(c=>c==='rect').length===868);
check('html entry',fs.readFileSync(path.join(__dirname,'index.html'),'utf8').includes('<script src="synthetic-demo.js"></script>'));
console.log(count+'/15 checks passed');
