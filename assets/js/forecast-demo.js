/* Live forecast on the home page: a real Monte Carlo run in the visitor's browser.
   A small example team (16 weeks of finished work, 48 items in scope, 27 done) is
   replayed 10,000 times, exactly the way the app does it: each simulated week
   picks one real past week at random. Drag the deadline (or use the slider) to
   read the odds of finishing by that date. No data leaves the page. */
(function () {
  "use strict";
  var root = document.getElementById("demo");
  if (!root) return;

  var WEEKLY = [0, 3, 1, 4, 0, 2, 1, 3, 0, 2, 4, 1, 0, 3, 2, 1]; // items finished per past week (sum 27)
  var SCOPE = [[0, 34], [4, 40], [9, 46], [14, 48]];              // total scope from week n on
  var DONE = WEEKLY.reduce(function (a, b) { return a + b; }, 0);
  var TOTAL = 48, LEFT = TOTAL - DONE, RUNS = 10000, HIST = WEEKLY.length;
  var DAY = 864e5, WEEK = 7 * DAY;

  var today = new Date(); today.setHours(12, 0, 0, 0);
  var start = new Date(today.getTime() - HIST * WEEK);
  var MON = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"];
  var fmt = function (d) { return d.getDate() + " " + MON[d.getMonth()]; };
  var fmtLong = function (d) { return d.getDate() + " " + MON[d.getMonth()] + " " + d.getFullYear(); };

  // The first run uses a fixed seed so every visitor opens on the same picture (deadline 14 weeks out, 72%).
  // "Run 10,000 again" uses Math.random, so the numbers wobble a little, as real Monte Carlo does.
  function seeded(a) { return function () { a |= 0; a = a + 0x6D2B79F5 | 0; var t = Math.imul(a ^ a >>> 15, 1 | a); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
  // The opening deadline is a fixed date, moved by hand on the site when it gets close.
  // If it is ever in the past or too near, the demo opens 14 weeks out instead.
  var OPENING_DEADLINE = new Date(2027, 2, 18, 12); // 18 Mar 2027
  var DEFAULT_DEADLINE = 14; // weeks from today
  var finishWeeks = [];
  function simulate(random) {
    random = random || Math.random;
    finishWeeks = new Array(RUNS);
    for (var r = 0; r < RUNS; r++) {
      var left = LEFT, w = 0;
      while (left > 0 && w < 78) { left -= WEEKLY[(random() * HIST) | 0]; w++; }
      finishWeeks[r] = w;
    }
    finishWeeks.sort(function (a, b) { return a - b; });
  }
  var pct = function (p) { return finishWeeks[Math.min(RUNS - 1, Math.floor(p * RUNS))]; };
  function oddsBy(weeks) { // share of runs finished within `weeks` weeks from today
    var lo = 0, hi = RUNS;
    while (lo < hi) { var m = (lo + hi) >> 1; if (finishWeeks[m] <= weeks) lo = m + 1; else hi = m; }
    return lo / RUNS;
  }

  var W = 760, H = 330, x0 = 40, x1 = 736, y0 = 290, y1 = 46;
  var svg = root.querySelector("svg"), slider = root.querySelector("input[type=range]");
  var outDate = root.querySelector("[data-out=date]"), outOdds = root.querySelector("[data-out=odds]");
  var outLabels = { p15: root.querySelector("[data-out=p15]"), p50: root.querySelector("[data-out=p50]"), p85: root.querySelector("[data-out=p85]") };
  var FROM = 0; // the chart starts at the first week of history
  var spanWeeks, deadline;
  var X = function (wk) { return x0 + (x1 - x0) * (wk - FROM) / (spanWeeks - FROM); };
  var Y = function (v) { return y0 - (y0 - y1) * v / 60; };
  var NS = "http://www.w3.org/2000/svg";
  function el(name, attrs, text) {
    var e = document.createElementNS(NS, name);
    for (var k in attrs) e.setAttribute(k, attrs[k]);
    if (text != null) e.textContent = text;
    return e;
  }

  function draw() {
    var p15 = pct(0.15), p50 = pct(0.5), p85 = pct(0.85);
    spanWeeks = HIST + p85 + 3;
    while (svg.lastChild) svg.removeChild(svg.lastChild);
    var g = el("g");
    [0, 20, 40, 60].forEach(function (v) {
      g.appendChild(el("line", { "class": "d-grid", x1: x0, x2: x1, y1: Y(v), y2: Y(v) }));
      g.appendChild(el("text", { "class": "d-axis", x: x0 - 8, y: Y(v) + 4, "text-anchor": "end" }, v));
    });
    // Month ticks on the 1st of each month; January carries the year.
    var end = new Date(start.getTime() + spanWeeks * WEEK);
    for (var m = new Date(start.getFullYear(), start.getMonth() + 1, 1, 12); m <= end; m = new Date(m.getFullYear(), m.getMonth() + 1, 1, 12)) {
      var mx = X((m - start) / WEEK);
      g.appendChild(el("line", { "class": "d-tick", x1: mx, x2: mx, y1: y0, y2: y0 + 5 }));
      g.appendChild(el("text", { "class": "d-axis", x: mx, y: y0 + 22, "text-anchor": "middle" }, MON[m.getMonth()] + (m.getMonth() === 0 ? " " + m.getFullYear() : "")));
    }
    var scope = "M" + X(FROM) + "," + Y(SCOPE[0][1]);
    for (var i = 1; i < SCOPE.length; i++) scope += " L" + X(SCOPE[i][0]) + "," + Y(SCOPE[i - 1][1]) + " L" + X(SCOPE[i][0]) + "," + Y(SCOPE[i][1]);
    scope += " L" + X(spanWeeks) + "," + Y(TOTAL);
    g.appendChild(el("path", { "class": "d-scope", d: scope }));
    var sum = 0, done = "M" + X(0) + "," + Y(0);
    WEEKLY.forEach(function (v, i) { sum += v; done += " L" + X(i + 1) + "," + Y(sum); });
    g.appendChild(el("path", { "class": "d-done", d: done }));
    var t = X(HIST), top = Y(TOTAL);
    g.appendChild(el("text", { "class": "d-note", x: X(SCOPE[SCOPE.length - 1][0]) - 6, y: top - 8, "text-anchor": "end" }, TOTAL + " in scope"));
    g.appendChild(el("text", { "class": "d-note", x: t + 8, y: Y(DONE) + 18 }, DONE + " done"));
    g.appendChild(el("path", { "class": "d-band", d: "M" + t + "," + Y(DONE) + " L" + X(HIST + p15) + "," + top + " L" + X(HIST + p85) + "," + top + " Z" }));
    g.appendChild(el("line", { "class": "d-p50", x1: t, y1: Y(DONE), x2: X(HIST + p50), y2: top }));
    g.appendChild(el("line", { "class": "d-today", x1: t, x2: t, y1: y1 - 10, y2: y0 }));
    g.appendChild(el("text", { "class": "d-note", x: t, y: y1 - 16, "text-anchor": "middle" }, "Today"));
    // The deadline goes under the labels, so its line never covers their text.
    var dl = el("g", { "class": "d-deadline" });
    dl.appendChild(el("line", { x1: 0, x2: 0, y1: y1 - 10, y2: y0 }));
    dl.appendChild(el("text", { "class": "d-dlabel", x: 0, y: y1 - 16, "text-anchor": "middle" }));
    dl.appendChild(el("rect", { x: -8, y: y0 - 24, width: 16, height: 24, rx: 4 }));
    g.appendChild(dl);
    // Early and Safe sit on one row and lean away from each other; Likely sits a row higher.
    var when = function (wk) { return fmt(new Date(today.getTime() + wk * WEEK)); };
    [[p15, "Early " + when(p15), "end", 6, 12], [p50, "Likely " + when(p50), "middle", 0, 32], [p85, "Safe " + when(p85), X(HIST + p85) > x1 - 90 ? "end" : "start", X(HIST + p85) > x1 - 90 ? 6 : -6, 12]].forEach(function (p) {
      g.appendChild(el("circle", { "class": "d-dot", cx: X(HIST + p[0]), cy: top, r: 4.5 }));
      g.appendChild(el("text", { "class": "d-plabel", x: X(HIST + p[0]) + p[3], y: top - p[4], "text-anchor": p[2] }, p[1]));
    });
    svg.appendChild(g);
    outLabels.p15.textContent = when(p15);
    outLabels.p50.textContent = when(p50);
    outLabels.p85.textContent = when(p85);
    slider.min = 1; slider.max = p85 + 3;
    if (deadline == null) {
      var w = (OPENING_DEADLINE - today) / WEEK;
      deadline = w >= 1 && w <= p85 + 3 ? w : DEFAULT_DEADLINE;
    }
    deadline = Math.max(1, Math.min(p85 + 3, deadline));
    slider.value = deadline;
    update();
  }

  function update() {
    var dl = svg.querySelector(".d-deadline");
    dl.setAttribute("transform", "translate(" + X(HIST + deadline) + ",0)");
    var d = new Date(today.getTime() + deadline * WEEK);
    var odds = Math.round(oddsBy(deadline) * 100);
    outDate.textContent = fmtLong(d);
    outOdds.textContent = odds + "%";
    var label = dl.querySelector(".d-dlabel"), x = X(HIST + deadline);
    label.textContent = "Deadline " + fmt(d) + " · " + odds + "%";
    label.setAttribute("text-anchor", x > x1 - 70 ? "end" : x < x0 + 70 ? "start" : "middle");
    slider.setAttribute("aria-valuetext", fmtLong(d) + ": " + odds + "% odds");
  }

  function weekFromPointer(evt) {
    var r = svg.getBoundingClientRect();
    var px = (evt.clientX - r.left) / r.width * W;
    return Math.round(FROM + (px - x0) / (x1 - x0) * (spanWeeks - FROM) - HIST);
  }
  var dragging = false;
  svg.addEventListener("pointerdown", function (e) { dragging = true; svg.setPointerCapture(e.pointerId); move(e); });
  svg.addEventListener("pointermove", function (e) { if (dragging) move(e); });
  svg.addEventListener("pointerup", function () { dragging = false; });
  function move(e) {
    var wk = Math.max(+slider.min, Math.min(+slider.max, weekFromPointer(e)));
    if (wk !== deadline) { deadline = wk; slider.value = wk; update(); }
  }
  slider.addEventListener("input", function () { deadline = +slider.value; update(); });
  root.querySelector("[data-action=rerun]").addEventListener("click", function () { simulate(); draw(); });

  simulate(seeded(2026));
  draw();
  root.classList.add("is-live");
})();
