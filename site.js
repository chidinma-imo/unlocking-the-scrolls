// Optional extra: search and filter on the study library. The site works fully without this file.
(function () {
  var lib = document.getElementById("library"), tools = document.getElementById("tools");
  if (!lib || !tools) return;
  tools.hidden = false;
  var q = document.getElementById("q"), st = document.getElementById("st");
  function go() {
    var t = q.value.toLowerCase(), s = st ? st.value : "";
    [].forEach.call(lib.children, function (r) { r.style.display = ((!s || r.dataset.s === s) && r.dataset.t.indexOf(t) > -1) ? "" : "none"; });
  }
  q.oninput = go; if (st) st.onchange = go;
})();
