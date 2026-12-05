(function () {
  var NAV = [["index.html","Home"],["studies.html","Scripture Studies"],["apologetics.html","Biblical Apologetics"],["bible-quran.html","Bible & Qur'an"],["reflections.html","Reflections"],["about.html","About"]];
  var page = (location.pathname.split("/").pop() || "index.html");
  if (page === "study.html") page = "studies.html";
  var nav = NAV.map(function (n) {
    return '<a href="' + n[0] + '"' + (n[0] === page ? ' aria-current="page"' : "") + ">" + n[1].replace("&", "&amp;") + "</a>";
  }).join("");
  var h = document.getElementById("hdr");
  if (h) h.innerHTML = '<div class="bar"><a class="brand" href="index.html">Unlocking <span>The</span> Scrolls</a><nav class="main" aria-label="Main">' + nav + "</nav></div>";
  var f = document.getElementById("ftr");
  if (f) f.innerHTML = '<a class="brand" href="index.html">Unlocking <span>The</span> Scrolls</a><p class="mono">Scripture · Observation · Inquiry</p><nav class="main" aria-label="Footer">' + nav + '</nav><p>&copy; ' + new Date().getFullYear() + " Unlocking The Scrolls</p>";

  function esc(s) { return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"); }
  function inl(s) { return esc(s).replace(/\*\*(.+?)\*\*/g, "<strong>$1</strong>").replace(/\*(.+?)\*/g, "<em>$1</em>"); }
  function tag(st) { return '<span class="tag ' + (st === "completed" ? "done" : "ongoing") + '">' + (st === "completed" ? "Completed" : "Ongoing") + "</span>"; }
  function card(s, i) {
    var R = ["I","II","III","IV","V","VI","VII","VIII","IX","X"];
    return '<a class="row reveal" href="study.html?s=' + s.slug + '"><span class="no">' + (R[i] || i + 1) + '</span><span><span class="label">' + esc(s.passage) + "</span><h3>" + esc(s.title) + '</h3></span><span class="rs">' + tag(s.status) + "<br><br>" + s.findingsLabel + '</span><span class="arr">&rarr;</span></a>';
  }
  function load() { return fetch("content/studies.json").then(function (r) { return r.json(); }); }

  // Home: featured studies
  var feat = document.getElementById("featured");
  if (feat) load().then(function (l) { feat.innerHTML = l.map(card).join(""); reveal(); }).catch(function () { feat.innerHTML = '<p class="empty">Studies could not be loaded.</p>'; });

  // Library with search + filter
  var lib = document.getElementById("library");
  if (lib) load().then(function (l) {
    var q = document.getElementById("q"), st = document.getElementById("st");
    function draw() {
      var t = q.value.toLowerCase(), s = st.value;
      var r = l.filter(function (x) { return (!s || x.status === s) && (x.title + " " + x.passage).toLowerCase().indexOf(t) > -1; });
      lib.innerHTML = r.length ? r.map(card).join("") : '<p class="empty">No studies match.</p>'; reveal();
    }
    q.oninput = st.onchange = draw; draw();
  });

  // Study page
  var root = document.getElementById("study");
  if (root) {
    var slug = new URLSearchParams(location.search).get("s");
    load().then(function (list) {
      var i = list.findIndex(function (x) { return x.slug === slug; });
      if (i < 0) { root.innerHTML = '<p class="empty">Study not found. <a href="studies.html">Return to the library</a>.</p>'; return; }
      var meta = list[i];
      document.title = meta.title + " — Unlocking The Scrolls";
      return fetch("content/studies/" + slug + ".txt").then(function (r) { return r.text(); }).then(function (txt) { render(txt, meta, list, i); });
    }).catch(function () { root.innerHTML = '<p class="empty">This study could not be loaded. If you opened the file directly, run a local server (see README).</p>'; });
  }

  function render(txt, meta, list, i) {
    var out = "", toc = "", n = 0, open = false, support = false, list_ = null, quote = [];
    function closeList() { if (list_) { out += "</" + list_ + ">"; list_ = null; } }
    function closeSupport() { if (support) { out += "</div>"; support = false; } }
    function flushQuote() { if (quote.length) { out += "<blockquote>" + quote.join("<br>") + "</blockquote>"; quote = []; } }
    function closeSec() { closeList(); closeSupport(); flushQuote(); if (open) { out += "</section>"; open = false; } }
    txt.split(/\r?\n/).forEach(function (raw) {
      var line = raw.trim(), m;
      if (!line) return;
      if (line.charAt(0) === ">") { closeList(); quote.push(inl(line.replace(/^>\s?/, ""))); return; }
      flushQuote();
      if ((m = line.match(/^== (.+)/))) { closeSec(); n++; out += '<div class="part-head" id="p' + n + '">' + inl(m[1]) + "</div>"; toc += '<li class="part">' + inl(m[1]) + "</li>"; return; }
      if ((m = line.match(/^## (.+)/))) { closeSec(); n++; out += '<section class="sec-wrap reveal" id="s' + n + '"><h2>' + inl(m[1]) + "</h2>"; open = true; toc += '<li><a href="#s' + n + '">' + inl(m[1]) + "</a></li>"; return; }
      if ((m = line.match(/^### (.+)/))) { closeList(); closeSupport(); out += "<h3>" + inl(m[1]) + "</h3>"; return; }
      if ((m = line.match(/^ref: (.+)/))) { closeList(); closeSupport(); out += '<p><span class="ref">' + inl(m[1]) + "</span></p>"; return; }
      if (line === "support:") { closeList(); closeSupport(); out += '<div class="support"><span class="label">Supporting Scriptures</span>'; support = true; return; }
      if ((m = line.match(/^\+ (.+?) \| (.+)/))) { out += "<div><b>" + inl(m[1]) + "</b><i>" + inl(m[2]) + "</i></div>"; return; }
      closeSupport();
      if ((m = line.match(/^finding: (.+)/))) { closeList(); out += '<div class="finding"><span class="label">Finding</span>' + inl(m[1]) + "</div>"; return; }
      if (line === "---") { closeList(); return; }
      if ((m = line.match(/^- (.+)/))) { if (list_ !== "ul") { closeList(); out += "<ul>"; list_ = "ul"; } out += "<li>" + inl(m[1]) + "</li>"; return; }
      if ((m = line.match(/^\d+\. (.+)/))) { if (list_ !== "ol") { closeList(); out += "<ol>"; list_ = "ol"; } out += "<li>" + inl(m[1]) + "</li>"; return; }
      closeList(); out += "<p>" + inl(line) + "</p>";
    });
    closeSec();
    var prev = list[i - 1], next = list[i + 1];
    root.innerHTML =
      '<div class="shero"><div class="in"><a class="back" href="studies.html">&larr; Study library</a><div class="meta"><span class="label">' + esc(meta.passage) + "</span>" + tag(meta.status) + "</div><h1>" + esc(meta.title) + "</h1>" +
      (meta.status === "ongoing" ? '<p class="note">This study is still in progress. It ends where the notes currently end; no conclusion has been written.</p>' : "") + "</div></div>" +
      '<div class="study"><aside class="toc" aria-label="Contents"><span class="label">Contents</span><ol>' + toc + "</ol></aside>" +
      '<article class="sheet">' + out + '<div class="pn"><span>' + (prev ? '<a href="study.html?s=' + prev.slug + '">&larr; ' + esc(prev.title) + "</a>" : "") + '</span><span style="text-align:right">' + (next ? '<a href="study.html?s=' + next.slug + '">' + esc(next.title) + " &rarr;</a>" : "") + '</span></div><p style="margin-top:2rem"><a class="back" href="studies.html">Return to the library</a></p></article></div>';
    reveal();
  }
  document.documentElement.classList.add("js");
  var io = "IntersectionObserver" in window ? new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add("in"); io.unobserve(e.target); } }); }, { threshold: 0.06 }) : null;
  function reveal() { document.querySelectorAll(".reveal:not(.in)").forEach(function (el) { io ? io.observe(el) : el.classList.add("in"); }); }
  window.addEventListener("pageshow", function () { document.body.classList.remove("leave"); });
  document.addEventListener("click", function (e) {
    var a = e.target.closest && e.target.closest("a");
    if (!a || a.target || a.origin !== location.origin || (a.hash && a.pathname === location.pathname) || e.metaKey || e.ctrlKey) return;
    e.preventDefault(); document.body.classList.add("leave"); setTimeout(function () { location.href = a.href; }, 240);
  });
})();
