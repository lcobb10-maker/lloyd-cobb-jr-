'use strict';
const $=id=>document.getElementById(id),routes=['arrival','workshop','review'];
let state={mode:'fixed',route:'arrival',routes:0,panels:0,lit:false,detail:false,title:'Sample',event:'Ready. Choose an explicit route or try a panel control.',bad:false};
const cap=s=>s[0].toUpperCase()+s.slice(1);
function render(){
 $('modeTitle').textContent=state.mode==='fixed'?'Corrected / scoped':'Baseline / broad handler';
 $('route').textContent=cap(state.route);$('routes').textContent=state.routes;$('panels').textContent=state.panels;$('event').textContent=state.event;
 $('story').classList.toggle('bad',state.bad);$('symbol').classList.toggle('lit',state.lit);$('lightState').textContent=state.lit?'Warm':'Neutral';$('lightState').ariaLive='polite';
 $('lights').setAttribute('aria-pressed',String(state.lit));$('detail').setAttribute('aria-expanded',String(state.detail));$('detailText').hidden=!state.detail;$('detailState').textContent=state.detail?'Open':'Closed';$('applied').textContent=state.title;
 document.querySelectorAll('[data-route]').forEach(b=>b.classList.toggle('active',b.dataset.route===state.route));document.querySelectorAll('[data-mode]').forEach(b=>b.setAttribute('aria-pressed',String(b.dataset.mode===state.mode)));
}
function reset(mode=state.mode){state={mode,route:'arrival',routes:0,panels:0,lit:false,detail:false,title:'Sample',event:'Ready. Choose an explicit route or try a panel control.',bad:false};$('label').value='Sample';render()}
function route(id,unintended=false){state.route=id;state.routes++;state.bad=unintended;state.event=unintended?'DEFECT: a panel input generated a route action.':'Route: explicit navigation to '+cap(id)+'.';render()}
function step(delta,unintended=false){route(routes[(routes.indexOf(state.route)+delta+routes.length)%routes.length],unintended)}
function panel(event){state.panels++;state.bad=false;state.event=event;render()}
$('lights').addEventListener('click',()=>{state.lit=!state.lit;panel('Panel: light changed.')});
$('detail').addEventListener('click',()=>{state.detail=!state.detail;panel('Panel: detail toggled.')});
$('apply').addEventListener('click',()=>{state.title=$('label').value.trim()||'Untitled';panel('Panel: display title applied.')});
$('stage').addEventListener('click',e=>{const target=e.target.closest('[data-route]');if(target&&$('stage').contains(target)){route(target.dataset.route);return}if(state.mode==='baseline')step(1,true)});
document.addEventListener('keydown',e=>{if(!['ArrowLeft','ArrowRight'].includes(e.key))return;
 if(state.mode==='fixed'&&e.target!==$('stage'))return;
 if(state.mode==='baseline'&& !$('stage').contains(e.target))return;
 const unintended=e.target!==$('stage');if(!unintended)e.preventDefault();step(e.key==='ArrowRight'?1:-1,unintended)});
document.querySelectorAll('[data-mode]').forEach(b=>b.addEventListener('click',()=>reset(b.dataset.mode)));$('reset').addEventListener('click',()=>reset());reset();
