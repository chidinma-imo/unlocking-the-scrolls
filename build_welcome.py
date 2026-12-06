import re
H=open("home.html",encoding="utf-8").read()
CSS=H[H.index("<style>")+7:H.index("</style>")]
base=CSS[:CSS.index(".stage{")]
dust_css=CSS[CSS.index(".dust span{"):CSS.index(".scroll{")]
head=H[:H.index("<style>")].replace("<title>Unlocking The Scrolls — There is more to the Word.</title>","<title>Welcome — Unlocking The Scrolls, by Chidinma Imo</title>").replace('content="Unlocking The Scrolls: a virtual Bible study and Scripture discovery community founded by Chidinma Imo. There is more to the Word."','content="Welcome to Unlocking The Scrolls by Chidinma Imo, and the story of why it began."')
NOTES=[("I","Hi, I'm Chidinma, and I created Unlocking the Scrolls because I know what it feels like to want to understand the Bible for yourself.",0),
("II","I used to love listening to Bible studies on YouTube, but I realised that I didn't really know how to study the Bible independently. I didn't want to keep depending on other people to explain Scripture to me. I wanted to learn how to search it for myself.",0),
("III","Then God led me to the concordance.",1),
("IV","That opened up a whole new way of studying. One passage would lead me to another. I would look up words, examine references, read around verses, write things down and spend hours researching. Sometimes I had ten Bible tabs open at once.",0),
("V","My local church also helped lay a theological foundation for me, but God Himself has been my solid foundation.",0),
("VI","As I continued studying, I began noticing things in Scripture that I wanted to share. I would tell my friends about what I had discovered, and I started thinking about how many other people might be struggling with the same thing.",0),
("VII","Some people read the verses but don't necessarily understand the context, how the passages connect, how to investigate their questions or how to find answers within Scripture.",0),
("VIII","I wanted to create a space where we could do that together.",1),
("IX","The name Unlocking the Scrolls came to me one day. I thought about the scrolls of ancient times and the ancient world surrounding Scripture. The idea was simple:",0),
("","Let's unlock it together.",2),
("X","There is so much to examine, so much to search and so much more to discover in the Word.",0),
("XI","And I believe God wants me to share what I find.",1)]
UL='<svg class="ul" viewBox="0 0 300 12" preserveAspectRatio="none" aria-hidden="true"><path d="M2 8c40-7 90 3 150-2s100 3 146-1" pathLength="1"/></svg>'
fr=""
for k,(no,t,kind) in enumerate(NOTES):
    side=-1 if k%2==0 else 1
    cls="n "+("big" if kind==2 else "slip" if kind==1 else "leaf")
    lab='<span class="no">Note %s</span>'%no if no else ""
    fr+='<article class="%s" style="--r:%.1fdeg;--x:%dpx">%s<p>%s</p>%s</article>'%(cls,side*(.6+(k%3)*.5),side*(10+(k%4)*12),lab,t,UL if kind else "")
    if no=="III": fr+='<div class="conc" aria-hidden="true"><b>CONCORDANCE</b></div>'
