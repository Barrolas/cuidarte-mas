(function () {
  const root = document.documentElement;
  const slides = [...document.querySelectorAll(".slide")];
  const stage = document.querySelector(".stage");
  const bar = document.querySelector(".progress > span");
  const counter = document.querySelector("[data-counter]");
  const label = document.querySelector("[data-section-label]");
  const dotsWrap = document.querySelector("[data-dots]");
  const notes = document.querySelector(".speaker");
  const notesSay = document.querySelector("[data-note-say]");
  const notesBtn = document.querySelector("[data-notes-toggle]");
  const intro = document.querySelector(".intro");
  let index = 0;
  let leaving = false;
  const pad2 = (n) => String(n).padStart(2, "0");

  slides.forEach((s, i) => {
    const b = document.createElement("button");
    b.type = "button";
    b.setAttribute("aria-label", "Ir a la lámina " + (i + 1) + (s.dataset.section ? ", " + s.dataset.section : ""));
    b.addEventListener("click", (e) => {
      e.stopPropagation();
      go(i);
    });
    dotsWrap.append(b);
  });
  const dots = [...dotsWrap.children];

  function fit() {
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const fluid = vw < 860 || vw < vh * 1.05;
    root.classList.toggle("is-fluid", fluid);
    if (fluid) {
      root.style.removeProperty("--s");
      return;
    }
    const pad = Math.max(8, Math.min(28, Math.min(vw, vh) * 0.028));
    const s = Math.min((vw - pad * 2) / 1280, (vh - pad * 2) / 720);
    root.style.setProperty("--s", s.toFixed(4));
  }

  const reduceQ = matchMedia("(prefers-reduced-motion: reduce)");
  function countUp(sl) {
    sl.querySelectorAll("[data-count]").forEach((el) => {
      const to = +el.dataset.count;
      const from = +(el.dataset.from || 0);
      cancelAnimationFrame(el._raf);
      el.textContent = String(to);
      if (reduceQ.matches || root.classList.contains("is-intro")) return;
      el.textContent = String(from);
      const t0 = performance.now() + 180;
      const dur = 900;
      const step = (t) => {
        const p = Math.min(1, Math.max(0, (t - t0) / dur));
        const e = 1 - Math.pow(1 - p, 3);
        el.textContent = String(Math.round(from + (to - from) * e));
        if (p < 1) el._raf = requestAnimationFrame(step);
      };
      el._raf = requestAnimationFrame(step);
    });
  }

  function endIntro() {
    if (!root.classList.contains("is-intro")) return;
    root.classList.remove("is-intro");
    if (intro) {
      intro.classList.add("out");
      setTimeout(() => intro.remove(), 420);
    }
    countUp(slides[index]);
    ["keydown", "pointerdown", "touchstart"].forEach((t) => window.removeEventListener(t, skip, true));
  }
  function skip(e) {
    if (!root.classList.contains("is-intro")) return;
    e.stopPropagation();
    if (e.type === "keydown") e.preventDefault();
    endIntro();
  }
  if (root.classList.contains("is-intro")) {
    ["keydown", "pointerdown", "touchstart"].forEach((t) => window.addEventListener(t, skip, true));
    setTimeout(endIntro, 2400);
  } else if (intro) {
    intro.remove();
  }

  const clamp = (n) => Math.max(0, Math.min(slides.length - 1, n));
  function go(n) {
    const t = clamp(n);
    if (leaving || t === index) return;
    const cur = slides[index];
    cur.classList.remove("is-active");
    cur.classList.add("is-leaving");
    leaving = true;
    const reduce = reduceQ.matches;
    setTimeout(() => {
      cur.classList.remove("is-leaving");
      index = t;
      show();
      leaving = false;
    }, reduce ? 0 : 200);
  }
  function show() {
    slides.forEach((s, i) => {
      const on = i === index;
      s.classList.toggle("is-active", on);
      s.setAttribute("aria-hidden", on ? "false" : "true");
      dots[i].classList.toggle("is-on", on);
      dots[i].setAttribute("aria-current", on ? "true" : "false");
      if (on) s.scrollTop = 0;
    });
    const s = slides[index];
    root.classList.toggle("on-navy", s.classList.contains("navy"));
    bar.style.width = ((index + 1) / slides.length) * 100 + "%";
    counter.textContent = pad2(index + 1) + " / " + pad2(slides.length);
    label.innerHTML = "<b>" + pad2(index + 1) + "</b>" + (s.dataset.section || "") + (s.dataset.presenter ? " · " + s.dataset.presenter : "");
    notesSay.textContent = s.dataset.say || "";
    document.title = (s.dataset.section || "EP6") + " · EP6 · Cuidarte+";
    countUp(s);
    const hash = "#" + (index + 1);
    if (location.hash !== hash) history.replaceState(null, "", hash);
  }
  function toggleNotes() {
    notes.classList.toggle("is-on");
    notesBtn.classList.toggle("is-on", notes.classList.contains("is-on"));
    notesBtn.setAttribute("aria-pressed", notes.classList.contains("is-on") ? "true" : "false");
  }
  function toggleFull() {
    if (!document.fullscreenElement) root.requestFullscreen && root.requestFullscreen();
    else document.exitFullscreen();
  }

  document.querySelector("[data-prev]").addEventListener("click", (e) => {
    e.stopPropagation();
    go(index - 1);
  });
  document.querySelector("[data-next]").addEventListener("click", (e) => {
    e.stopPropagation();
    go(index + 1);
  });
  notesBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    toggleNotes();
  });
  document.querySelector("[data-full]").addEventListener("click", (e) => {
    e.stopPropagation();
    toggleFull();
  });
  document.addEventListener("click", (e) => {
    const jump = e.target.closest("[data-goto]");
    if (!jump) return;
    e.preventDefault();
    e.stopPropagation();
    go(+jump.dataset.goto);
  });
  document.addEventListener("keydown", (e) => {
    if (document.querySelector(".lb.is-on")) return;
    if (e.target.closest && e.target.closest("button") && (e.key === " " || e.key === "Enter")) return;
    if (["ArrowRight", "ArrowDown", "PageDown", " ", "Spacebar"].includes(e.key)) {
      e.preventDefault();
      go(index + 1);
    } else if (["ArrowLeft", "ArrowUp", "PageUp", "Backspace"].includes(e.key)) {
      e.preventDefault();
      go(index - 1);
    } else if (e.key === "Home") go(0);
    else if (e.key === "End") go(slides.length - 1);
    else if (e.key.toLowerCase() === "n") toggleNotes();
    else if (e.key.toLowerCase() === "f") toggleFull();
    else if (e.key === "Escape") {
      notes.classList.remove("is-on");
      notesBtn.classList.remove("is-on");
    }
  });

  let sx = 0;
  let sy = 0;
  stage.addEventListener("touchstart", (e) => {
    sx = e.changedTouches[0].clientX;
    sy = e.changedTouches[0].clientY;
  }, { passive: true });
  stage.addEventListener("touchend", (e) => {
    const dx = e.changedTouches[0].clientX - sx;
    const dy = e.changedTouches[0].clientY - sy;
    if (Math.abs(dx) > 56 && Math.abs(dx) > Math.abs(dy) * 1.25) go(index + (dx < 0 ? 1 : -1));
  }, { passive: true });

  window.addEventListener("hashchange", () => {
    const n = parseInt(location.hash.slice(1), 10);
    if (Number.isFinite(n)) go(n - 1);
  });
  window.addEventListener("resize", fit);
  if (window.visualViewport) window.visualViewport.addEventListener("resize", fit);
  fit();
  const h = parseInt(location.hash.slice(1), 10);
  index = Number.isFinite(h) ? clamp(h - 1) : 0;
  show();

  const lb = document.querySelector("[data-lb]");
  const img = lb.querySelector("img");
  const cap = lb.querySelector("p");
  const closeBtn = lb.querySelector("[data-lb-close]");
  let last = null;
  function openLb(t) {
    last = t;
    const pic = t.querySelector("img");
    img.src = pic.currentSrc || pic.src;
    img.alt = pic.alt;
    cap.textContent = t.dataset.cap || pic.alt;
    lb.classList.add("is-on");
    lb.setAttribute("aria-hidden", "false");
    closeBtn.focus({ preventScroll: true });
  }
  function closeLb() {
    if (!lb.classList.contains("is-on")) return;
    lb.classList.remove("is-on");
    lb.setAttribute("aria-hidden", "true");
    img.removeAttribute("src");
    if (last) last.focus({ preventScroll: true });
  }
  document.querySelectorAll(".shot[data-cap]").forEach((b) => {
    b.addEventListener("click", (e) => {
      e.preventDefault();
      e.stopPropagation();
      openLb(b);
    });
  });
  closeBtn.addEventListener("click", (e) => {
    e.stopPropagation();
    closeLb();
  });
  lb.addEventListener("click", (e) => {
    if (e.target === lb) closeLb();
  });
  window.addEventListener("keydown", (e) => {
    if (!lb.classList.contains("is-on")) return;
    e.stopPropagation();
    if (e.key === "Escape" || e.key === "Enter" || e.key === " ") {
      e.preventDefault();
      closeLb();
    } else if (e.key === "Tab") {
      e.preventDefault();
      closeBtn.focus();
    }
  }, true);
})();
