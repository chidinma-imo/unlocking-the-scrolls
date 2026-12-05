#!/usr/bin/env python3
"""Builds every page as plain, complete HTML. Run: python3 build.py
Reads content/studies.json and content/studies/*.txt, writes the .html pages."""
import json, re, html, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
os.makedirs("site",exist_ok=True)
import shutil; shutil.copy("css/style.css","site/style.css")
JS=open("js/site.js",encoding="utf-8").read()
E = html.escape
NAV = [("index.html","Home"),("studies.html","Scripture Studies"),("apologetics.html","Biblical Apologetics"),("bible-quran.html","Bible &amp; Qur'an"),("reflections.html","Reflections"),("about.html","About")]
ROM = ["I","II","III","IV","V","VI","VII","VIII","IX","X"]
def inl(s): return re.sub(r"\*(.+?)\*", r"<em>\1</em>", re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", E(s, quote=False)))
def tag(st): return '<span class="tag %s">%s</span>' % ("done" if st=="completed" else "ongoing", "Completed" if st=="completed" else "Ongoing")
def nav(cur): return "".join('<a href="%s"%s>%s</a>' % (h, ' aria-current="page"' if h==cur else "", t) for h,t in NAV)
def page(fname, title, desc, body, cls="", cur=None, script=""):
    cur = cur or fname
    open("site/"+fname,"w",encoding="utf-8").write('''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%s</title><meta name="description" content="%s"><meta name="theme-color" content="#0c0a08">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=Space+Mono&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css"></head><body class="%s">
<header class="site"><div class="bar"><a class="brand" href="index.html">Unlocking <span>The</span> Scrolls</a><nav class="main" aria-label="Main">%s</nav></div></header>
<main>%s</main>
<footer class="site"><a class="brand" href="index.html">Unlocking <span>The</span> Scrolls</a><p class="label">Scripture &middot; Observation &middot; Inquiry</p><nav class="main" aria-label="Footer">%s</nav><p>&copy; 2026 Unlocking The Scrolls</p></footer>%s</body></html>''' % (E(title), E(desc), cls, nav(cur), body, nav(cur), script))
def row(s, i, href):
    return '<a class="row" href="%s" data-s="%s" data-t="%s"><span class="no">%s</span><span><span class="label">%s</span><h3>%s</h3></span><span class="rs">%s<br><br>%s</span><span class="arr">&rarr;</span></a>' % (href, s["status"], E((s["title"]+" "+s["passage"]).lower()), ROM[i], E(s["passage"]), E(s["title"]), tag(s["status"]), E(s["findingsLabel"]))
def render(txt):
    out=toc=""; n=0; opn=False; sup=False; lst=None; q=[]
    def cl():
        nonlocal out,lst
        if lst: out+="</%s>"%lst; lst=None
    def cs():
        nonlocal out,sup
        if sup: out+="</div>"; sup=False
    def fq():
        nonlocal out,q
        if q: out+="<blockquote>"+"<br>".join(q)+"</blockquote>"; q=[]
    def sec():
        nonlocal out,opn
        cl();cs();fq()
        if opn: out+="</section>"; opn=False
    for raw in txt.splitlines():
        l=raw.strip()
        if not l: continue
        if l[0]==">": cl(); q.append(inl(re.sub(r"^>\s?","",l))); continue
        fq()
        m=re.match(r"== (.+)",l)
        if m: sec(); n+=1; out+='<div class="part-head" id="p%d">%s</div>'%(n,inl(m[1])); toc+='<li class="part">%s</li>'%inl(m[1]); continue
        m=re.match(r"## (.+)",l)
        if m: sec(); n+=1; out+='<section class="sec-wrap" id="s%d"><h2>%s</h2>'%(n,inl(m[1])); opn=True; toc+='<li><a href="#s%d">%s</a></li>'%(n,inl(m[1])); continue
        m=re.match(r"### (.+)",l)
        if m: cl();cs(); out+="<h3>%s</h3>"%inl(m[1]); continue
        m=re.match(r"ref: (.+)",l)
        if m: cl();cs(); out+='<p><span class="ref">%s</span></p>'%inl(m[1]); continue
        if l=="support:": cl();cs(); out+='<div class="support"><span class="label">Supporting Scriptures</span>'; sup=True; continue
        m=re.match(r"\+ (.+?) \| (.+)",l)
        if m: out+="<div><b>%s</b><i>%s</i></div>"%(inl(m[1]),inl(m[2])); continue
        cs()
        m=re.match(r"finding: (.+)",l)
        if m: cl(); out+='<div class="finding"><span class="label">Finding</span>%s</div>'%inl(m[1]); continue
        if l=="---": cl(); continue
        m=re.match(r"- (.+)",l)
        if m:
            if lst!="ul": cl(); out+="<ul>"; lst="ul"
            out+="<li>%s</li>"%inl(m[1]); continue
        m=re.match(r"\d+\. (.+)",l)
        if m:
            if lst!="ol": cl(); out+="<ol>"; lst="ol"
            out+="<li>%s</li>"%inl(m[1]); continue
        cl(); out+="<p>%s</p>"%inl(l)
    sec(); return out,toc
S=json.load(open("content/studies.json",encoding="utf-8"))
for i,s in enumerate(S):
    body,toc=render(open("content/studies/%s.txt"%s["slug"],encoding="utf-8").read())
    pv=S[i-1] if i>0 else None; nx=S[i+1] if i<len(S)-1 else None
    note='<p class="note">This study is still in progress. It ends where the notes currently end; no conclusion has been written.</p>' if s["status"]=="ongoing" else ""
    pn='<div class="pn"><span>%s</span><span style="text-align:right">%s</span></div>'%(
      '<a href="study-%s.html">&larr; %s</a>'%(pv["slug"],E(pv["title"])) if pv else "",
      '<a href="study-%s.html">%s &rarr;</a>'%(nx["slug"],E(nx["title"])) if nx else "")
    page("study-%s.html"%s["slug"], s["title"]+" — Unlocking The Scrolls", "Bible study: "+s["passage"], '<div class="shero"><div class="in"><a class="back" href="studies.html">&larr; Study library</a><div class="meta"><span class="label">%s</span>%s</div><h1>%s</h1>%s</div></div><div class="study"><aside class="toc" aria-label="Contents"><span class="label">Contents</span><ol>%s</ol></aside><article class="sheet">%s%s<p style="margin-top:2rem"><a class="back" href="studies.html">Return to the library</a></p></article></div>'%(E(s["passage"]),tag(s["status"]),E(s["title"]),note,toc,body,pn), "reader", "studies.html")
rows="".join(row(s,i,"study-%s.html"%s["slug"]) for i,s in enumerate(S))
page("studies.html","Scripture Studies — Unlocking The Scrolls","A library of verse-by-verse Bible studies, observations and findings.",'<span class="label">The Library</span><h1 class="page">Scripture Studies</h1><p class="intro">Passage-by-passage observations drawn from close reading of Scripture. Completed studies are marked as such; ongoing studies are still being written.</p><div class="tools" id="tools" hidden><input id="q" type="search" placeholder="Search by title or passage" aria-label="Search studies"><select id="st" aria-label="Filter by status"><option value="">All studies</option><option value="completed">Completed</option><option value="ongoing">Ongoing</option></select></div><div class="rows" id="library" style="margin-top:2.4rem">%s</div>'%rows, script='<script>'+JS+'</script>')
def empty(f,t,d,e): page(f,t+" — Unlocking The Scrolls",d,'<span class="label">Unlocking The Scrolls</span><h1 class="page">%s</h1><p class="intro">%s</p><div class="empty" style="margin-top:2.5rem">%s</div>'%(t,d,e))
empty("apologetics.html","Biblical Apologetics","Questions about biblical interpretation and defence, approached with careful reading of the text.","No articles have been published in this section yet. They will appear here as they are written.")
empty("bible-quran.html","Bible &amp; Qur'an","Comparative studies of biblical and Qur'anic texts, with references and structured discussion.","No comparative studies have been published yet. They will appear here as they are written.")
empty("reflections.html","Reflections","Personal written observations on Scripture and study.","No reflections have been published yet. They will appear here as they are written.")
page("about.html","About — Unlocking The Scrolls","The purpose and approach of Unlocking The Scrolls.",'<span class="label">Purpose &amp; Approach</span><h1 class="page">About</h1><div style="max-width:720px"><p>Unlocking The Scrolls is a place for studying Scripture slowly. Each study begins with a passage and records what is noticed in the text itself: repeated patterns, careful distinctions between words, the order in which events are told, and the connections that other passages of Scripture make.</p><p>The studies are written as findings. A finding states what was observed, shows the verses it rests on, and lists supporting Scriptures. Where a question is left open, it is left open.</p><p>The site is organised into Scripture Studies, Biblical Apologetics, Bible &amp; Qur\'an, and Reflections. A section only contains what has actually been written. Studies still in progress are labelled as ongoing.</p><p><a class="btn" href="studies.html">Enter the Scripture Studies</a></p></div>')
page("index.html","Unlocking The Scrolls — Scripture studies and observations","Careful study of Scripture: passages examined, patterns observed, and questions of interpretation and apologetics explored.",'''<div class="hero"><div class="in"><span class="label">An archive of careful reading</span>
<h1><b>Unlocking</b><i>the</i><b>Scrolls</b></h1>
<p class="tagline">Uncovering Scripture. Examining truth. Following the text.</p>
<p class="lead">A study archive where passages are read slowly, patterns are noticed, distinctions are drawn, and the questions the text raises are followed wherever they lead.</p>
<a class="btn" href="studies.html">Enter the Scripture Studies</a><a class="btn ghost" href="about.html">About the project</a></div><span class="cue"></span></div>
<div class="wrap"><section class="block"><span class="label">Now open</span><h2 class="sec">The Studies</h2><div class="rows">%s</div></section></div>
<div class="pull parch"><q>When God speaks, what He says comes to pass.</q><span class="label">Genesis 1 &middot; Finding 1</span></div>
<div class="wrap"><section class="block"><span class="label">The Chambers</span><h2 class="sec">Four Areas of the Archive</h2><div class="rows">
<a class="row" href="studies.html"><span class="no">I</span><span><h3>Scripture Studies</h3></span><span class="rs">Open</span><span class="arr">&rarr;</span></a>
<a class="row" href="apologetics.html"><span class="no">II</span><span><h3>Biblical Apologetics</h3></span><span class="rs">No entries yet</span><span class="arr">&rarr;</span></a>
<a class="row" href="bible-quran.html"><span class="no">III</span><span><h3>Bible &amp; Qur'an</h3></span><span class="rs">No entries yet</span><span class="arr">&rarr;</span></a>
<a class="row" href="reflections.html"><span class="no">IV</span><span><h3>Reflections</h3></span><span class="rs">No entries yet</span><span class="arr">&rarr;</span></a></div></section></div>'''%rows,"home")
print("built",len(S),"studies")