CSSW=base+dust_css+r'''
html{scroll-behavior:smooth}body{overflow-x:hidden}
.bar{position:absolute;top:0;left:0;right:0;z-index:12;display:flex;justify-content:space-between;gap:1rem;flex-wrap:wrap;padding:1.1rem 1.4rem;font-family:var(--mono);font-size:.64rem;letter-spacing:.2em;text-transform:uppercase}
.bar a{color:#b9a679;text-decoration:none;margin-left:1.2rem}.bar a:first-child{margin:0;color:var(--parch)}.bar a:hover,.bar a:focus-visible{color:#fff}.bar div{display:flex;flex-wrap:wrap}
.desk{position:relative;overflow:hidden;background:var(--grain),repeating-linear-gradient(90deg,rgba(0,0,0,.3) 0 2px,transparent 2px 13px,rgba(255,200,140,.04) 13px 14px),linear-gradient(#2b1c0e,#1b1209 45%,#100a05)}
.vig{position:fixed;inset:0;z-index:5;pointer-events:none;background:radial-gradient(ellipse at 50% 35%,transparent 25%,rgba(0,0,0,.72))}
.lamp{position:fixed;left:50%;top:-12%;width:1000px;height:900px;max-width:140vw;transform:translateX(-50%);background:radial-gradient(circle,rgba(255,190,110,.24),transparent 62%);animation:flk 5s ease-in-out infinite alternate;pointer-events:none;z-index:4}
@keyframes flk{from{opacity:.75}to{opacity:1}}
.hero{position:relative;min-height:100svh;padding:6.5rem 1.2rem 3rem;text-align:center;z-index:6}
.hero h1{margin:.4rem auto 0;max-width:15em;font-weight:500;font-size:clamp(2rem,6.4vw,4.6rem);line-height:1.02;letter-spacing:.03em;text-transform:uppercase;color:var(--parch);text-shadow:0 2px 24px rgba(0,0,0,.8)}
.by{margin:1rem 0 .3rem;font-family:var(--mono);font-size:.74rem;letter-spacing:.34em;text-transform:uppercase;color:var(--bronze)}
.hi{margin:.8rem 0 0;font-size:clamp(1.3rem,3vw,1.9rem);font-style:italic;color:#d6c595}
.bwrap{perspective:1100px;margin:clamp(2rem,6vh,4rem) auto 0;width:min(86vw,740px)}
.bible{position:relative;height:min(38vw,290px);transform:rotateX(40deg);transform-style:preserve-3d;filter:drop-shadow(0 30px 28px rgba(0,0,0,.7))}
.bible::before{content:"";position:absolute;inset:-9px -12px;background:linear-gradient(#3a1f0e,#1d0f06);border-radius:6px;transform:translateZ(-6px)}
.bp,.flap{position:absolute;top:0;width:50%;height:100%;background:var(--grain),radial-gradient(ellipse at 30% 20%,rgba(130,80,25,.2),transparent 45%),#e3d3a8}
.bp::before,.flap::before{content:"";position:absolute;inset:9% 9% 11%;background:repeating-linear-gradient(0deg,rgba(60,35,10,.5) 0 1px,transparent 1px 8px)}
.bp.l{left:0;box-shadow:inset -34px 0 30px -24px rgba(60,30,5,.75);border-radius:5px 0 0 5px}.bp.r{left:50%;box-shadow:inset 34px 0 30px -24px rgba(60,30,5,.75);border-radius:0 5px 5px 0}
.flap{left:50%;transform-origin:0 50%;animation:flap 7s ease-in-out infinite;border-radius:0 5px 5px 0;box-shadow:inset 34px 0 30px -24px rgba(60,30,5,.75)}
@keyframes flap{0%,100%{transform:rotateY(0)}45%{transform:rotateY(-14deg)}60%{transform:rotateY(-6deg)}}
.rib{position:absolute;left:52%;bottom:-34px;width:11px;height:70px;background:linear-gradient(90deg,#3c1414,#7a2c2c,#3c1414);clip-path:polygon(0 0,100% 0,100% 100%,50% 88%,0 100%)}
.tg{position:absolute;z-index:3;padding:.45rem .8rem;background:#e3d3a8;color:#2a1c12;font-family:var(--mono);font-size:.62rem;letter-spacing:.14em;text-transform:uppercase;box-shadow:0 6px 12px rgba(0,0,0,.6);transform:rotate(var(--r))}
.tg::before{content:"";position:absolute;left:50%;top:-4px;width:8px;height:8px;border-radius:50%;background:#5a2020;transform:translateX(-50%)}
.thr{position:absolute;inset:0;width:100%;height:100%;z-index:2;pointer-events:none}
.thr path{fill:none;stroke:#8a2d2d;stroke-width:1.6;vector-effect:non-scaling-stroke;stroke-dasharray:1;animation:draw 3.4s ease 1s backwards}
@keyframes draw{from{stroke-dashoffset:1}to{stroke-dashoffset:0}}
.ms{position:absolute;z-index:1;background:var(--grain),repeating-linear-gradient(0deg,rgba(60,35,10,.35) 0 1px,transparent 1px 10px),#c9b47e;box-shadow:0 10px 16px rgba(0,0,0,.6);opacity:.9}
.rl{position:absolute;z-index:2;width:min(24vw,230px);height:34px;border-radius:17px;background:linear-gradient(#a58b55,#eadcae 35%,#cdb67e 62%,#5e4620);box-shadow:0 12px 14px rgba(0,0,0,.6)}
.rl::before,.rl::after{content:"";position:absolute;top:2px;width:30px;height:30px;border-radius:50%;background:repeating-radial-gradient(circle,#efe0b2 0 2px,#8a6a38 2px 3px)}.rl::before{left:-8px}.rl::after{right:-8px}
.inkw{position:absolute;z-index:3;width:50px;height:50px;border-radius:50%;background:radial-gradient(circle at 38% 34%,#3a3a3a,#050505 62%);border:3px solid #8a6a38;box-shadow:0 8px 12px rgba(0,0,0,.7)}
.pen{position:absolute;z-index:3;width:min(26vw,250px);height:7px;border-radius:4px;background:linear-gradient(#efe0b8,#7d5c2c);transform:rotate(-26deg);box-shadow:0 8px 10px rgba(0,0,0,.6)}
.pen::after{content:"";position:absolute;left:-14px;top:0;border:3.5px solid transparent;border-right:14px solid #2a2a2a;border-left:0}
.scr{position:absolute;z-index:3;width:min(18vw,170px);height:50px;overflow:visible}.scr path{fill:none;stroke:#7a2626;stroke-width:2.2;stroke-linecap:round;stroke-dasharray:1;animation:draw 5s ease 1.6s backwards}
.cue{position:absolute;left:50%;bottom:1rem;transform:translateX(-50%);font-family:var(--mono);font-size:.64rem;letter-spacing:.28em;text-transform:uppercase;color:var(--bronze);animation:pu 2.6s ease-in-out infinite;z-index:7}@keyframes pu{50%{opacity:.35}}
.notes{position:relative;z-index:6;max-width:700px;margin:0 auto;padding:2rem 1.2rem 4rem;display:flex;flex-direction:column;gap:2.6rem}
.n{position:relative;color:#2a1c12;transform:translateX(var(--x)) rotate(var(--r));background:var(--grain),radial-gradient(ellipse at 15% 20%,rgba(130,80,25,.22),transparent 45%),radial-gradient(ellipse at 90% 90%,rgba(130,80,25,.22),transparent 40%),#e3d3a8;box-shadow:inset 0 0 40px rgba(110,70,20,.3),0 18px 30px rgba(0,0,0,.6)}
.n p{margin:0;font-size:clamp(1.25rem,2.8vw,1.5rem);line-height:1.55}
.leaf{padding:2.4rem clamp(1.4rem,5vw,2.8rem) 2.1rem;border-radius:2px 8px 4px 6px}.slip{padding:1.8rem clamp(1.4rem,5vw,2.4rem);width:min(100%,520px);border-radius:3px;align-self:center}.slip p{font-style:italic;font-size:clamp(1.5rem,3.6vw,2rem);color:#3a2616}
.n.big{background:none;box-shadow:none;text-align:center;padding:1rem 0;align-self:center}.n.big p{font-size:clamp(2.4rem,7vw,4.4rem);font-style:italic;color:var(--parch);line-height:1.1;text-shadow:0 2px 20px rgba(0,0,0,.8)}
.no{position:absolute;top:.7rem;right:1.1rem;font-family:var(--mono);font-size:.58rem;letter-spacing:.2em;text-transform:uppercase;color:#6b4a22}.leaf p{margin-top:.6rem}
.ul{display:block;width:70%;height:12px;margin:.4rem auto 0}.ul path{fill:none;stroke:#7a2626;stroke-width:2.4;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:0}.big .ul{width:min(100%,420px)}.big .ul path{stroke:#a9824a}
@supports(animation-timeline:view()){.ul path{animation:draw linear both;animation-timeline:view();animation-range:entry 20% cover 45%}.n{animation:land linear both;animation-timeline:view();animation-range:entry 0% entry 70%}@keyframes land{from{opacity:.2;translate:0 34px}to{opacity:1;translate:0 0}}}
.conc{align-self:flex-start;margin:-1rem 0 -1rem 4%;width:min(70%,300px);height:62px;transform:rotate(-3deg);border-radius:3px 8px 8px 3px;background:linear-gradient(#5a2c14,#2b130a);box-shadow:0 14px 18px rgba(0,0,0,.7),inset 0 0 0 2px rgba(169,130,74,.55);display:grid;place-items:center}.conc b{font-family:var(--mono);font-weight:400;font-size:.66rem;letter-spacing:.34em;color:#d2ae72}
.end{position:relative;z-index:6;text-align:center;padding:2rem 1.2rem 6rem}
.btn{display:inline-block;margin:.4rem;font-family:var(--mono);font-size:.72rem;letter-spacing:.2em;text-transform:uppercase;text-decoration:none;color:#2a1c12;background:var(--parch);padding:1rem 1.7rem;border:1px solid var(--parch);transition:.3s}.btn.g{background:none;color:var(--parch);border-color:rgba(169,130,74,.7)}.btn:hover,.btn:focus-visible{background:var(--bronze);border-color:var(--bronze);color:#fff}
.sign{margin-top:4rem;font-family:var(--mono);font-size:.62rem;letter-spacing:.22em;text-transform:uppercase;color:#8d7b53;line-height:2}.sign b{display:block;font-weight:400;color:var(--parch);letter-spacing:.3em}
.arr{position:fixed;inset:0;z-index:30;background:var(--grain),#e3d3a8;pointer-events:none;opacity:0;animation:arr 1.6s ease .1s backwards}@keyframes arr{from{opacity:1}}
@media(max-width:760px){.tg,.thr,.ms,.inkw,.pen,.scr{display:none}.rl{width:36vw}.n{transform:rotate(var(--r));--x:0px}.bible{height:46vw}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.ul path,.thr path,.scr path{stroke-dashoffset:0}}
'''
SCR='<svg class="scr" style="right:9%%;top:%s" viewBox="0 0 170 50" aria-hidden="true"><path d="M4 30c10-22 18-22 16 0s10 20 18 0c6-18 14-18 12 2s12 16 20-2c6-14 14-12 12 4s14 12 24-6c6-10 12-8 14 0" pathLength="1"/></svg>'
BODY='''</style></head><body>
<div class="lamp"></div><div class="vig"></div>
<main class="desk"><div class="bar"><a href="index.html">Unlocking The Scrolls</a><div><a href="method.html">The Method</a><a href="studies.html">Scripture Studies</a><a href="about.html">About</a></div></div>
<section class="hero"><p class="by">By Chidinma Imo</p><h1>Welcome to Unlocking the Scrolls</h1><p class="hi">Hi, I'm Chidinma&hellip;</p>
<svg class="thr" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true"><path d="M10 43C14 50 20 52 24 60S30 74 38 80"/><path d="M24 60C30 56 36 58 41 68" /></svg>
<span class="tg" style="left:6%;top:36%;--r:-4deg">Genesis 1:3</span><span class="tg" style="left:18%;top:54%;--r:3deg">Psalm 33:9</span><span class="tg" style="left:7%;top:68%;--r:-2deg">Isaiah 55:11</span>
<div class="rl" style="right:5%;top:30%;transform:rotate(8deg)"></div><div class="ms" style="right:8%;top:52%;width:150px;height:112px;transform:rotate(-7deg)"></div><div class="ms" style="left:5%;top:80%;width:130px;height:96px;transform:rotate(6deg)"></div>
<div class="inkw" style="right:12%;top:72%"></div><div class="pen" style="right:7%;top:76%"></div>@@SCR@@
<div class="bwrap"><div class="bible"><div class="bp l"></div><div class="bp r"></div><div class="flap"></div><div class="rib"></div></div></div>
<p class="cue">Read on &darr;</p></section>
<section class="notes" aria-label="Chidinma's story">@@NOTES@@</section>
<section class="end"><a class="btn" href="studies.html">Explore the Scripture Studies</a><a class="btn g" href="method.html">Back to the method</a>
<p class="sign"><b>Unlocking The Scrolls</b>Keep searching. Keep asking. Keep unlocking.</p></section>
<div class="dust" aria-hidden="true">@@DUST@@</div><div class="arr"></div></main></body></html>'''
import random;random.seed(5)
dust="".join('<span style="left:%d%%;top:%d%%;--s:%.1fpx;--d:%ds;--x:%dpx;animation-delay:-%ds"></span>'%(random.randint(3,97),random.randint(8,92),random.uniform(1.5,3.4),random.randint(11,22),random.randint(-40,40),random.randint(0,20)) for _ in range(16))
out=head+"<style>"+CSSW+BODY.replace("@@SCR@@",SCR%"84%").replace("@@NOTES@@",fr).replace("@@DUST@@",dust)
open("welcome.html","w",encoding="utf-8").write(out);shutil.copy("welcome.html","site/welcome.html")
