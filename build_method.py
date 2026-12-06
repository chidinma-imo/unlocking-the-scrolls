import random
random.seed(11)
SV='<svg viewBox="0 0 120 120" width="150" height="150" fill="none" stroke="#2a1c12" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
RB='stroke="#5a2020"'
def wedges():
    o=""
    for r,y in enumerate((26,60,94)):
        for c,x in enumerate((18,52,86)):
            for k in range(2+(r+c)%2):
                a=(r*37+c*53+k*71)%90-30
                o+='<path transform="translate(%d %d) rotate(%d)" d="M0 0l15 4-15 4z M-4 12l12 0" fill="#2a1c12" fill-opacity=".85"/>'%(x+k*9,y+k*7,a)
    return o
ICON=[
 ("Search","We search the text carefully rather than assuming we already know the answer.",SV+'<path d="M14 26h58M14 40h70M14 54h44M14 68h62M14 82h36" opacity=".45"/><circle cx="68" cy="58" r="27" fill="#e3d3a8" fill-opacity=".55"/><circle cx="68" cy="58" r="22" stroke-width="1"/><path d="M88 79l22 25" stroke-width="7"/><path d="M52 62h32" '+RB+' stroke-width="3.5"/></svg>'),
 ("Context","We examine what comes before, after and around the passage.",SV+'<path d="M16 18h66M16 31h50M16 44h60" opacity=".4"/><path d="M10 56h100M10 80h100" stroke-width="1.2"/><path d="M20 68h76" '+RB+' stroke-width="4"/><path d="M6 52v32M114 52v32M6 52h8M6 84h8M114 52h-8M114 84h-8"/><path d="M16 96h66M16 108h48" opacity=".4"/></svg>'),
 ("Revelation","We notice what Scripture begins to reveal.",SV+'<path d="M12 98c16-8 32-8 48 2c16-10 32-10 48-2V72C92 64 76 64 60 74C44 64 28 64 12 72z"/><path d="M60 74v26"/><path d="M60 56V36M44 60L32 42M76 60l12-18M28 68L10 58M92 68l18-10" opacity=".7"/><path d="M42 24q18-20 36 0q-18 20-36 0z" fill="#e3d3a8" fill-opacity=".6"/><circle cx="60" cy="24" r="5" fill="#5a2020" stroke="none"/></svg>'),
 ("Observation","We pay attention to what the text actually says.",SV+'<path d="M8 40q52-48 104 0q-52 48-104 0z" fill="#e3d3a8" fill-opacity=".5"/><circle cx="60" cy="40" r="17"/><circle cx="60" cy="40" r="7" fill="#5a2020" stroke="none"/><path d="M60 8V2M30 14l-4-6M90 14l4-6" opacity=".6"/><path d="M18 78h84M18 92h60M18 106h72" opacity=".5"/><path d="M34 76v6M54 76v6M74 90v6" '+RB+' stroke-width="3"/></svg>'),
 ("Language","We examine words, language and meaning.",SV+wedges()+'<path d="M8 112h104" stroke-width="1" opacity=".5"/></svg>'),
 ("Links","We connect Scripture with Scripture.",SV+'<g stroke-width="1.8"><rect x="8" y="10" width="40" height="30" rx="2" fill="#e3d3a8" fill-opacity=".5"/><path d="M14 20h28M14 28h20"/><rect x="72" y="14" width="40" height="30" rx="2" fill="#e3d3a8" fill-opacity=".5"/><path d="M78 24h28M78 32h18"/><rect x="38" y="78" width="44" height="32" rx="2" fill="#e3d3a8" fill-opacity=".5"/><path d="M44 88h32M44 96h22"/></g><path d="M48 28c14 6 14 6 24 2M30 40c4 18 8 28 16 38M92 44c-2 16-14 26-24 34" '+RB+' stroke-width="2.6"/><circle cx="48" cy="28" r="3.5" fill="#5a2020" stroke="none"/><circle cx="72" cy="30" r="3.5" fill="#5a2020" stroke="none"/><circle cx="46" cy="78" r="3.5" fill="#5a2020" stroke="none"/><circle cx="68" cy="78" r="3.5" fill="#5a2020" stroke="none"/></svg>'),
 ("Scripture","Everything returns to Scripture.",SV+'<path d="M8 96c18-10 34-10 52 2c18-12 34-12 52-2V28C94 18 78 18 60 30C42 18 26 18 8 28z" fill="#e3d3a8" fill-opacity=".5"/><path d="M60 30v68"/><path d="M20 44h30M20 56h26M20 68h30M20 80h22" opacity=".5"/><rect x="68" y="50" width="38" height="13" fill="#5a2020" fill-opacity=".2" stroke="none"/><path d="M70 44h32M70 74h28M70 86h22" opacity=".5"/><path d="M70 62h34" '+RB+' stroke-width="3"/><path d="M60 8l4 6-4 6-4-6z" fill="#5a2020" stroke="none"/></svg>')]
