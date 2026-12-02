/* Silver Larch Law Group — site interactions (no dependencies) */
(() => {
  "use strict";
  document.documentElement.classList.remove("no-js");

  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => Array.from(r.querySelectorAll(s));
  const reduceMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const store = {
    get(k) { try { return JSON.parse(localStorage.getItem(k)); } catch { return null; } },
    set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch { /* storage unavailable */ } },
    del(k) { try { localStorage.removeItem(k); } catch { /* storage unavailable */ } },
  };

  /* ---------- Pacific time helpers (office is in Coeur d'Alene) ---------- */
  function pacificNow() {
    const parts = new Intl.DateTimeFormat("en-US", {
      timeZone: "America/Los_Angeles", weekday: "short", hour: "numeric", minute: "numeric", hour12: false,
    }).formatToParts(new Date());
    const get = (t) => parts.find((p) => p.type === t)?.value;
    const days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"];
    return { day: days.indexOf(get("weekday")), hour: Number(get("hour")) % 24, minute: Number(get("minute")) };
  }
  // Office hours: Mon–Fri 8:00–17:30, Sat 9:00–12:00 (sample)
  const HOURS = { 1: [8, 17.5], 2: [8, 17.5], 3: [8, 17.5], 4: [8, 17.5], 5: [8, 17.5], 6: [9, 12] };
  function officeOpen() {
    const { day, hour, minute } = pacificNow();
    const h = HOURS[day];
    const t = hour + minute / 60;
    return Boolean(h && t >= h[0] && t < h[1]);
  }

  /* ---------- Year ---------- */
  $$("[data-year]").forEach((el) => (el.textContent = new Date().getFullYear()));

  /* ---------- Header ---------- */
  const header = $("[data-header]");
  const fab = $(".fab");
  const onScroll = () => {
    const y = window.scrollY;
    header?.classList.toggle("is-solid", y > 40);
    fab?.classList.toggle("show", y > 500);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  /* ---------- Mobile nav ---------- */
  const toggle = $(".nav-toggle");
  const nav = $("#primary-nav");
  if (toggle && nav) {
    const setOpen = (open) => {
      toggle.setAttribute("aria-expanded", String(open));
      toggle.setAttribute("aria-label", open ? "Close menu" : "Open menu");
      nav.classList.toggle("open", open);
      document.body.classList.toggle("nav-open", open);
    };
    toggle.addEventListener("click", () => setOpen(toggle.getAttribute("aria-expanded") !== "true"));
    nav.addEventListener("click", (e) => { if (e.target.closest("a")) setOpen(false); });
    document.addEventListener("keydown", (e) => { if (e.key === "Escape") setOpen(false); });
  }

  /* ---------- Reveal on scroll ---------- */
  const reveals = $$(".reveal");
  if ("IntersectionObserver" in window && !reduceMotion) {
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { en.target.classList.add("in"); io.unobserve(en.target); } });
    }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
    reveals.forEach((el) => io.observe(el));
  } else {
    reveals.forEach((el) => el.classList.add("in"));
  }

  /* ---------- Counters ---------- */
  const counters = $$("[data-count]");
  if (counters.length) {
    const run = (el) => {
      const end = Number(el.dataset.count);
      const suffix = el.dataset.suffix || "";
      if (reduceMotion) { el.textContent = end + suffix; return; }
      const start = performance.now();
      const dur = 1600;
      const tick = (now) => {
        const p = Math.min(1, (now - start) / dur);
        const eased = 1 - Math.pow(1 - p, 3);
        el.textContent = Math.round(end * eased) + suffix;
        if (p < 1) requestAnimationFrame(tick);
      };
      requestAnimationFrame(tick);
    };
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => { if (en.isIntersecting) { run(en.target); io.unobserve(en.target); } });
    }, { threshold: 0.6 });
    counters.forEach((c) => io.observe(c));
  }

  /* ---------- Hero: time-of-day sky + parallax ---------- */
  const hero = $(".hero");
  if (hero) {
    const { hour } = pacificNow();
    const sky =
      hour >= 5 && hour < 8 ? "dawn" :
      hour >= 8 && hour < 17 ? "day" :
      hour >= 17 && hour < 20 ? "dusk" : "night";
    hero.dataset.sky = sky;
    const palettes = {
      dawn: ["#2b3f63", "#c9806a", "#f2c48d"],
      day: ["#1d5a78", "#5fa3bd", "#cfe6ea"],
      dusk: ["#1a2140", "#7a3f5c", "#e48a4f"],
      night: ["#050d18", "#0b2236", "#18405a"],
    };
    const [a, b, c] = palettes[sky];
    const setStop = (id, color) => { const s = document.getElementById(id); if (s) s.setAttribute("stop-color", color); };
    setStop("sky1", a); setStop("sky2", b); setStop("sky3", c);
    const stars = $(".stars", hero);
    const suns = $$(".sun", hero);
    const moon = $(".moon", hero);
    if (stars) stars.style.opacity = sky === "night" ? "1" : sky === "dusk" ? ".35" : "0";
    suns.forEach((el) => (el.style.opacity = sky === "night" ? "0" : "1"));
    if (moon) moon.style.opacity = sky === "night" ? "1" : "0";
    if (suns[1] && (sky === "dawn" || sky === "dusk")) suns[1].setAttribute("fill", "#f6b26b");

    const badge = $(".sky-badge");
    if (badge) {
      const open = officeOpen();
      badge.classList.toggle("closed", !open);
      const label = { dawn: "Sunrise", day: "Daylight", dusk: "Sunset", night: "Nightfall" }[sky];
      $(".sky-text", badge).textContent = `${label} on Lake Coeur d'Alene · Office ${open ? "open now" : "closed"}`;
    }

    const layers = $$("[data-depth]", hero);
    if (layers.length && !reduceMotion) {
      let ticking = false;
      const update = () => {
        const y = Math.min(window.scrollY, window.innerHeight);
        layers.forEach((l) => { l.style.transform = `translate3d(0, ${y * Number(l.dataset.depth)}px, 0)`; });
        ticking = false;
      };
      window.addEventListener("scroll", () => { if (!ticking) { requestAnimationFrame(update); ticking = true; } }, { passive: true });
    }
  }

  /* ---------- Typing rotator ---------- */
  const rot = $("[data-rotate]");
  if (rot) {
    const words = JSON.parse(rot.dataset.rotate);
    if (reduceMotion) { rot.textContent = words[0]; }
    else {
      let i = 0, j = 0, deleting = false;
      const step = () => {
        const w = words[i];
        rot.textContent = w.slice(0, j);
        if (!deleting && j < w.length) { j++; setTimeout(step, 70); }
        else if (!deleting) { deleting = true; setTimeout(step, 1900); }
        else if (j > 0) { j--; setTimeout(step, 35); }
        else { deleting = false; i = (i + 1) % words.length; setTimeout(step, 300); }
      };
      step();
    }
  }

  /* ---------- Case path finder ---------- */
  const finder = $("[data-finder]");
  if (finder) {
    const steps = $$(".finder-step", finder);
    const bars = $$(".finder-progress i", finder);
    const answers = {};
    const results = {
      injury: { tag: "Personal Injury", title: "Let's protect your claim before deadlines run.", body: "Idaho generally gives you two years to file most injury lawsuits, and evidence fades faster than that. We can review photos, records, and insurance letters at no cost.", href: "practice-areas.html#personal-injury" },
      property: { tag: "Real Estate & Waterfront", title: "Land, docks, and boundaries are our home turf.", body: "From shoreline encroachment permits to easements and title issues, North Idaho property has its own rules. Bring your plat map; we'll bring the coffee.", href: "practice-areas.html#real-estate" },
      family: { tag: "Family Law", title: "Steady guidance for a hard season.", body: "Idaho is a community property state, which shapes how assets are divided. We help you plan custody and finances with a clear head.", href: "practice-areas.html#family-law" },
      estate: { tag: "Estate Planning", title: "Make sure the cabin goes where you intend.", body: "Wills, trusts, and plans for the family property, written so the people you love avoid court as much as possible.", href: "practice-areas.html#estate-planning" },
      business: { tag: "Business & Contracts", title: "Build it right from the first handshake.", body: "Formation, contracts, and disputes for the contractors, outfitters, and shops that keep the Inland Northwest running.", href: "practice-areas.html#business" },
      criminal: { tag: "Criminal Defense", title: "You have rights. Use them, then call us.", body: "Don't explain yourself to investigators before talking to a lawyer. We handle DUI, misdemeanor, and felony matters in Kootenai County courts.", href: "practice-areas.html#criminal-defense" },
    };
    const urgencyNote = {
      now: "Because this is happening now, call us directly. A real person answers during office hours.",
      recent: "Since this happened recently, now is the best time to preserve evidence and notes.",
      planning: "Planning ahead is the smartest move. Most planning questions fit in one consultation.",
    };
    const show = (idx) => {
      steps.forEach((s, k) => s.classList.toggle("active", k === idx));
      bars.forEach((b, k) => b.classList.toggle("on", k <= idx));
      const focusable = steps[idx]?.querySelector("button, a");
      if (focusable && document.activeElement && finder.contains(document.activeElement)) focusable.focus({ preventScroll: true });
    };
    finder.addEventListener("click", (e) => {
      const btn = e.target.closest("[data-answer]");
      if (btn) {
        const step = btn.closest(".finder-step");
        const idx = steps.indexOf(step);
        answers[step.dataset.key] = btn.dataset.answer;
        if (idx === steps.length - 2) {
          const r = results[answers.topic] || results.injury;
          const out = $(".finder-result", finder);
          $(".tag", out).textContent = r.tag;
          $("h3", out).textContent = r.title;
          $(".r-body", out).textContent = r.body;
          $(".r-urgency", out).textContent = urgencyNote[answers.when] || "";
          $(".r-link", out).href = r.href;
          $(".r-contact", out).href = `contact.html?area=${encodeURIComponent(answers.topic || "")}`;
        }
        show(idx + 1);
      }
      if (e.target.closest("[data-restart]")) { show(0); }
    });
  }

  /* ---------- Testimonials ---------- */
  const quotes = $("[data-quotes]");
  if (quotes) {
    const items = $$(".quote", quotes);
    const nav = $(".quote-nav", quotes);
    let i = 0, timer;
    items.forEach((_, k) => {
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("aria-label", `Show testimonial ${k + 1}`);
      b.addEventListener("click", () => { go(k); restart(); });
      nav.appendChild(b);
    });
    const dots = $$("button", nav);
    const go = (k) => {
      i = (k + items.length) % items.length;
      items.forEach((q, n) => q.classList.toggle("active", n === i));
      dots.forEach((d, n) => d.setAttribute("aria-current", String(n === i)));
    };
    const restart = () => { clearInterval(timer); if (!reduceMotion) timer = setInterval(() => go(i + 1), 7000); };
    quotes.addEventListener("mouseenter", () => clearInterval(timer));
    quotes.addEventListener("mouseleave", restart);
    go(0); restart();
  }

  /* ---------- FAQ: one open at a time ---------- */
  $$(".faq").forEach((group) => {
    group.addEventListener("toggle", (e) => {
      if (e.target.open) $$("details", group).forEach((d) => { if (d !== e.target) d.open = false; });
    }, true);
  });

  /* ---------- Scrollspy sub-nav ---------- */
  const subnav = $(".subnav");
  if (subnav) {
    const links = $$("a", subnav);
    const map = new Map(links.map((a) => [a.getAttribute("href").slice(1), a]));
    const io = new IntersectionObserver((entries) => {
      entries.forEach((en) => {
        if (en.isIntersecting) {
          links.forEach((l) => l.classList.remove("active"));
          const a = map.get(en.target.id);
          if (a) { a.classList.add("active"); a.scrollIntoView({ block: "nearest", inline: "center", behavior: reduceMotion ? "auto" : "smooth" }); }
        }
      });
    }, { rootMargin: "-45% 0px -50% 0px" });
    map.forEach((_, id) => { const s = document.getElementById(id); if (s) io.observe(s); });
  }

  /* ---------- Insights filter ---------- */
  const filters = $("[data-filters]");
  if (filters) {
    const posts = $$("[data-cat]");
    filters.addEventListener("click", (e) => {
      const chip = e.target.closest(".chip");
      if (!chip) return;
      $$(".chip", filters).forEach((c) => c.setAttribute("aria-pressed", String(c === chip)));
      const cat = chip.dataset.filter;
      posts.forEach((p) => { p.hidden = cat !== "all" && !p.dataset.cat.split(" ").includes(cat); });
    });
  }

  /* ---------- Idaho deadline estimator ---------- */
  const calc = $("[data-calc]");
  if (calc) {
    const type = $("#claim-type", calc);
    const date = $("#incident-date", calc);
    const out = $(".calc-out", calc);
    // Periods per Idaho Code; for education only.
    const RULES = {
      injury: { days: null, years: 2, cite: "Idaho Code § 5-219", label: "Personal injury lawsuit" },
      property: { days: null, years: 3, cite: "Idaho Code § 5-218", label: "Property damage lawsuit" },
      written: { days: null, years: 5, cite: "Idaho Code § 5-216", label: "Written contract lawsuit" },
      oral: { days: null, years: 4, cite: "Idaho Code § 5-217", label: "Oral contract lawsuit" },
      government: { days: 180, years: null, cite: "Idaho Code §§ 6-905, 6-906", label: "Notice of tort claim to a government entity" },
    };
    const today = new Date(); today.setHours(0, 0, 0, 0);
    date.max = today.toISOString().slice(0, 10);
    const fmt = (d) => d.toLocaleDateString("en-US", { weekday: "short", month: "long", day: "numeric", year: "numeric" });
    const render = () => {
      const rule = RULES[type.value];
      if (!date.value || !rule) {
        out.innerHTML = `<span class="eyebrow">Your estimate</span><div class="big">Pick a date</div><div class="remaining">Choose the type of claim and the date it happened.</div>`;
        return;
      }
      const start = new Date(date.value + "T00:00:00");
      const end = new Date(start);
      if (rule.years) end.setFullYear(end.getFullYear() + rule.years);
      if (rule.days) end.setDate(end.getDate() + rule.days);
      const total = (end - start) / 864e5;
      const left = Math.round((end - today) / 864e5);
      const used = Math.min(100, Math.max(0, ((total - left) / total) * 100));
      const status = left < 0
        ? `<strong>This deadline may have passed ${Math.abs(left)} days ago.</strong> Exceptions sometimes apply, so talk to a lawyer before assuming it's too late.`
        : left <= 90
          ? `<strong>${left} days left.</strong> That's close. Please call us this week.`
          : `About <strong>${left} days</strong> remain (${Math.round(left / 30.4)} months).`;
      out.innerHTML = `
        <span class="eyebrow">${rule.label}</span>
        <div class="big">${fmt(end)}</div>
        <div class="remaining" aria-live="polite">${status}</div>
        <div class="meter" role="img" aria-label="${Math.round(used)}% of the period has passed"><i style="width:0"></i></div>
        <small>General rule under ${rule.cite}. Exceptions (minors, discovery rules, government entities, tolling) can shorten or extend this. Educational estimate only, not legal advice.</small>`;
      requestAnimationFrame(() => { const bar = $(".meter i", out); if (bar) bar.style.width = used + "%"; });
    };
    type.addEventListener("change", render);
    date.addEventListener("input", render);
    render();
  }

  /* ---------- Office hours table ---------- */
  const hoursTable = $(".hours");
  if (hoursTable) {
    const { day } = pacificNow();
    const row = $(`tr[data-day="${day}"]`, hoursTable);
    row?.classList.add("today");
    const status = $("[data-open-status]");
    if (status) status.textContent = officeOpen() ? "Open now" : "Closed now";
  }

  /* ---------- Multi-step consultation form ---------- */
  const form = $("[data-wizard]");
  if (form) {
    const steps = $$(".wstep", form);
    const bar = $(".wizard-bar i", form);
    const label = $("[data-step-label]", form);
    const back = $("[data-back]", form);
    const next = $("[data-next]", form);
    const submit = $("[data-submit]", form);
    const DRAFT = "slg-consult-draft";
    let cur = 0;

    // Pre-select area from ?area= (from the path finder)
    const areaParam = new URLSearchParams(location.search).get("area");

    const saveDraft = () => {
      const data = {};
      new FormData(form).forEach((v, k) => { if (k !== "_gotcha") data[k] = v; });
      store.set(DRAFT, data);
    };
    const loadDraft = () => {
      const data = store.get(DRAFT);
      if (data) Object.entries(data).forEach(([k, v]) => {
        const els = form.elements[k];
        if (!els) return;
        if (els instanceof RadioNodeList) { Array.from(els).forEach((r) => { if (r.type === "radio") r.checked = r.value === v; else r.value = v; }); }
        else if (els.type === "checkbox") els.checked = v === "on";
        else els.value = v;
      });
      if (areaParam) { const r = form.querySelector(`input[name="area"][value="${CSS.escape(areaParam)}"]`); if (r) r.checked = true; }
    };
    loadDraft();
    form.addEventListener("input", saveDraft);

    const setError = (field, msg) => {
      const wrap = field.closest(".field");
      if (!wrap) return;
      wrap.classList.toggle("invalid", Boolean(msg));
      const err = $(".err", wrap);
      if (err) err.textContent = msg || "";
      field.setAttribute("aria-invalid", msg ? "true" : "false");
    };
    const validate = (idx) => {
      let ok = true;
      $$("input, textarea, select", steps[idx]).forEach((f) => {
        if (f.name === "_gotcha") return;
        let msg = "";
        if (f.type === "radio") {
          const group = form.elements[f.name];
          if (f.required && !Array.from(group).some((r) => r.checked)) msg = "Please choose one.";
          const wrap = f.closest("fieldset");
          const err = wrap && $(".err", wrap);
          if (err) err.textContent = msg;
          if (msg) ok = false;
          return;
        }
        if (f.required && !f.value.trim()) msg = "This field is required.";
        else if (f.type === "email" && f.value && !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(f.value)) msg = "Please enter a valid email.";
        else if (f.type === "tel" && f.value && f.value.replace(/\D/g, "").length < 10) msg = "Please enter a 10-digit phone number.";
        else if (f.type === "checkbox" && f.required && !f.checked) msg = "Please confirm to continue.";
        setError(f, msg);
        if (msg) ok = false;
      });
      if (!ok) $(".invalid input, .invalid textarea, .invalid select", steps[idx])?.focus();
      return ok;
    };
    const show = (idx) => {
      cur = idx;
      steps.forEach((s, k) => s.classList.toggle("active", k === idx));
      bar.style.width = `${((idx + 1) / steps.length) * 100}%`;
      label.textContent = `Step ${idx + 1} of ${steps.length}`;
      back.hidden = idx === 0;
      next.hidden = idx === steps.length - 1;
      submit.hidden = idx !== steps.length - 1;
    };
    next.addEventListener("click", () => { if (validate(cur)) { show(cur + 1); $("h2, h3, legend", steps[cur])?.scrollIntoView({ block: "center", behavior: reduceMotion ? "auto" : "smooth" }); } });
    back.addEventListener("click", () => show(cur - 1));

    // Phone auto-format
    const tel = form.elements.phone;
    tel?.addEventListener("input", () => {
      const d = tel.value.replace(/\D/g, "").slice(0, 10);
      tel.value = d.length > 6 ? `(${d.slice(0, 3)}) ${d.slice(3, 6)}-${d.slice(6)}` : d.length > 3 ? `(${d.slice(0, 3)}) ${d.slice(3)}` : d;
    });

    form.addEventListener("submit", async (e) => {
      e.preventDefault();
      if (!validate(cur)) return;
      if (form.elements._gotcha?.value) return; // bot
      submit.disabled = true;
      submit.textContent = "Sending…";
      const endpoint = form.dataset.endpoint;
      try {
        if (endpoint) {
          const res = await fetch(endpoint, { method: "POST", body: new FormData(form), headers: { Accept: "application/json" } });
          if (!res.ok) throw new Error("Request failed");
        } else {
          await new Promise((r) => setTimeout(r, 900)); // demo mode: no backend configured
        }
        store.del(DRAFT);
        $(".wizard-body", form).hidden = true;
        const ok = $(".wizard-success", form);
        const name = (form.elements.name?.value || "").split(" ")[0];
        $("[data-name]", ok).textContent = name ? `, ${name}` : "";
        ok.classList.add("show");
        ok.focus();
      } catch {
        submit.disabled = false;
        submit.textContent = "Send securely";
        alert("Sorry, that didn't go through. Please call (208) 555-0142.");
      }
    });
    show(0);
  }

  /* ---------- Reading progress (articles) ---------- */
  const reading = $(".reading-bar");
  const article = $(".prose");
  if (reading && article) {
    const upd = () => {
      const r = article.getBoundingClientRect();
      const total = r.height - window.innerHeight;
      const p = Math.min(1, Math.max(0, -r.top / (total || 1)));
      reading.style.width = p * 100 + "%";
    };
    window.addEventListener("scroll", upd, { passive: true });
    upd();
  }
})();
