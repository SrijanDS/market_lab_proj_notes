/* Small horizontal bar charts, drawn as SVG from data in the page.
   Usage: <div class="viz" data-chart='{"rows":[...],"rule":{...}}'></div>
   Each row: { "label": "GMP 15–25%", "value": 16.8, "tip": "48 IPOs, 88% opened higher" }
   Optional rule: { "before": 3, "label": "Rule: GMP 15% or more" } draws a line above row 3. */
(function () {
  var NS = "http://www.w3.org/2000/svg";

  function node(tag, attrs, text) {
    var e = document.createElementNS(NS, tag);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }

  function fmt(v) { return (v > 0 ? "+" : v < 0 ? "−" : "") + Math.abs(v).toFixed(1) + "%"; }

  function draw(el, spec) {
    var rows = spec.rows, W = Math.max(280, el.clientWidth);
    var labelW = W < 420 ? 78 : 120, valueW = 56, rowH = 34, barH = 18, top = 6;
    var ruleGap = spec.rule ? 34 : 0;
    var H = top + rows.length * rowH + ruleGap + 4;
    var min = Math.min(0, Math.min.apply(null, rows.map(function (r) { return r.value; })));
    var max = Math.max(0, Math.max.apply(null, rows.map(function (r) { return r.value; })));
    var plotX = labelW, plotW = W - labelW - valueW;
    var x = function (v) { return plotX + (v - min) / (max - min || 1) * plotW; };

    var svg = node("svg", { viewBox: "0 0 " + W + " " + H, width: "100%", role: "img", "aria-label": spec.title || "Bar chart" });
    var zero = x(0);

    rows.forEach(function (r, i) {
      var y = top + i * rowH + (spec.rule && i >= spec.rule.before ? ruleGap : 0);
      var g = node("g", { class: "viz-row", tabindex: "0" });
      var detail = r.label + ": median " + fmt(r.value) + (r.tip ? ". " + r.tip + "." : ".");
      g.appendChild(node("title", {}, detail));
      g.setAttribute("data-detail", detail);
      g.appendChild(node("rect", { x: 0, y: y, width: W, height: rowH, class: "viz-hit" }));
      g.appendChild(node("text", { x: labelW - 10, y: y + rowH / 2, class: "viz-label", "text-anchor": "end", "dominant-baseline": "middle" }, r.label));
      var x0 = Math.min(zero, x(r.value)), w = Math.max(2, Math.abs(x(r.value) - zero));
      g.appendChild(node("rect", { x: x0, y: y + (rowH - barH) / 2, width: w, height: barH, rx: 4, class: r.value < 0 ? "viz-bar neg" : "viz-bar pos" }));
      // Value sits to the right of the bar, or of the zero line for a negative bar, so it never hits the label.
      var vx = Math.max(zero, x0 + w) + 6;
      g.appendChild(node("text", { x: vx, y: y + rowH / 2, class: "viz-value", "text-anchor": "start", "dominant-baseline": "middle" }, fmt(r.value)));
      svg.appendChild(g);
    });

    // zero line
    svg.insertBefore(node("line", { x1: zero, x2: zero, y1: top - 2, y2: H - 2, class: "viz-zero" }), svg.firstChild);

    if (spec.rule) {
      var ry = top + spec.rule.before * rowH + 6;
      svg.appendChild(node("line", { x1: 0, x2: W, y1: ry, y2: ry, class: "viz-rule" }));
      var lbl = node("text", { x: W, y: ry + 17, class: "viz-rule-label", "text-anchor": "end" }, spec.rule.label);
      svg.appendChild(lbl);
    }

    el.innerHTML = "";
    el.appendChild(svg);
    // A detail line under the chart, so tapping a bar works on phones too.
    var out = document.createElement("p");
    out.className = "viz-detail"; out.setAttribute("aria-live", "polite");
    out.textContent = "Tap or hover a bar to see its details.";
    el.appendChild(out);
    svg.querySelectorAll(".viz-row").forEach(function (g) {
      function show() {
        svg.querySelectorAll(".viz-row.on").forEach(function (o) { o.classList.remove("on"); });
        g.classList.add("on"); out.textContent = g.getAttribute("data-detail");
      }
      g.addEventListener("click", show); g.addEventListener("mouseenter", show); g.addEventListener("focus", show);
    });
  }

  function init() {
    var els = document.querySelectorAll(".viz[data-chart]");
    var specs = [];
    els.forEach(function (el) {
      try { specs.push([el, JSON.parse(el.getAttribute("data-chart"))]); } catch (e) { el.textContent = "Chart data couldn't be read."; }
    });
    function all() { specs.forEach(function (s) { draw(s[0], s[1]); }); }
    all();
    var t; window.addEventListener("resize", function () { clearTimeout(t); t = setTimeout(all, 120); });
  }

  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
