/* letters.js — Unlocking The Scrolls
   Clicking a main-nav item opens a sealed letter. The seal breaks, the flap opens,
   the letter unfolds, and a button leads on to the full page.

   HOW TO USE: put this one line before </body> on any page that has the main nav:
     <script src="letters.js" defer></script>

   If JavaScript fails or is off, the nav links simply go to their pages as normal.
   Ctrl/Cmd-click still opens the page directly.

   EDIT THE LETTERS BELOW: the words are placeholders in the site's voice. Change them freely. */
(function () {
  "use strict";

  var LETTERS = {
    "studies.html": {
      title: "Scripture Studies",
      text: "Passage by passage, one verse at a time. Words looked up in the concordance, verses read around, references followed from one place to the next. Come and see what has turned up.",
      go: "Open the studies"
    },
    "apologetics.html": {
      title: "Apologetics",
      text: "Questions of interpretation and defence. Why do we read it this way, and what does the text itself say? Come and see what has been looked into so far.",
      go: "Open Apologetics"
    },
    "theology.html": {
      title: "Theology",
      text: "Doctrine, searched out in Scripture. Angelology lives here too, along with whatever else is being examined.",
      go: "Open Theology"
    },
    "characters.html": {
      title: "Characters",
      text: "People of Scripture, studied closely. This scroll is still being written, and the first study will appear here when it is ready.",
      go: null
    },
    "about.html": {
      title: "About",
      text: "Why Unlocking The Scrolls exists, and how it began. Come and read the story.",
      go: "Read the story"
    }
  };

  var SIGN = "Keep searching.";
  var LABEL = "A letter from the scrolls";

  var GRAIN = 'url("data:image/svg+xml,%3Csvg xmlns=\'http://www.w3.org/2000/svg\' width=\'240\' height=\'240\'%3E%3Cfilter id=\'n\'%3E%3CfeTurbulence type=\'fractalNoise\' baseFrequency=\'.8\' numOctaves=\'3\' stitchTiles=\'stitch\'/%3E%3CfeColorMatrix values=\'0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 .4 0\'/%3E%3C/filter%3E%3Crect width=\'100%25\' height=\'100%25\' filter=\'url(%23n)\'/%3E%3C/svg%3E")';

  var CSS = [
    ".lt-ov{position:fixed;inset:0;z-index:1000;display:flex;align-items:center;justify-content:center;padding:1rem;background:rgba(5,3,2,.9);opacity:0;visibility:hidden;transition:opacity .35s,visibility 0s .35s;font-family:'Cormorant Garamond',Georgia,serif}",
    ".lt-ov.show{opacity:1;visibility:visible;transition:opacity .35s}",
    ".lt-stage{display:grid;width:min(92vw,540px);justify-items:center;align-items:center}",
    ".lt-stage>*{grid-area:1/1}",

    /* envelope */
    ".lt-env{position:relative;display:block;width:min(86vw,440px);height:clamp(190px,48vw,250px);padding:0;border:0;background:none;cursor:pointer;perspective:900px;transform:translateY(40px) rotate(-1.5deg);opacity:0;transition:transform .5s cubic-bezier(.3,.1,.2,1),opacity .4s;font:inherit}",
    ".lt-ov.s-in .lt-env{transform:none;opacity:1}",
    ".lt-env:focus-visible{outline:2px solid #e3d3a8;outline-offset:8px}",
    ".lt-back{position:absolute;inset:0;border-radius:3px;background:" + GRAIN + ",#bfa972;box-shadow:0 26px 34px rgba(0,0,0,.7)}",
    ".lt-paper{position:absolute;left:6%;right:6%;top:8%;bottom:8%;z-index:1;border-radius:2px;background:" + GRAIN + ",#e8dab0;transition:transform .45s cubic-bezier(.3,.1,.2,1)}",
    ".lt-ov.s-rise .lt-paper{transform:translateY(-30%)}",
    ".lt-front{position:absolute;inset:0;z-index:2;border-radius:3px;background:" + GRAIN + ",#d3bf88;clip-path:polygon(0 38%,50% 64%,100% 38%,100% 100%,0 100%);box-shadow:inset 0 -18px 24px -16px rgba(60,35,10,.5)}",
    ".lt-flap{position:absolute;left:0;right:0;top:0;height:64%;z-index:3;transform-origin:50% 0;background:" + GRAIN + ",#c6b27a;clip-path:polygon(0 0,100% 0,50% 100%);transition:transform .55s cubic-bezier(.3,.1,.2,1)}",
    ".lt-ov.s-open .lt-flap{transform:rotateX(180deg);z-index:0}",
    ".lt-seal{position:absolute;left:50%;top:64%;z-index:4;width:56px;height:56px;margin:-28px 0 0 -28px;border-radius:50%;display:grid;place-items:center;background:radial-gradient(circle at 36% 30%,#9a3a3a,#5a2020 62%,#2c0d0d);box-shadow:0 5px 9px rgba(0,0,0,.6),inset 0 0 0 2px rgba(239,224,178,.35);transition:transform .35s,opacity .35s}",
    ".lt-ov.s-break .lt-seal{transform:scale(1.3) rotate(10deg);opacity:0}",

    /* the letter */
    ".lt-card{position:relative;box-sizing:border-box;width:min(92vw,520px);max-height:86vh;overflow:auto;padding:2.2rem 2rem 1.6rem;text-align:center;color:#2a1c12;background:linear-gradient(0deg,transparent 32.6%,rgba(90,60,20,.14) 33%,transparent 33.5%,transparent 65.6%,rgba(90,60,20,.14) 66%,transparent 66.5%)," + GRAIN + ",#e3d3a8;box-shadow:0 22px 40px rgba(0,0,0,.65);opacity:0;visibility:hidden;transform-origin:50% 0;transform:perspective(900px) rotateX(-55deg) scaleY(.2);transition:transform .6s cubic-bezier(.3,.1,.2,1),opacity .4s,visibility 0s .6s}",
    ".lt-ov.s-letter .lt-card{opacity:1;visibility:visible;transform:none;transition:transform .6s cubic-bezier(.3,.1,.2,1),opacity .4s}",
    ".lt-ov.s-letter .lt-env{opacity:0;transform:translateY(40px);pointer-events:none;visibility:hidden;transition:opacity .35s,transform .5s,visibility 0s .5s}",
    ".lt-to{margin:0;font-family:'Space Mono',ui-monospace,monospace;font-size:.66rem;letter-spacing:.24em;text-transform:uppercase;color:#6b4a22}",
    ".lt-card h2{margin:.5rem 0 .3rem;font-weight:500;font-size:clamp(1.9rem,6vw,2.5rem);letter-spacing:.05em;text-transform:uppercase;line-height:1.1}",
    ".lt-gem{display:block;width:8px;height:8px;margin:.8rem auto;background:#5a2020;transform:rotate(45deg)}",
    ".lt-body{margin:0 auto;max-width:28em;font-style:italic;font-size:1.3rem;line-height:1.55}",
    ".lt-sign{margin:1.2rem 0 0;font-size:1.15rem;color:#5a2020}",
    ".lt-act{display:flex;flex-wrap:wrap;gap:.7rem;justify-content:center;margin-top:1.6rem}",
    ".lt-go,.lt-x{min-height:44px;display:inline-flex;align-items:center;padding:.55rem 1.1rem;font-family:'Space Mono',ui-monospace,monospace;font-size:.68rem;letter-spacing:.18em;text-transform:uppercase;cursor:pointer;text-decoration:none}",
    ".lt-go{background:#5a2020;color:#efe0b2;border:1px solid #5a2020}",
    ".lt-x{background:none;color:#2a1c12;border:1px solid #6b4a22}",
    ".lt-go:hover,.lt-go:focus-visible{background:#2a1c12;border-color:#2a1c12}",
    ".lt-x:hover,.lt-x:focus-visible{background:#2a1c12;color:#efe0b2}",
    ".lt-go:focus-visible,.lt-x:focus-visible{outline:2px solid #5a2020;outline-offset:3px}",
    ".lt-ov.rm *{transition:none!important}",
    "@media(max-width:480px){.lt-card{padding:1.8rem 1.3rem 1.3rem}.lt-body{font-size:1.2rem}}"
  ].join("\n");

  var SEAL_SVG = '<svg viewBox="0 0 40 40" width="30" height="30" fill="none" stroke="#efe0b2" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 12h22M9 28h22"/><circle cx="9" cy="20" r="8"/><circle cx="31" cy="20" r="8"/><path d="M9 20h22"/></svg>';

  var reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var ov = null, lastFocus = null, timers = [], prevOverflow = "";

  function later(fn, ms) { timers.push(setTimeout(fn, ms)); }
  function clearTimers() { timers.forEach(clearTimeout); timers = []; }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }

  function keyOf(a) {
    var p = (a.pathname || "").split("/").pop();
    return p === "" ? "index.html" : p;
  }

  function addStyles() {
    if (document.getElementById("lt-styles")) return;
    var s = document.createElement("style");
    s.id = "lt-styles";
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  function toLetter() {
    if (!ov || ov.classList.contains("s-letter")) return;
    clearTimers();
    ov.classList.add("s-break", "s-open", "s-rise", "s-letter");
    var target = ov.querySelector(".lt-go") || ov.querySelector(".lt-x");
    later(function () { if (target) target.focus({ preventScroll: true }); }, reduce ? 0 : 80);
  }

  function close() {
    if (!ov) return;
    clearTimers();
    var node = ov;
    ov = null;
    node.classList.remove("show", "s-in");
    document.documentElement.style.overflow = prevOverflow;
    setTimeout(function () { if (node.parentNode) node.parentNode.removeChild(node); }, reduce ? 0 : 400);
    if (lastFocus && lastFocus.focus) lastFocus.focus();
  }

  function show(key, trigger) {
    if (ov) close();
    var data = LETTERS[key];
    lastFocus = trigger;
    addStyles();

    ov = el("div", "lt-ov" + (reduce ? " rm" : ""));
    ov.setAttribute("role", "dialog");
    ov.setAttribute("aria-modal", "true");
    ov.setAttribute("aria-label", "Letter: " + data.title);

    var stage = el("div", "lt-stage");

    var env = el("button", "lt-env");
    env.type = "button";
    env.setAttribute("aria-label", "Open the letter");
    env.appendChild(el("span", "lt-back"));
    env.appendChild(el("span", "lt-paper"));
    env.appendChild(el("span", "lt-front"));
    env.appendChild(el("span", "lt-flap"));
    var seal = el("span", "lt-seal");
    seal.innerHTML = SEAL_SVG;
    env.appendChild(seal);
    env.addEventListener("click", toLetter);

    var card = el("div", "lt-card");
    card.appendChild(el("p", "lt-to", LABEL));
    card.appendChild(el("h2", null, data.title));
    card.appendChild(el("span", "lt-gem"));
    card.appendChild(el("p", "lt-body", data.text));
    card.appendChild(el("p", "lt-sign", SIGN));
    var act = el("div", "lt-act");
    if (data.go) {
      var go = el("a", "lt-go", data.go);
      go.href = trigger.getAttribute("href");
      act.appendChild(go);
    }
    var x = el("button", "lt-x", "Close");
    x.type = "button";
    x.addEventListener("click", close);
    act.appendChild(x);
    card.appendChild(act);

    stage.appendChild(env);
    stage.appendChild(card);
    ov.appendChild(stage);
    ov.addEventListener("click", function (e) { if (e.target === ov) close(); });

    document.body.appendChild(ov);
    prevOverflow = document.documentElement.style.overflow;
    document.documentElement.style.overflow = "hidden";

    void ov.offsetWidth;
    ov.classList.add("show");
    requestAnimationFrame(function () { if (ov) ov.classList.add("s-in"); });

    if (reduce) {
      toLetter();
    } else {
      env.focus({ preventScroll: true });
      later(function () { ov && ov.classList.add("s-break"); }, 450);
      later(function () { ov && ov.classList.add("s-open"); }, 600);
      later(function () { ov && ov.classList.add("s-rise"); }, 1050);
      later(toLetter, 1400);
    }
  }

  function focusables() {
    if (!ov) return [];
    return [].filter.call(ov.querySelectorAll("a[href],button"), function (n) {
      return getComputedStyle(n).visibility !== "hidden" && getComputedStyle(n).display !== "none";
    });
  }

  document.addEventListener("keydown", function (e) {
    if (!ov) return;
    if (e.key === "Escape") { e.preventDefault(); close(); return; }
    if (e.key === "Tab") {
      var f = focusables();
      if (!f.length) { e.preventDefault(); return; }
      var first = f[0], last = f[f.length - 1], cur = document.activeElement;
      if (e.shiftKey && (cur === first || !ov.contains(cur))) { e.preventDefault(); last.focus(); }
      else if (!e.shiftKey && (cur === last || !ov.contains(cur))) { e.preventDefault(); first.focus(); }
    }
  });

  document.addEventListener("click", function (e) {
    if (e.defaultPrevented || e.button !== 0 || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    var a = e.target.closest ? e.target.closest("header.site nav.main a, .bar a") : null;
    if (!a || a.target === "_blank") return;
    var key = keyOf(a);
    if (!LETTERS[key]) return;
    e.preventDefault();
    show(key, a);
  });

  /* Add "Characters" to the header nav if it isn't there yet */
  function addCharacters() {
    var nav = document.querySelector("header.site nav.main");
    if (!nav || nav.querySelector('a[href$="characters.html"]')) return;
    var link = document.createElement("a");
    link.href = "characters.html";
    link.textContent = "Characters";
    var about = nav.querySelector('a[href$="about.html"]');
    if (about) nav.insertBefore(link, about); else nav.appendChild(link);
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", addCharacters);
  else addCharacters();
})();