R=["I","II","III","IV","V","VI","VII"];L="SCROLLS"
leaves=""
for n,(w,m,ic) in enumerate(ICON):
    tr="".join('<b%s>%s</b>'%(' class="on"' if k==n else '',c) for k,c in enumerate(L))
    leaves+='''<section class="leaf" style="--n:%d" aria-label="Page %d of 7: %s"><div class="f"><div class="top"><span>Page %s of VII</span><span class="trk">%s</span></div>%s<h2><em>%s</em>%s</h2><i class="gem"></i><p>%s</p></div><div class="b"></div></section>'''%(n,n+1,w,R[n],tr,ic,w[0].upper(),w[1:].upper(),m)
dust="".join('<span style="left:%d%%;top:%d%%;--s:%.1fpx;--d:%ds;--x:%dpx;animation-delay:-%ds"></span>'%(random.randint(3,97),random.randint(8,92),random.uniform(1.5,3.4),random.randint(11,22),random.randint(-40,40),random.randint(0,20)) for _ in range(18))
H=open("home.html",encoding="utf-8").read()
head=H[:H.index("<style>")]
css=H[H.index("<style>")+7:H.index("</style>")]
keep=css[:css.index(".scroll{")]  # root vars, stage, world, light, table, frag, dust
head=head.replace("<title>Unlocking The Scrolls — There is more to the Word.</title>","<title>The S.C.R.O.L.L.S. Method — Unlocking The Scrolls</title>")
M=r'''
.stage{display:block}.opened .world{transform:none}
.bar{position:absolute;top:0;left:0;right:0;z-index:12;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;padding:1.1rem 1.4rem;font-family:var(--mono);font-size:.64rem;letter-spacing:.2em;text-transform:uppercase}
.bar a{color:#b9a679;text-decoration:none;margin-left:1.2rem}.bar a:first-child{margin:0;color:var(--parch)}.bar a:hover,.bar a:focus-visible{color:#fff}.bar div{display:flex;flex-wrap:wrap}
.vh{position:absolute;left:-9999px}
:root{--pw:min(84vw,500px);--ph:min(66vh,620px)}
.book{position:absolute;left:50%;top:47%;width:var(--pw);height:var(--ph);margin-top:calc(var(--ph)/-2);perspective:2400px;transform-style:preserve-3d;transform:translateX(calc(var(--pw)/-2));transition:transform 1.3s cubic-bezier(.35,.05,.25,1)}
.book.spread{transform:translateX(0)}
.leaf{position:absolute;inset:0;transform-origin:0 50%;transform-style:preserve-3d;transform:translateZ(calc(var(--n)*-1.5px));transition:transform 1.3s cubic-bezier(.35,.05,.25,1);cursor:pointer}
.leaf.t{transform:translateZ(calc(var(--n)*1.5px)) rotateY(-180deg)}.leaf.go{animation:fold 1.3s}
@keyframes fold{50%{filter:brightness(.78)}}
.f,.b{position:absolute;inset:0;backface-visibility:hidden;-webkit-backface-visibility:hidden;border-radius:3px 10px 10px 3px;background:var(--grain),radial-gradient(ellipse at 20% 25%,rgba(130,80,25,.22),transparent 40%),radial-gradient(ellipse at 85% 85%,rgba(130,80,25,.25),transparent 38%),#e3d3a8;box-shadow:inset 34px 0 34px -26px rgba(60,30,5,.75),inset -2px 0 6px rgba(60,30,5,.4),0 14px 28px rgba(0,0,0,.4)}
.b{transform:rotateY(180deg);box-shadow:inset -34px 0 34px -26px rgba(60,30,5,.75),0 14px 28px rgba(0,0,0,.4);background-image:var(--grain),repeating-linear-gradient(0deg,rgba(60,35,10,.14) 0 1px,transparent 1px 15px),radial-gradient(ellipse at 70% 30%,rgba(130,80,25,.25),transparent 45%);background-color:#d9c690}
.f{display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;color:#2a1c12;padding:2.2rem clamp(1.3rem,6vw,3rem) 2rem;gap:.5rem}
.top{position:absolute;top:1.1rem;left:2.4rem;right:1.6rem;display:flex;justify-content:space-between;font-family:var(--mono);font-size:.58rem;letter-spacing:.18em;text-transform:uppercase;color:#6b4a22}
.trk b{font-weight:400;opacity:.45;margin-left:.35em}.trk b.on{opacity:1;color:#5a2020}
.f svg{margin:.6rem 0 .4rem;filter:drop-shadow(0 1px 0 rgba(255,240,200,.5))}
.f h2{margin:0;font-weight:500;font-size:clamp(1.5rem,5.4vw,2.6rem);letter-spacing:.08em;line-height:1}.f h2 em{font-style:normal;color:#5a2020;font-size:1.25em;letter-spacing:.04em}
.gem{display:block;width:8px;height:8px;background:#5a2020;transform:rotate(45deg);margin:.9rem 0 .5rem}
.f p{margin:0;max-width:22em;font-size:clamp(1.15rem,3.4vw,1.45rem);line-height:1.45;font-style:italic;color:#3a2616}
.ctl{position:absolute;left:0;right:0;bottom:3.2vh;z-index:12;display:flex;align-items:center;justify-content:center;gap:1.1rem;font-family:var(--mono);font-size:.68rem;letter-spacing:.2em;text-transform:uppercase}
.ctl button,.ctl a.go{background:none;border:1px solid rgba(169,130,74,.6);color:var(--parch);padding:.75rem 1.1rem;font:inherit;letter-spacing:inherit;text-transform:inherit;cursor:pointer;text-decoration:none;transition:.3s}
.ctl button:hover:not(:disabled),.ctl a.go:hover,.ctl button:focus-visible,.ctl a.go:focus-visible{background:var(--parch);color:#2a1c12}.ctl button:disabled{opacity:.3;cursor:default}
.dots{display:flex;gap:.45rem}.dots button{width:11px;height:11px;padding:0;border-radius:50%;border:1px solid var(--bronze)}.dots button[aria-current=true]{background:var(--bronze)}
.fl{position:absolute;inset:0;z-index:40;background:var(--grain),#e3d3a8;opacity:0;pointer-events:none;transition:opacity .9s ease}.leaving .fl{opacity:1}
.arr{position:absolute;inset:0;z-index:30;background:var(--grain),#e3d3a8;pointer-events:none;opacity:0;animation:arr 1.5s ease .1s backwards}@keyframes arr{from{opacity:1}}
html:not(.js) .stage{height:auto;overflow:visible;padding:5rem 1rem}html:not(.js) .book,html:not(.js) .leaf{position:relative;inset:auto;transform:none;margin:0 auto 2rem;width:var(--pw);height:var(--ph);perspective:none}html:not(.js) .b,html:not(.js) .ctl{display:none}
@media(max-width:760px){.book{left:8vw;transform:none}.book.spread{transform:none}.ctl{gap:.6rem}.ctl button{padding:.7rem .8rem}.dots{display:none}}
@media(prefers-reduced-motion:reduce){.arr{animation:none}}
'''
body='''</style></head><body class="opened">
<main class="stage" id="stage"><div class="world"><div class="light"></div><div class="table"></div><div class="frag f1"></div><div class="frag f2"></div></div>
<div class="bar"><a href="index.html">Unlocking The Scrolls</a><div><a href="studies.html">Scripture Studies</a><a href="about.html">About</a></div></div>
<h1 class="vh">The S.C.R.O.L.L.S. method: seven words for studying Scripture</h1>
<div class="book" id="book">@@LEAVES@@</div>
<div class="ctl" role="group" aria-label="Page controls"><button id="pv" disabled aria-label="Previous page">&larr; Back</button><div class="dots" id="dots"></div><button id="nx" aria-label="Turn to the next page">Turn page &rarr;</button><a class="go" id="go" href="welcome.html" hidden>Enter the study &rarr;</a></div>
<p class="vh" id="live" aria-live="polite"></p><div class="dust" aria-hidden="true">@@DUST@@</div><div class="arr"></div><div class="fl"></div></main>
<script>(function(){var h=document.documentElement,bk=document.getElementById("book"),lv=[].slice.call(bk.children),i=0,N=lv.length,pv=document.getElementById("pv"),nx=document.getElementById("nx"),go=document.getElementById("go"),dots=document.getElementById("dots"),live=document.getElementById("live"),busy=0;
lv.forEach(function(l,k){var d=document.createElement("button");d.setAttribute("aria-label","Go to page "+(k+1)+": "+l.getAttribute("aria-label").split(": ")[1]);d.onclick=function(){to(k)};dots.appendChild(d);l.addEventListener("click",function(){if(k===i)to(i+1);else if(k===i-1)to(i-1)})});
function paint(){lv.forEach(function(l,k){l.classList.toggle("t",k<i)});bk.classList.toggle("spread",i>0);pv.disabled=i===0;nx.hidden=i===N-1;go.hidden=i!==N-1;[].forEach.call(dots.children,function(d,k){d.setAttribute("aria-current",k===i)});live.textContent=lv[i].getAttribute("aria-label")}
function to(k){if(k<0||k>=N||k===i)return;var a=Math.min(i,k),b=Math.max(i,k);for(var j=a;j<b;j++){lv[j].classList.add("go");(function(e){setTimeout(function(){e.classList.remove("go")},1300)})(lv[j])}i=k;paint()}
nx.onclick=function(){to(i+1)};pv.onclick=function(){to(i-1)};
addEventListener("keydown",function(e){if(e.key==="ArrowRight")to(i+1);if(e.key==="ArrowLeft")to(i-1)});
var sx=null;addEventListener("pointerdown",function(e){sx=e.clientX});addEventListener("pointerup",function(e){if(sx===null)return;var d=e.clientX-sx;sx=null;if(Math.abs(d)>60)to(i+(d<0?1:-1))});
go.addEventListener("click",function(e){if(e.metaKey||e.ctrlKey||e.shiftKey)return;e.preventDefault();h.classList.add("leaving");setTimeout(function(){location.href=go.href},950);setTimeout(function(){h.classList.remove("leaving")},6000)});addEventListener("pageshow",function(){h.classList.remove("leaving")});
paint();h.classList.add("js")})();</script></body></html>'''
out=head+"<style>"+keep+M+body.replace("@@LEAVES@@",leaves).replace("@@DUST@@",dust)
open("method.html","w",encoding="utf-8").write(out)
shutil.copy("method.html","site/method.html")
