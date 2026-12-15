# Page template

This is the HTML page that `build.py` fills in. The build script reads the code block below directly, so edit it only to change how every mind map looks or behaves, and keep the `{{PLACEHOLDER}}` markers intact.

Placeholders filled by the build script:

- `{{TITLE}}`: the page title
- `{{SEARCH}}`: the page description for search
- `{{HEADING}}`: the heading shown at the top
- `{{ARIA}}`: the accessible label for the map
- `{{BRANCH_VARS}}`: one CSS colour variable for each branch
- `{{FILTER_BUTTONS}}`: one filter button for each branch
- `{{CONFIG}}`: the map's data and settings as JSON

````html
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{{TITLE}}</title>
<meta name="claude:search" content="{{SEARCH}}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@500;700;800&display=swap" rel="stylesheet">
<style>
:root{color-scheme:light dark;--bg:light-dark(#f4f5f8,#121316);--panel:light-dark(#ffffff,#1c1d21);--ink:light-dark(#16181d,#eceef2);--mute:light-dark(#5b6070,#9ba0ad);--line:light-dark(#d9dce3,#2c2e34);--root:light-dark(#3a6ea5,#7fb0e6);{{BRANCH_VARS}}}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
html,body{height:100%}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Nunito,system-ui,sans-serif;display:flex;flex-direction:column;overflow:hidden}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}}
</style>
</head>
<body>
<style>
header{padding:14px 16px 10px;display:flex;flex-wrap:wrap;gap:10px 18px;align-items:center}
h1{font-size:clamp(22px,3.4vw,32px);line-height:1.05;margin:0;font-weight:800}
.bar{display:flex;flex-wrap:wrap;gap:8px;background:var(--panel);border:1px solid var(--line);border-radius:16px;padding:8px;margin:0 16px}
.bar button{font:inherit;font-weight:700;font-size:15px;min-height:44px;padding:0 16px;border-radius:999px;border:1px solid transparent;background:transparent;color:var(--ink);cursor:pointer}
.bar button:hover{background:color-mix(in srgb,var(--ink) 8%,transparent)}
.bar button[aria-pressed=true]{background:color-mix(in srgb,var(--root) 22%,var(--panel));border-color:var(--root)}
.bar button:focus-visible{outline:2px solid var(--root);outline-offset:2px}
.bar .sep{flex-basis:100%;height:0}
.bar .ghost{border-color:var(--line)}
</style>
<header><h1>{{HEADING}}</h1></header>
<nav class="bar" aria-label="Mind map controls">
<button id="f-all" data-f="all" aria-pressed="true">🌐 All branches</button>
{{FILTER_BUTTONS}}
<span class="sep"></span>
<button id="expand" class="ghost">➕ Expand all</button>
<button id="collapse" class="ghost">➖ Collapse all</button>
<button id="reset" class="ghost">🎯 Reset view</button>
<button id="clearx" class="ghost">🧹 Clear explored</button>
</nav>
<style>
main{flex:1;display:flex;flex-direction:column;margin:12px 16px 16px;background:var(--panel);border:1px solid var(--line);border-radius:20px;overflow:hidden}
.stage{flex:1;position:relative;min-height:200px}
svg{width:100%;height:100%;display:block;cursor:grab;touch-action:none}
svg:active{cursor:grabbing}
.link{fill:none;stroke-width:1.4;stroke-opacity:.6}
.node{cursor:pointer}
.node rect.pill{stroke-width:1.5}
.node text{font:700 13px Nunito,system-ui,sans-serif;fill:var(--ink);dominant-baseline:central;pointer-events:none}
.node.root text{font-size:15px;font-weight:800}
.badge circle{stroke-width:1.5}
.badge text{font-size:12px;font-weight:800;text-anchor:middle}
#info{flex:none;border-top:2px solid var(--c,var(--line));background:var(--bg);font-size:14px}
#info .head{all:unset;box-sizing:border-box;display:flex;align-items:center;gap:12px;width:100%;min-height:52px;padding:8px 16px;cursor:pointer}
#info .head:focus-visible{outline:2px solid var(--c,var(--root));outline-offset:-3px}
#info .em{font-size:24px;line-height:1;flex:none}
#info .ttl{flex:1;display:flex;flex-direction:column;overflow:hidden}
#info .ttl b{font-size:15px;line-height:1.3}
#info .ttl span{color:var(--mute);font-size:13px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
#info .chev{flex:none;font-size:13px;color:var(--mute);display:flex;align-items:center;gap:6px}
#info .chev i{font-style:normal;display:inline-block;transition:transform .2s}
#info .head[aria-expanded=true] .chev i{transform:rotate(180deg)}
#i-b{max-height:38vh;overflow:auto;padding:0 16px 14px;display:grid;gap:12px 20px;grid-template-columns:minmax(0,1fr)}
#i-b[hidden]{display:none}
@media(min-width:760px){#i-b{grid-template-columns:minmax(0,.8fr) minmax(0,1.4fr)}}
#info dl{display:grid;grid-template-columns:auto 1fr;gap:4px 12px;margin:0;padding:10px 12px;background:var(--panel);border-radius:10px;font-size:13px;align-self:start}
#info dt{color:var(--mute)}#info dd{margin:0;font-weight:700}
#info h3{margin:0 0 4px;font-size:13px;color:var(--c);font-weight:800}
#info p{margin:0;line-height:1.55}
#info .sum{font-weight:700}
#info details{margin-top:10px;border:1px solid var(--line);border-radius:10px;padding:0 12px}
#info summary{cursor:pointer;font-weight:800;font-size:13px;color:var(--c);min-height:40px;display:flex;align-items:center}
#info summary:focus-visible{outline:2px solid var(--c);outline-offset:2px}
#info details p{padding-bottom:12px}
#info .go{font:inherit;font-weight:800;font-size:14px;min-height:44px;margin-top:10px;padding:0 16px;border-radius:999px;border:1.5px solid var(--c);background:color-mix(in srgb,var(--c) 18%,var(--panel));color:var(--ink);cursor:pointer}
#info .go:focus-visible{outline:2px solid var(--c);outline-offset:2px}
.badge{cursor:pointer}
#info .ask{display:flex;gap:8px;margin-top:12px}
#info .ask input{flex:1;font:inherit;font-size:16px;min-height:44px;padding:0 14px;border-radius:999px;border:1.5px solid var(--line);background:var(--panel);color:var(--ink)}
#info .ask input:focus-visible{outline:2px solid var(--c);outline-offset:1px;border-color:var(--c)}
#info .ask .go{margin-top:0;flex:none}
#info .go:disabled{opacity:.55;cursor:progress}
#info .err{color:light-dark(#b3261e,#ff8a80);font-size:13px;margin-top:6px}
#i-qa .qa{margin-top:10px;padding:10px 12px;border-radius:10px;background:var(--panel);border-left:3px solid var(--c);border-radius:0}
#i-qa .q{font-weight:800;font-size:13px;color:var(--c);margin-bottom:4px}
@keyframes pulse{50%{opacity:.45}}
.node.busy rect.pill{animation:pulse 1s ease-in-out infinite}
.hint{position:absolute;right:14px;bottom:10px;font-size:13px;color:var(--mute);pointer-events:none}
@media(max-width:600px){.hint{display:none}}
</style>
<main>
<div class="stage">
<svg id="map" role="img" aria-label="{{ARIA}}"><g id="vp"><g id="links"></g><g id="nodes"></g></g></svg>
<div class="hint">Drag to pan · scroll to zoom · tap ✨ to explore deeper</div>
</div>
<section id="info" aria-label="Node details"><button class="head" id="i-h" aria-expanded="false" aria-controls="i-b"><span class="em" id="i-e">ℹ️</span><span class="ttl"><b id="i-t">Details</b><span id="i-s1">Tap any node, then open this panel for its details</span></span><span class="chev"><span id="i-lbl">Show</span><i>▲</i></span></button><div id="i-b" hidden><dl id="i-p"></dl><div><h3>About</h3><p class="sum" id="i-s"></p><div class="ask"><input id="i-q" type="text" maxlength="300" placeholder="Ask Claude about this node…" aria-label="Question for Claude about this node" aria-describedby="i-err"><button id="i-ask" class="go">💬 Ask</button></div><p class="err" id="i-err" hidden></p><button class="go" id="i-go">✨ Explore deeper</button><div id="i-qa"></div><details id="i-dd"><summary>📖 Detailed description</summary><p id="i-d"></p></details></div></div></section>
</main>
<script id="cfg" type="application/json">{{CONFIG}}</script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.8.5/d3.min.js"></script>
<script>
{
const CFG=JSON.parse(document.getElementById("cfg").textContent);
const D=CFG.data;
const svg=d3.select("#map"),vp=d3.select("#vp"),gl=d3.select("#links"),gn=d3.select("#nodes");
const meas=svg.append("text").style("visibility","hidden");
const root=d3.hierarchy(D,d=>d.c);
const every=root.descendants();
let uid=0;
every.forEach(d=>{d.id=++uid;d.k=d.depth===0?"root":(d.depth===1?d.data.k:d.ancestors().find(a=>a.depth===1).data.k);d._c=d.children||null;d.ox=0;d.oy=0;});
every.forEach(d=>{if(d.depth>=2&&d.children)d.children=null;});
const all=root._c;let filter="all";const X=[0];
function measure(){
 every.forEach(d=>{meas.style("font",d.depth===0?"800 15px Nunito,system-ui,sans-serif":"700 13px Nunito,system-ui,sans-serif").text(`${d.data.e} ${d.data.n}`);
  d.w=meas.node().getComputedTextLength()+(d.depth===0?36:26);d.h=d.depth===0?44:30;});
 meas.text("");
 const mx=k=>d3.max(every.filter(d=>d.depth===k),d=>d.w)||0;
 X[1]=root.w/2+70;const md=d3.max(every,d=>d.depth);for(let i=2;i<=md+1;i++)X[i]=X[i-1]+mx(i-1)+70;
}
const col=k=>`var(--${k})`;
const zoom=d3.zoom().scaleExtent([.25,3]).on("zoom",e=>vp.attr("transform",e.transform));
svg.call(zoom).on("dblclick.zoom",null);

function layout(){
 const vis=filter==="all"?all:all.filter(c=>c.data.k===filter);
 const sideOf=c=>(CFG.branches.find(b=>b.k===c.data.k)||{}).side==="left"?-1:1;
 const sides=(filter==="all"?[[1,vis.filter(c=>sideOf(c)>0)],[-1,vis.filter(c=>sideOf(c)<0)]]:[[1,vis]]).filter(([,g])=>g.length);
 const tr=d3.tree().nodeSize([40,1]).separation((a,b)=>a.parent===b.parent?1:1.3);
 sides.forEach(([s,g])=>{
  root.children=g;tr(root);
  const ds=root.descendants().slice(1);
  const mid=(d3.min(ds,d=>d.x)+d3.max(ds,d=>d.x))/2;
  ds.forEach(d=>{d.py=d.x-mid;d.sd=s;d.px=s*(X[d.depth]+d.w/2);});
 });
 root.children=vis;root.px=0;root.py=0;root.sd=0;
}
const lh=d3.linkHorizontal();
const out=(s,sd)=>[s.px+(s.depth===0?sd*s.w/2:s.sd*s.w/2),s.py];
const inn=t=>[t.px-t.sd*t.w/2,t.py];

function render(src,fit){
 layout();
 const nodes=root.descendants(),links=root.links();
 const t=svg.transition().duration(450);
 gl.selectAll("path").data(links,d=>d.target.id).join(
  en=>en.append("path").attr("class","link").style("stroke",d=>col(d.target.k)).attr("stroke-dasharray",d=>d.target.depth>2?(d.target.depth>3?"2 3":"4 3"):null)
   .attr("d",d=>{const p=[src.ox+(src.depth===0?d.target.sd:src.sd)*src.w/2,src.oy];return lh({source:p,target:p});}),
  up=>up,
  ex=>ex.transition(t).attr("d",d=>{const p=out(src,d.target.sd);return lh({source:p,target:p});}).remove()
 ).transition(t).attr("d",d=>lh({source:out(d.source,d.target.sd),target:inn(d.target)}));

 const g=gn.selectAll("g.node").data(nodes,d=>d.id).join(en=>{
  const e=en.append("g").attr("class",d=>"node"+(d.depth===0?" root":"")).attr("tabindex",0).attr("role","button")
   .attr("transform",`translate(${src.ox},${src.oy})`).style("opacity",0)
   .on("click",(ev,d)=>act(d)).on("keydown",(ev,d)=>{if(ev.key==="Enter"||ev.key===" "){ev.preventDefault();act(d);}});
  e.append("rect").attr("class","pill")
   .attr("x",d=>-d.w/2).attr("y",d=>-d.h/2).attr("width",d=>d.w).attr("height",d=>d.h).attr("rx",d=>d.h/2)
   .style("fill",d=>`color-mix(in srgb, ${col(d.k)} ${d.depth<2?28:18}%, var(--panel))`).style("stroke",d=>col(d.k));
  e.append("text").attr("x",d=>-d.w/2+(d.depth===0?18:13)).text(d=>`${d.data.e} ${d.data.n}`);
  const b=e.filter(d=>d.depth>0).append("g").attr("class","badge").on("click",(ev,d)=>{ev.stopPropagation();d._c?act(d):explore(d);});
  b.append("title");
  b.append("circle").attr("r",10).style("fill","var(--panel)").style("stroke",d=>col(d.k));
  b.append("text").attr("y",1).style("fill",d=>col(d.k));
  return e;
 },up=>up,ex=>ex.transition(t).style("opacity",0).attr("transform",`translate(${src.px},${src.py})`).remove());
 g.select(".badge").attr("transform",d=>`translate(${d.sd*d.w/2},0)`);
 g.select(".badge text").text(d=>d.busy?"…":d._c?(d.children?"−":"+"):"✨");
 g.select(".badge title").text(d=>d._c?"Open or close this branch":"Explore deeper with Claude");
 g.classed("busy",d=>!!d.busy);
 g.attr("aria-label",d=>d.data.n+(d._c&&d.depth>0?(d.children?", expanded":", collapsed"):""));
 g.transition(t).style("opacity",1).attr("transform",d=>`translate(${d.px},${d.py})`);
 nodes.forEach(d=>{d.ox=d.px;d.oy=d.py;});
 if(fit)fitView();
}

function fitView(){
 const ns=root.descendants();
 const x0=d3.min(ns,d=>d.px-d.w/2-12)-14,x1=d3.max(ns,d=>d.px+d.w/2+12)+14,y0=d3.min(ns,d=>d.py-d.h/2)-20,y1=d3.max(ns,d=>d.py+d.h/2)+20;
 const W=svg.node().clientWidth,H=svg.node().clientHeight;
 const k=Math.min(1.3,.96*Math.min(W/(x1-x0),H/(y1-y0)));
 svg.transition().duration(450).call(zoom.transform,d3.zoomIdentity.translate(W/2-k*(x0+x1)/2,H/2-k*(y0+y1)/2).scale(k));
}
const BR=Object.fromEntries([["root","Whole map"],...CFG.branches.map(b=>[b.k,b.e+" "+b.label])]);
const LV=["🗺️ Centre","🌿 Main branch","🧩 Topic","🍃 Detail"];let cur=root;
const info=document.getElementById("info");
function show(d){
 if(cur!==d&&typeof setErr==="function")setErr("");
 cur=d;
 info.style.setProperty("--c",col(d.k));
 document.getElementById("i-e").textContent=d.data.e;
 document.getElementById("i-t").textContent=d.data.n;
 const n=d._c?d._c.length:0;
 const rows=[["Branch",BR[d.k]],["Level",LV[d.depth]||`✨ Deeper · level ${d.depth}`],["Sub-nodes",n?`${n} · ${d.children?"open":"closed"}`:"None"]];
 if(d.data.g)rows.push(["Source","✨ Explored with Claude"]);
 if(d.data.p&&typeof d.data.p==="object")Object.entries(d.data.p).forEach(([k,v])=>rows.push([String(k),String(v)]));
 const path=d.ancestors().reverse().slice(0,-1).map(a=>a.data.e+" "+a.data.n.split(":")[0]).join(" › ");
 if(path)rows.push(["Path",path]);
 const dl=document.getElementById("i-p");dl.replaceChildren();
 rows.forEach(([k,v])=>{const dt=document.createElement("dt"),dd=document.createElement("dd");dt.textContent=k;dd.textContent=v;dl.append(dt,dd);});
 document.getElementById("i-s").textContent=d.data.t||"";
 const dt=d.data.x||"";document.getElementById("i-d").textContent=dt;document.getElementById("i-dd").hidden=!dt;
 document.getElementById("i-go").textContent=d._c?"✨ Explore more":"✨ Explore deeper";
 if(typeof drawQA==="function")drawQA(d);
 document.getElementById("i-s1").textContent=d.data.t||"";
}
const ih=document.getElementById("i-h"),ib=document.getElementById("i-b");
function setOpen(o){ib.hidden=!o;ih.setAttribute("aria-expanded",o);document.getElementById("i-lbl").textContent=o?"Hide":"Show";document.querySelector(".hint").style.visibility=o?"hidden":"";}
ih.addEventListener("click",()=>setOpen(ib.hidden));
document.addEventListener("keydown",e=>{if(e.key==="Escape")setOpen(false);});

const SK=CFG.storeKey+"-explored";let store={};
try{store=JSON.parse(localStorage.getItem(SK)||"{}")||{};}catch(e){store={};}
const keyOf=d=>d.ancestors().reverse().map(a=>a.data.n).join(" › ");
const fx=(v,n)=>String(v==null?"":v).slice(0,n);
function attach(d,arr){
 const kids=arr.map(o=>{const c=d3.hierarchy(o,()=>null);c.parent=d;c.depth=d.depth+1;c.id=++uid;c.k=d.k;c._c=null;c.ox=d.ox||0;c.oy=d.oy||0;every.push(c);return c;});
 d.data.c=(d.data.c||[]).concat(arr);d._c=(d._c||[]).concat(kids);d.children=d._c;measure();
}
function saveX(d,arr){const k=keyOf(d);store[k]=(store[k]||[]).concat(arr);try{localStorage.setItem(SK,JSON.stringify(store));}catch(e){}}
function restore(){
 Object.keys(store).sort((a,b)=>a.split(" › ").length-b.split(" › ").length).forEach(k=>{
  const d=every.find(n=>keyOf(n)===k);const arr=store[k];
  if(d&&Array.isArray(arr)){attach(d,arr.filter(o=>o&&o.n).map(o=>({e:fx(o.e,8),n:fx(o.n,40),t:fx(o.t,300),x:fx(o.x,900),g:1})));d.children=null;}
 });
}
const QK=CFG.storeKey+"-qa";let qas={};
try{qas=JSON.parse(localStorage.getItem(QK)||"{}")||{};}catch(e){qas={};}
function drawQA(d){
 const box=document.getElementById("i-qa");box.replaceChildren();
 const list=Array.isArray(qas[keyOf(d)])?qas[keyOf(d)]:[];
 list.slice().reverse().forEach(o=>{const w=document.createElement("div"),q=document.createElement("div"),a=document.createElement("p");
  w.className="qa";q.className="q";q.textContent="💬 "+fx(o.q,300);a.textContent=fx(o.a,1500);w.append(q,a);box.append(w);});
}
function setErr(m){const e=document.getElementById("i-err");e.textContent=m||"";e.hidden=!m;}
let sampleP=null;
const getS=()=>sampleP||(sampleP=(window.claude&&claude.use)?claude.use("sample").catch(()=>null):Promise.resolve(null));
function note(d,m){if(cur===d)document.getElementById("i-s1").textContent=m;}
function reveal(d){
 const ns=[d,...(d.children||[])];
 const x0=d3.min(ns,n=>n.px-n.w/2),x1=d3.max(ns,n=>n.px+n.w/2),y0=d3.min(ns,n=>n.py),y1=d3.max(ns,n=>n.py);
 const W=svg.node().clientWidth,H=svg.node().clientHeight,t=d3.zoomTransform(svg.node());
 const k=Math.min(Math.max(t.k,.7),.9*W/(x1-x0+60),.9*H/(y1-y0+80));
 svg.transition().duration(500).call(zoom.transform,d3.zoomIdentity.translate(W/2-k*(x0+x1)/2,H/2-k*(y0+y1)/2).scale(Math.min(k,1)));
}
function busyUI(b){["i-go","i-ask"].forEach(id=>document.getElementById(id).disabled=b);}
async function explore(d,q){
 if(d.busy)return;q=(q||"").trim();if(cur!==d)show(d);
 const s=await getS();
 if(!s){note(d,"Exploring needs Claude, which isn't available in this view.");return;}
 d.busy=true;busyUI(true);render(d,false);note(d,q?"💬 Asking Claude: "+q:"✨ Asking Claude for deeper nodes…");
 const path=d.ancestors().reverse().map(a=>a.data.n).join(" › ");
 const have=(d._c||[]).map(c=>c.data.n);
 const prompt=`You are extending an interactive mind map about ${CFG.topic}.
Path to the node: ${path}
Node: "${d.data.n}". Summary: ${d.data.t||""}
${have.length?"It already has these children, so do not repeat them: "+have.join("; "):"It has no children yet."}
${q?`The reader asks this question about the node: "${q}"
First answer it directly in 2 to 4 sentences. Then write 3 new child nodes that explore the question further, each a distinct angle on it.`:`Write 3 new child nodes that go one level deeper into this exact node.`}
Nodes can cover ${CFG.angles}. Each must add something new. Only state facts you are confident are accurate; where unsure, say so or give an interpretation instead. Do not quote copyrighted text such as song lyrics or long passages.
Reply with only JSON: {${q?'"answer":"your answer to the question",':''}"nodes":[3 objects {"emoji":"one fitting emoji","name":"2 to 5 words, at most 30 characters","summary":"one sentence, at most 22 words","detail":"2 or 3 sentences of explanation"}]}.`;
 try{
  const v=await s.json(prompt,{modelTier:"default"});
  const list=Array.isArray(v)?v:(v&&Array.isArray(v.nodes)?v.nodes:[]);
  const ans=q&&v&&typeof v.answer==="string"?fx(v.answer,1500):"";
  const arr=list.filter(o=>o&&o.name).slice(0,4).map(o=>({e:Array.from(String(o.emoji||"✨")).slice(0,2).join(""),n:fx(o.name,40),t:fx(o.summary,300),x:fx(o.detail,900),g:1}));
  if(!arr.length&&!ans)throw {code:"empty"};
  if(q){const k=keyOf(d);qas[k]=(qas[k]||[]).concat([{q:fx(q,300),a:ans||"No direct answer came back, but new nodes were added."}]);try{localStorage.setItem(QK,JSON.stringify(qas));}catch(e){}document.getElementById("i-q").value="";}
  if(arr.length){attach(d,arr);saveX(d,arr);}
  d.busy=false;busyUI(false);render(d,false);reveal(d);show(d);if(q)setOpen(true);note(d,q?`💬 Answered. ${arr.length} related nodes added.`:`✨ Added ${arr.length} new nodes. Keep tapping ✨ to go deeper.`);
 }catch(e){
  d.busy=false;busyUI(false);render(d,false);
  note(d,e&&e.code==="rate_limited"?"Claude is busy right now. Try again in a minute.":e&&e.code==="not_granted"?"Permission to ask Claude wasn't given.":"Couldn't explore this node. Try again.");
 }
}
document.getElementById("i-go").addEventListener("click",()=>{setErr("");explore(cur);});
const qi=document.getElementById("i-q");
function ask(){const q=qi.value.trim();if(!q){setErr("Type a question first.");qi.focus();return;}setErr("");explore(cur,q);}
document.getElementById("i-ask").addEventListener("click",ask);
qi.addEventListener("keydown",e=>{e.stopPropagation();if(e.key==="Enter"){e.preventDefault();ask();}});
qi.addEventListener("input",()=>setErr(""));
const cb=document.getElementById("clearx");let armed=0;
cb.addEventListener("click",()=>{
 if(!armed){armed=setTimeout(()=>{armed=0;cb.textContent="🧹 Clear explored";},3000);cb.textContent="🧹 Tap again to clear";return;}
 clearTimeout(armed);armed=0;cb.textContent="🧹 Clear explored";
 store={};qas={};try{localStorage.removeItem(SK);localStorage.removeItem(QK);}catch(e){}
 every.forEach(n=>{if(n.data.g||!n._c)return;const keep=n._c.filter(c=>!c.data.g);n._c=keep.length?keep:null;if(n.children)n.children=n._c;if(n.data.c)n.data.c=n.data.c.filter(o=>!o.g);});
 for(let i=every.length-1;i>=0;i--)if(every[i].data.g)every.splice(i,1);
 measure();render(root,true);show(root);
});
function act(d){if(d.depth>0&&d._c){d.children=d.children?null:d._c;render(d,false);}show(d);}
function setAll(open){every.forEach(d=>{if(d.depth>0&&d._c)d.children=open?d._c:null;});render(root,true);}

document.querySelectorAll("[data-f]").forEach(b=>b.addEventListener("click",()=>{
 filter=b.dataset.f;document.querySelectorAll("[data-f]").forEach(x=>x.setAttribute("aria-pressed",x===b));
 if(filter!=="all")all.forEach(c=>{if(c.data.k===filter)c.children=c._c;});
 render(root,true);
}));
document.getElementById("expand").addEventListener("click",()=>setAll(true));
document.getElementById("collapse").addEventListener("click",()=>setAll(false));
document.getElementById("reset").addEventListener("click",fitView);
measure();restore();render(root,false);show(root);
const ro=new ResizeObserver(()=>fitView());
document.fonts.ready.then(()=>{measure();gn.selectAll("*").remove();gl.selectAll("*").remove();every.forEach(d=>{d.ox=0;d.oy=0;});render(root,true);ro.observe(svg.node());});
}
</script>
</body>
</html>
````
