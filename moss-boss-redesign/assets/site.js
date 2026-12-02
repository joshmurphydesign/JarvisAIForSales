/* The Moss Boss — concept redesign interactions (no dependencies) */
(() => {
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const calm = matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* Mobile menu */
  const burger = $(".burger"), nav = $("#nav");
  if (burger && nav) {
    const set = (open) => { burger.setAttribute("aria-expanded", String(open)); nav.classList.toggle("open", open); document.body.style.overflow = open ? "hidden" : ""; };
    burger.addEventListener("click", () => set(burger.getAttribute("aria-expanded") !== "true"));
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) set(false); });
    addEventListener("keydown", (e) => { if (e.key === "Escape") set(false); });
  }

  /* Before / after sliders */
  $$(".ba").forEach((ba) => {
    const r = $("input", ba);
    if (!r) return;
    const set = () => ba.style.setProperty("--split", r.value + "%");
    r.addEventListener("input", set); set();
  });

  /* Office hours: Mon–Sat 8–5 Pacific */
  const now = (() => {
    const p = new Intl.DateTimeFormat("en-US", { timeZone: "America/Los_Angeles", weekday: "short", hour: "numeric", hour12: false }).formatToParts(new Date());
    const g = (t) => p.find((x) => x.type === t)?.value;
    return { day: ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"].indexOf(g("weekday")), hour: Number(g("hour")) % 24 };
  })();
  const open = now.day >= 1 && now.day <= 6 && now.hour >= 8 && now.hour < 17;
  $$("[data-status]").forEach((el) => { el.classList.toggle("open", open); el.textContent = open ? "Open now · we answer the phone" : "Closed now · leave a message or request a quote"; });
  $$(`.hours tr[data-day="${now.day}"]`).forEach((tr) => tr.classList.add("today"));

  /* Moss check */
  const mc = $("[data-mosscheck]");
  if (mc) {
    const boxes = $$("input", mc), bar = $(".gauge i", mc), v = $(".verdict", mc), t = $(".vtext", mc);
    const upd = () => {
      const score = boxes.reduce((a, b) => a + (b.checked ? Number(b.dataset.w) : 0), 0);
      const pct = Math.min(100, Math.max(4, score));
      bar.style.width = pct + "%";
      if (score === 0) { v.textContent = "Looking good so far"; t.textContent = "Tick anything you can see from the yard. We'll tell you how urgent it is."; }
      else if (score < 35) { v.textContent = "Keep an eye on it"; t.textContent = "Early signs. A seasonal treatment now is cheaper than shingle repair later."; }
      else if (score < 70) { v.textContent = "Time for a treatment"; t.textContent = "Moss is established. It holds moisture against your shingles, so it's worth removing this season."; }
      else { v.textContent = "Call us soon"; t.textContent = "Heavy growth can lift shingles and clog gutters. Send us a photo and we'll take a look."; }
    };
    mc.addEventListener("change", upd); upd();
  }

  /* Reviews carousel buttons */
  const rv = $("[data-reviews]");
  if (rv) {
    const track = $(".reviews", rv);
    const step = () => (track.firstElementChild?.getBoundingClientRect().width || 300) + 16;
    $("[data-prev]", rv).addEventListener("click", () => track.scrollBy({ left: -step(), behavior: calm ? "auto" : "smooth" }));
    $("[data-next]", rv).addEventListener("click", () => track.scrollBy({ left: step(), behavior: calm ? "auto" : "smooth" }));
    track.addEventListener("keydown", (e) => {
      if (e.key === "ArrowRight") { e.preventDefault(); track.scrollBy({ left: step() }); }
      if (e.key === "ArrowLeft") { e.preventDefault(); track.scrollBy({ left: -step() }); }
    });
  }

  /* Gallery filter */
  const gf = $("[data-filters]");
  if (gf) {
    gf.addEventListener("click", (e) => {
      const c = e.target.closest(".chip"); if (!c) return;
      $$(".chip", gf).forEach((x) => x.setAttribute("aria-pressed", String(x === c)));
      $$("[data-cat]").forEach((s) => { s.hidden = c.dataset.f !== "all" && s.dataset.cat !== c.dataset.f; });
    });
  }

  /* Quote builder */
  const q = $("[data-quote]");
  if (q) {
    const pre = new URLSearchParams(location.search).get("service");
    if (pre) { const box = q.querySelector(`input[name="services"][value="${CSS.escape(pre)}"]`); if (box) box.checked = true; }
    const out = $("[data-summary]");
    const files = $("#q-photos"), thumbs = $(".thumbs", q);
    const val = (n) => { const el = q.elements[n]; if (!el) return ""; if (el instanceof RadioNodeList) return Array.from(el).filter((x) => x.checked).map((x) => x.value).join(", "); return el.value.trim(); };
    const picked = () => $$('input[name="services"]:checked', q).map((x) => x.value);
    const render = () => {
      const s = picked();
      $("[data-s-services]", out).textContent = s.length ? s.join(", ") : "Nothing yet";
      $("[data-s-home]", out).textContent = [val("stories"), val("roof")].filter(Boolean).join(" · ") || "—";
      $("[data-s-where]", out).textContent = val("city") || "—";
      $("[data-s-photos]", out).textContent = files.files.length ? `${files.files.length} attached` : "None yet";
    };
    files.addEventListener("change", () => {
      thumbs.innerHTML = "";
      Array.from(files.files).slice(0, 6).forEach((f) => {
        if (!f.type.startsWith("image/")) return;
        const img = document.createElement("img");
        img.alt = "Photo preview: " + f.name;
        img.src = URL.createObjectURL(f);
        thumbs.append(img);
      });
      render();
    });
    q.addEventListener("input", render); q.addEventListener("change", render); render();
    const tel = q.elements.phone;
    tel.addEventListener("input", () => {
      const d = tel.value.replace(/\D/g, "").slice(0, 10);
      tel.value = d.length > 6 ? `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}` : d.length > 3 ? `(${d.slice(0, 3)}) ${d.slice(3)}` : d;
    });
    q.addEventListener("submit", (e) => {
      e.preventDefault();
      const err = $("[data-err]", q);
      if (!picked().length) { err.textContent = "Pick at least one service in step 1."; $('input[name="services"]', q).focus(); return; }
      if (!val("name")) { err.textContent = "Add your name so we know who to ask for."; q.elements.name.focus(); return; }
      if (tel.value.replace(/\D/g, "").length < 10) { err.textContent = "Enter a 10-digit phone number."; tel.focus(); return; }
      if (val("email") && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(val("email"))) { err.textContent = "Check the email address, or leave it blank."; q.elements.email.focus(); return; }
      err.textContent = "";
      $("[data-fields]", q).hidden = true;
      const ok = $("[data-thanks]", q); ok.hidden = false; ok.focus();
    });
  }

  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));
})();
