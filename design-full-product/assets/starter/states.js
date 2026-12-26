/* Shows one state of a screen, chosen in the URL. Copy to design/states.js.
   ?state=EMP-1   show that state (default: DEF, or the first one)
   ?text=200      double the text size; needs font sizes in rem
   ?bare=1        hide the review bar, for screenshots and prototype walks
   Links marked data-future="ORD-04 Refund" don't navigate: that screen comes later. */
(function () {
  var query = new URLSearchParams(location.search);
  var states = Array.from(document.querySelectorAll("[data-state]"));
  if (query.get("text") === "200") document.documentElement.style.fontSize = "200%";
  if (!states.length) return;

  function find(name) {
    return states.find(function (el) { return el.dataset.state === name; });
  }
  var wanted = query.get("state");
  var current = (wanted && find(wanted)) || find("DEF") || states[0];
  states.forEach(function (el) { el.hidden = el !== current; });

  var note = document.createElement("span");
  note.setAttribute("role", "status");
  if (wanted && !find(wanted)) note.textContent = "No state called " + wanted;

  document.querySelectorAll("[data-future]").forEach(function (el) {
    el.style.outline = "1px dashed currentColor";
    el.addEventListener("click", function (event) {
      event.preventDefault();
      note.textContent = el.dataset.future + " is designed later.";
    });
  });

  if (query.get("bare") === "1") return;
  var bar = document.createElement("nav");
  bar.setAttribute("aria-label", "Design review");
  bar.style.cssText = "display:flex;flex-wrap:wrap;gap:12px;padding:8px 16px;" +
    "font:14px/1.5 system-ui;background:#1a1a1a;color:#fff";
  function link(text, href, on) {
    var a = document.createElement("a");
    a.textContent = text;
    a.href = href;
    a.style.color = "#fff";
    if (on) { a.setAttribute("aria-current", "page"); a.style.fontWeight = "700"; }
    bar.append(a);
  }
  link("All designs", "../../index.html");
  states.forEach(function (el) {
    link(el.dataset.state, "?state=" + encodeURIComponent(el.dataset.state), el === current);
  });
  bar.append(note);
  document.body.prepend(bar);
})();
