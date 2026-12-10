/* Fargo Meridian static site: the small bits of behaviour the original Base44 app had
   (menus, sidebars, sliders, photo viewers, gallery, contact form). No tracking, no outside calls. */
(function () {
  "use strict";
  var NS = "http://www.w3.org/2000/svg";
  function icon(name, cls, paths) {
    return '<svg xmlns="' + NS + '" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" class="lucide lucide-' + name + " " + cls + '">' + paths + "</svg>";
  }
  var X = '<path d="M18 6 6 18"></path><path d="m6 6 12 12"></path>';
  var LEFT = '<path d="m15 18-6-6 6-6"></path>';
  var RIGHT = '<path d="m9 18 6-6-6-6"></path>';
  var DOWN = '<path d="m6 9 6 6 6-6"></path>';
  var MENU = '<line x1="4" x2="20" y1="12" y2="12"></line><line x1="4" x2="20" y1="6" y2="6"></line><line x1="4" x2="20" y1="18" y2="18"></line>';
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]; }); }
  function json(id) { var el = document.getElementById(id); return el ? JSON.parse(el.textContent) : null; }
  function swap(el, add, remove) { remove.split(" ").forEach(function (c) { c && el.classList.remove(c); }); add.split(" ").forEach(function (c) { c && el.classList.add(c); }); }

  /* Header: About Us / Products menus and the mobile menu */
  document.querySelectorAll("[data-dd-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var panel = btn.nextElementSibling, open = panel.hidden;
      panel.hidden = !open;
      var svg = btn.querySelector("svg");
      if (svg) svg.classList.toggle("rotate-180", open);
    });
  });
  var burger = document.querySelector("[data-menu-toggle]"), mnav = document.querySelector("[data-mobile-nav]");
  if (burger && mnav) {
    burger.addEventListener("click", function () {
      mnav.hidden = !mnav.hidden;
      burger.innerHTML = mnav.hidden ? icon("menu", "w-6 h-6", MENU) : icon("x", "w-6 h-6", X);
    });
    mnav.querySelectorAll("a").forEach(function (a) { a.addEventListener("click", function () { mnav.hidden = true; }); });
  }

  /* Full Product Categories sidebar: arrows and names open that category's page */
  document.querySelectorAll("[data-href]").forEach(function (el) {
    el.addEventListener("click", function (e) { e.stopPropagation(); location.href = el.getAttribute("data-href"); });
  });
  /* Short Product Categories sidebar: arrows open and close a branch in place */
  document.querySelectorAll("[data-ut-toggle]").forEach(function (btn) {
    btn.addEventListener("click", function () {
      var kids = btn.parentElement.nextElementSibling;
      if (!kids) return;
      kids.hidden = !kids.hidden;
      btn.innerHTML = kids.hidden ? icon("chevron-right", "w-4 h-4", RIGHT) : icon("chevron-down", "w-4 h-4", DOWN);
    });
  });

  /* Home: picture slider, a new picture every 5 seconds */
  var slider = document.querySelector("[data-slider]");
  if (slider) {
    var slides = slider.querySelectorAll("[data-slide]"), dots = slider.querySelectorAll("[data-dot]"), cur = 0;
    var show = function (i) {
      cur = i;
      slides.forEach(function (s, k) { s.style.opacity = k === i ? "1" : "0"; });
      dots.forEach(function (d, k) { if (k === i) swap(d, "bg-white scale-110", "bg-white/50"); else swap(d, "bg-white/50", "bg-white scale-110"); });
    };
    dots.forEach(function (d, k) { d.addEventListener("click", function () { show(k); }); });
    show(0);
    setInterval(function () { show((cur + 1) % slides.length); }, 5000);
  }

  /* Global Networks: key ports slider, a new port every 3 seconds */
  var ports = json("ports-data");
  if (ports) {
    var list = Array.prototype.filter.call(document.querySelectorAll("main button"), function (b) { return b.classList.contains("text-xs") && b.classList.contains("text-left"); });
    var stage = document.querySelector("main .relative.h-80"), pdots = stage ? stage.parentElement.querySelectorAll(":scope > div:last-child > button") : [];
    var pi = 0, timer = null;
    var pshow = function (i) {
      pi = i;
      var p = ports[i], img = stage.querySelector("img");
      img.src = p.image; img.alt = p.name;
      stage.querySelector("h3").textContent = p.name;
      stage.querySelector("p").textContent = p.country;
      list.forEach(function (b, k) { if (k === i) swap(b, "bg-[#E8712B] text-white font-bold", "hover:bg-orange-50 text-gray-700"); else swap(b, "hover:bg-orange-50 text-gray-700", "bg-[#E8712B] text-white font-bold"); });
      pdots.forEach(function (d, k) { if (k === i) swap(d, "bg-[#E8712B] w-8", "bg-gray-300 w-2"); else swap(d, "bg-gray-300 w-2", "bg-[#E8712B] w-8"); });
      clearInterval(timer);
      timer = setInterval(function () { pshow((pi + 1) % ports.length); }, 3000);
    };
    list.forEach(function (b, k) { b.addEventListener("click", function () { pshow(k); }); });
    pdots.forEach(function (d, k) { d.addEventListener("click", function () { pshow(k); }); });
    if (stage) pshow(0);
  }

  /* Full-screen photo viewer (product pages and the gallery) */
  function viewer(items, start, caption, thumbs, bg) {
    var i = start, box = document.createElement("div");
    box.className = "fixed inset-0 " + bg + " z-50 flex items-center justify-center p-4";
    function close() { box.remove(); document.removeEventListener("keydown", key); }
    function key(e) { if (e.key === "Escape") close(); }
    function draw() {
      var it = items[i];
      box.innerHTML =
        '<button class="absolute top-4 right-4 text-white hover:text-gray-300 transition-colors' + (bg === "bg-black/95" ? " z-10" : "") + '" data-close>' + icon("x", "w-8 h-8", X) + "</button>" +
        '<button class="absolute left-4 text-white hover:text-gray-300 transition-colors' + (bg === "bg-black/95" ? " z-10" : "") + '" data-prev>' + icon("chevron-left", "w-12 h-12", LEFT) + "</button>" +
        '<button class="absolute right-4 text-white hover:text-gray-300 transition-colors' + (bg === "bg-black/95" ? " z-10" : "") + '" data-next>' + icon("chevron-right", "w-12 h-12", RIGHT) + "</button>" +
        '<div class="max-w-5xl w-full"><img src="' + esc(it.src) + '" alt="' + esc(it.alt) + '" class="w-full h-auto max-h-[80vh] object-contain rounded-lg">' +
        '<div class="text-center mt-4 text-white"><p class="text-lg font-medium">' + esc(it.alt) + '</p><p class="text-sm text-gray-300 mt-1">' + esc(caption(i)) + "</p></div>" +
        '<div class="flex gap-2 mt-6 overflow-x-auto pb-2 justify-center">' +
        thumbs(i).map(function (k) {
          return '<button data-go="' + k + '" class="shrink-0 w-20 h-20 rounded-md overflow-hidden border-2 transition-all ' + (k === i ? "border-[#E8712B] scale-110" : "border-transparent opacity-50 hover:opacity-100") + '"><img src="' + esc(items[k].src) + '" alt="' + esc(items[k].alt) + '" class="w-full h-full object-cover"></button>';
        }).join("") + "</div></div>";
    }
    box.addEventListener("click", function (e) {
      if (e.target === box) return close();
      var b = e.target.closest("button");
      if (!b) return;
      if (b.hasAttribute("data-close")) return close();
      if (b.hasAttribute("data-prev")) i = i === 0 ? items.length - 1 : i - 1;
      else if (b.hasAttribute("data-next")) i = i === items.length - 1 ? 0 : i + 1;
      else if (b.hasAttribute("data-go")) i = +b.getAttribute("data-go");
      draw();
    });
    document.addEventListener("keydown", key);
    draw();
    document.body.appendChild(box);
  }
  var lb = json("lb-data");
  if (lb) {
    document.querySelectorAll("img[data-lb]").forEach(function (img) {
      var open = function () {
        viewer(lb, +img.getAttribute("data-lb"),
          function (i) { return "Image " + (i + 1) + " of " + lb.length + " (ID: " + lb[i].id + ")"; },
          function () { return lb.map(function (_, k) { return k; }); }, "bg-black/90");
      };
      if (img.closest("[data-lb-wrap]")) img.closest("[data-lb-wrap]").addEventListener("click", function (e) { if (e.target === img) open(); });
      else img.addEventListener("click", open);
    });
  }

  /* Image Gallery: categories, search, viewer */
  var gal = json("gallery-data");
  if (gal) {
    var main = document.querySelector("main");
    var search = main.querySelector('input[type="text"]');
    var cats = main.querySelector(".mb-8.flex.flex-wrap");
    var grid = main.querySelector(".grid");
    var cat = "All", q = "", broken = {};
    var found = document.createElement("div");
    found.className = "mb-4 text-center text-gray-600";
    var clear = document.createElement("button");
    clear.className = "absolute right-3 top-1/2 -translate-y-1/2 text-gray-400 hover:text-gray-600";
    clear.innerHTML = icon("x", "w-4 h-4", X);
    clear.addEventListener("click", function () { search.value = ""; q = ""; render(); });
    function shown() {
      return gal.filter(function (g) { return cat === "All" || g.category === cat; })
        .filter(function (g) { return !broken[g.id]; })
        .filter(function (g) { return q === "" || g.alt.toLowerCase().indexOf(q.toLowerCase()) >= 0 || g.id.toLowerCase().indexOf(q.toLowerCase()) >= 0; });
    }
    function render() {
      var names = ["All"].concat(gal.map(function (g) { return g.category; }).filter(function (c, k, a) { return a.indexOf(c) === k; })).sort();
      cats.innerHTML = names.map(function (c) {
        var n = c === "All" ? gal.length : gal.filter(function (g) { return g.category === c; }).length;
        return '<button data-cat="' + esc(c) + '" class="px-4 py-2 rounded-lg text-sm font-medium transition-all ' + (cat === c ? "bg-[#E8712B] text-white shadow-lg" : "bg-white text-gray-700 hover:bg-orange-50 border border-gray-200") + '">' + esc(c) + " (" + n + ")</button>";
      }).join("");
      var list = shown();
      if (q) { found.textContent = "Found " + list.length + " image" + (list.length !== 1 ? "s" : ""); grid.parentElement.insertBefore(found, grid); search.parentElement.appendChild(clear); }
      else { found.remove(); clear.remove(); }
      grid.innerHTML = list.map(function (g, k) {
        return '<div data-k="' + k + '" class="relative group overflow-hidden rounded-lg shadow-md hover:shadow-xl transition-all cursor-pointer"><img src="' + esc(g.src) + '" alt="' + esc(g.alt) + '" data-id="' + esc(g.id) + '" class="w-full h-48 object-cover group-hover:scale-110 transition-transform duration-300"></div>';
      }).join("");
      grid.querySelectorAll("img").forEach(function (im) { im.addEventListener("error", function () { broken[im.getAttribute("data-id")] = true; render(); }); });
    }
    cats.addEventListener("click", function (e) { var b = e.target.closest("button"); if (b) { cat = b.getAttribute("data-cat"); render(); } });
    search.addEventListener("input", function () { q = search.value; render(); });
    grid.addEventListener("click", function (e) {
      var d = e.target.closest("[data-k]");
      if (!d) return;
      var list = shown();
      viewer(list, +d.getAttribute("data-k"),
        function (i) { return "Image " + (i + 1) + " of " + list.length + " | Category: " + list[i].category; },
        function (i) { var a = [], s = Math.max(0, i - 5), t = Math.min(list.length, i + 6); for (var k = s; k < t; k++) a.push(k); return a; },
        "bg-black/95");
    });
    /* "Manage Images" owner box: the live site checked a password written into its public code and
       only hid pictures until the page reloaded. This copy keeps the box but does not carry that password. */
    var manage = Array.prototype.find.call(main.querySelectorAll("button"), function (b) { return b.textContent.trim() === "Manage Images"; });
    if (manage) manage.addEventListener("click", function () {
      var m = document.createElement("div");
      m.className = "fixed inset-0 bg-black/70 z-50 flex items-center justify-center p-4";
      m.innerHTML = '<div class="bg-white rounded-lg p-6 max-w-md w-full"><h3 class="text-xl font-bold text-gray-900 mb-4">Enter Owner Password</h3><p class="text-gray-600 mb-4">Enter password to manage images.</p><input type="password" placeholder="Enter password" class="w-full px-4 py-2 border border-gray-300 rounded-lg mb-4 focus:outline-none focus:ring-2 focus:ring-red-500"><div class="flex gap-3 justify-end"><button data-cancel class="px-4 py-2 bg-gray-200 text-gray-700 rounded-lg hover:bg-gray-300">Cancel</button><button data-submit class="px-4 py-2 bg-[#E8712B] text-white rounded-lg hover:bg-[#d66325]">Submit</button></div></div>';
      var input = m.querySelector("input");
      var submit = function () { alert("Incorrect password"); input.value = ""; };
      m.querySelector("[data-cancel]").addEventListener("click", function () { m.remove(); });
      m.querySelector("[data-submit]").addEventListener("click", submit);
      input.addEventListener("keypress", function (e) { if (e.key === "Enter") submit(); });
      document.body.appendChild(m);
      input.focus();
    });
    render();
  }

  /* Contact form: as on the live site, it shows a thank-you note and clears the fields (nothing is sent) */
  var form = document.querySelector("form[data-contact]");
  if (form) form.addEventListener("submit", function (e) {
    e.preventDefault();
    alert("Thank you for your message! We will get back to you shortly.");
    form.reset();
  });
})();
