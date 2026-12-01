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
    if (document.querySelector(".lb.is-on") || document.querySelector(".eg.is-on")) return;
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

  /* Galerías por punto (láminas 7 y 8 · Nicolás) */
  const EG = {
    "inc-01": {
      title: "INC-01 · bcrypt en el login",
      items: [
        {
          src: "assets/evidencias/inc01-login-api.png",
          label: "1 · Retest API de login",
          desc: "El seed medico inicia sesión con HTTP 200 y un intento inválido responde 401. El compare usa bcrypt, no texto plano."
        },
        {
          src: "assets/evidencias/inc01-hashes-db.png",
          label: "2 · Hashes en la base",
          desc: "admin, medico y paciente quedan con prefijo $2b$10$ y largo 60: contraseñas almacenadas con bcrypt costo 10."
        },
        {
          src: "assets/evidencias/auth01-step03-assert-login.png",
          label: "3 · UI sigue en login",
          desc: "AUTH-01: tras credenciales inválidas la UI permanece en /login."
        },
        {
          src: "assets/evidencias/auth01-step04-mensaje.png",
          label: "4 · Mensaje de rechazo",
          desc: "AUTH-01: se muestra el mensaje de credenciales inválidas, alineado al HTTP 401 de la API."
        },
        {
          src: "assets/evidencias/auth02-step03-home.png",
          label: "5 · Home médico",
          desc: "AUTH-02: con clave correcta el médico entra al home."
        },
        {
          src: "assets/evidencias/auth02-step04-rol.png",
          label: "6 · Rol Médico",
          desc: "AUTH-02: la interfaz afirma el rol Médico. Camino feliz del mismo INC-01."
        }
      ]
    },
    "inc-02": {
      title: "INC-02 · JWT sin valor por defecto",
      items: [
        {
          src: "assets/evidencias/inc02-jwt-module.png",
          label: "jwt.js fail-fast",
          desc: "getJwtSecret() lee process.env.JWT_SECRET y lanza error si falta. No hay valor por defecto en código."
        },
        {
          src: "assets/evidencias/inc02-jwt-grep.png",
          label: "Grep sin fallback",
          desc: "Búsqueda de JWT_SECRET || en BACKEND/src: sin hardcode. El secreto solo viene del entorno; .env ya no está en el repo (PR #14)."
        },
        {
          src: "assets/evidencias/inc02-ui-jwt-sesion.png",
          label: "UI · JWT presente tras login",
          desc: "En la plataforma, con sesión iniciada, localStorage.token está PRESENTE (JWT acotado + claims). El secreto de entorno firma ese token."
        }
      ]
    },
    "inc-03": {
      title: "INC-03 · logout con denylist",
      items: [
        {
          src: "assets/evidencias/inc03-logout-api.png",
          label: "Retest API (revocación)",
          desc: "Con token activo GET /examenes → 200; tras POST /logout, el mismo Bearer responde 401. El JWT quedó revocado en denylist."
        },
        {
          src: "assets/evidencias/inc03-ui-jwt-sesion.png",
          label: "UI · JWT presente",
          desc: "Antes del logout: localStorage.token PRESENTE (JWT acotado). Hay sesión que luego se revoca."
        },
        {
          src: "assets/evidencias/inc03-ui-jwt-logout.png",
          label: "UI · JWT ausente + /login",
          desc: "Tras logout: token AUSENTE en el navegador y pantalla de login. Complementa el 401 de la API."
        }
      ]
    },
    "inc-07": {
      title: "INC-07 · protección de /roles",
      items: [
        {
          src: "assets/evidencias/inc07-roles-api.png",
          label: "1 · Matriz API 401/403/200",
          desc: "Sin token: 401. Médico: 403. Administrador: 200. La ruta exige JWT y rol admin."
        },
        {
          src: "assets/evidencias/rbac01-step03-usuarios.png",
          label: "2 · Médico intenta usuarios",
          desc: "RBAC-01: el médico navega hacia usuarios/admin y no obtiene el panel."
        },
        {
          src: "assets/evidencias/rbac01-medico-bloqueado.png",
          label: "3 · Médico bloqueado",
          desc: "Resultado del escenario: sin acceso al panel de administración."
        },
        {
          src: "assets/evidencias/rbac02-step03-usuarios.png",
          label: "4 · Admin abre usuarios",
          desc: "RBAC-02: el administrador sí entra a la vista de usuarios."
        },
        {
          src: "assets/evidencias/rbac02-step04-lista.png",
          label: "5 · Lista del seed",
          desc: "Se listan los usuarios del seed. Contrasta con el 403 del médico en API y UI."
        }
      ]
    },
    "inc-13": {
      title: "INC-13 · descarga auditada",
      items: [
        {
          src: "assets/evidencias/inc13-download-http.png",
          label: "Descarga autenticada",
          desc: "GET /documentos/{id} con Bearer médico responde 200 (PDF). Sin token responde 401: la descarga exige sesión."
        },
        {
          src: "assets/evidencias/inc13-auditoria-evento.png",
          label: "Evento en auditoría",
          desc: "Tras la descarga, GET /auditoria (admin) muestra DOCUMENTOS_DESCARGAR con el nombre del archivo y su ID. Ya no es silenciosa."
        },
        {
          src: "assets/evidencias/inc13-download-audit.png",
          label: "Resumen del retest",
          desc: "Retest 30-11-2026: descarga OK + evento DOCUMENTOS_DESCARGAR registrado (evidencia en Evidencias/INC-13/)."
        }
      ]
    },
    "inc-14": {
      title: "INC-14 · auditoría solo admin",
      items: [
        {
          src: "assets/evidencias/inc14-medico-denegado.png",
          label: "Médico denegado",
          desc: "POST /auditoria con Bearer médico responde 403. Sin token responde 401. El médico no puede inventar eventos."
        },
        {
          src: "assets/evidencias/inc14-admin-escribe.png",
          label: "Admin sí escribe",
          desc: "El mismo POST con Bearer admin responde 201 y crea el registro en auditoría. Contrasta el permiso positivo."
        },
        {
          src: "assets/evidencias/inc14-audit-rbac.png",
          label: "Resumen del retest",
          desc: "Retest 30-11-2026: médico 403 / admin 201. Evidencia en Evidencias/INC-14/."
        }
      ]
    },
    "sc-run": {
      title: "Corrida Selenium final · 9da03b4",
      items: [
        {
          src: "assets/evidencias/auth02-login-medico.png",
          label: "Muestra de la suite (AUTH-02)",
          desc: "Retest del 30-11-2026, 13:12–13:15: 17/17 en 2 min 24 s sobre el commit 9da03b4, con Docker local."
        },
        {
          src: "assets/evidencias/auth05-humo-roles.png",
          label: "Humo post-mitigación",
          desc: "AUTH-05 valida login por rol después de las mitigaciones. Forma parte del 100 % de éxito de la corrida."
        },
        {
          src: "assets/evidencias/pac03-registrar.png",
          label: "Flujo de pacientes",
          desc: "PAC-03 registra un paciente sintético en la UI. Evidencia de que la suite cubre más allá del login."
        }
      ]
    },
    "sc-auth": {
      title: "Autenticación · AUTH-01 a 03",
      items: [
        {
          src: "assets/evidencias/auth01-step04-mensaje.png",
          label: "AUTH-01 · rechazo",
          desc: "Credenciales inválidas: mensaje de error y se permanece en login."
        },
        {
          src: "assets/evidencias/auth02-step03-home.png",
          label: "AUTH-02 · home médico",
          desc: "Login correcto: entra al home."
        },
        {
          src: "assets/evidencias/auth02-step04-rol.png",
          label: "AUTH-02 · rol Médico",
          desc: "La UI afirma el rol Médico."
        },
        {
          src: "assets/evidencias/auth03-step02-login.png",
          label: "AUTH-03 · con sesión",
          desc: "Antes del logout hay sesión médica activa."
        },
        {
          src: "assets/evidencias/auth03-step03-logout.png",
          label: "AUTH-03 · cerrar sesión",
          desc: "Se dispara el logout desde la UI."
        },
        {
          src: "assets/evidencias/auth03-step04-login-assert.png",
          label: "AUTH-03 · vuelve a login",
          desc: "Tras logout la interfaz queda en /login. Cierra el bloque 3/3."
        }
      ]
    },
    "sc-humo": {
      title: "Humo por rol · AUTH-05",
      items: [
        {
          src: "assets/evidencias/auth05-medico.png",
          label: "Médico",
          desc: "Tras el login, la UI afirma el rol Médico. Smoke post-mitigación para el perfil clínico."
        },
        {
          src: "assets/evidencias/auth05-admin.png",
          label: "Administrador",
          desc: "El seed admin entra y la interfaz reconoce el rol Admin."
        },
        {
          src: "assets/evidencias/auth05-paciente.png",
          label: "Paciente",
          desc: "El paciente autentica y queda con su rol. Completa el 3/3 de humo por rol."
        }
      ]
    },
    "sc-exa": {
      title: "Exámenes · EXA-01, 02 y 04",
      items: [
        {
          src: "assets/evidencias/exa01-step03-listado.png",
          label: "EXA-01 · listado",
          desc: "Navegación a exámenes y listado visible."
        },
        {
          src: "assets/evidencias/exa01-step06-form.png",
          label: "EXA-01 · formulario",
          desc: "Apertura del formulario de edición del primer examen."
        },
        {
          src: "assets/evidencias/exa02-step06-guardar.png",
          label: "EXA-02 · guardar",
          desc: "Se guardan observaciones editadas."
        },
        {
          src: "assets/evidencias/exa02-step07-assert.png",
          label: "EXA-02 · confirmación",
          desc: "Assert de guardado exitoso."
        },
        {
          src: "assets/evidencias/exa04-step06-listar.png",
          label: "EXA-04 · listar",
          desc: "Listado previo a eliminar."
        },
        {
          src: "assets/evidencias/exa04-step08-confirmar.png",
          label: "EXA-04 · confirmar borrado",
          desc: "Diálogo de confirmación al eliminar el examen."
        }
      ]
    },
    "sc-pac": {
      title: "Pacientes · PAC-01 a 03",
      items: [
        {
          src: "assets/evidencias/pac01-step04-tabla.png",
          label: "PAC-01 · tabla",
          desc: "La tabla de pacientes carga con datos del seed."
        },
        {
          src: "assets/evidencias/pac02-step04-editar.png",
          label: "PAC-02 · editar",
          desc: "Se abre el formulario del primer paciente."
        },
        {
          src: "assets/evidencias/pac02-step05-form.png",
          label: "PAC-02 · formulario",
          desc: "Formulario de edición visible."
        },
        {
          src: "assets/evidencias/pac02-step06-volver.png",
          label: "PAC-02 · volver",
          desc: "Regreso al listado sin romper la navegación."
        },
        {
          src: "assets/evidencias/pac03-step04-tab.png",
          label: "PAC-03 · tab registrar",
          desc: "Pestaña de alta de paciente."
        },
        {
          src: "assets/evidencias/pac03-step07-creado.png",
          label: "PAC-03 · creado",
          desc: "Paciente sintético creado y visible en el flujo."
        }
      ]
    },
    "sc-rbac": {
      title: "Roles · RBAC-01 a 03",
      items: [
        {
          src: "assets/evidencias/rbac01-step03-usuarios.png",
          label: "RBAC-01 · intento médico",
          desc: "El médico intenta ir a usuarios/admin."
        },
        {
          src: "assets/evidencias/rbac01-medico-bloqueado.png",
          label: "RBAC-01 · bloqueado",
          desc: "No obtiene el panel de administración."
        },
        {
          src: "assets/evidencias/rbac02-step03-usuarios.png",
          label: "RBAC-02 · admin entra",
          desc: "El administrador abre usuarios."
        },
        {
          src: "assets/evidencias/rbac02-step04-lista.png",
          label: "RBAC-02 · lista seed",
          desc: "Lista de usuarios del seed visible."
        },
        {
          src: "assets/evidencias/rbac03-step03-nav.png",
          label: "RBAC-03 · nav paciente",
          desc: "El paciente ve su navegación sin menú de administración."
        }
      ]
    },
    "sc-reg": {
      title: "Registro y resultados · REG-01 / RES-01",
      items: [
        {
          src: "assets/evidencias/reg01-step02-registro.png",
          label: "REG-01 · pantalla registro",
          desc: "Formulario de registro de paciente."
        },
        {
          src: "assets/evidencias/reg01-step04-ok.png",
          label: "REG-01 · registro OK",
          desc: "Alta de cuenta confirmada."
        },
        {
          src: "assets/evidencias/reg01-step05-login.png",
          label: "REG-01 · login posterior",
          desc: "Inicio de sesión con la cuenta recién creada."
        },
        {
          src: "assets/evidencias/reg01-step06-home.png",
          label: "REG-01 · home",
          desc: "Entra al home tras registrarse."
        },
        {
          src: "assets/evidencias/reg01-step07-rol.png",
          label: "REG-01 · rol Paciente",
          desc: "La UI afirma el rol Paciente."
        },
        {
          src: "assets/evidencias/res01-step03-vista.png",
          label: "RES-01 · mis resultados",
          desc: "Vista Mis resultados del paciente. Cierra el bloque 2/2."
        }
      ]
    }
  };

  const egModal = document.querySelector("[data-eg-modal]");
  const egTitle = egModal.querySelector("[data-eg-title]");
  const egCount = egModal.querySelector("[data-eg-count]");
  const egImg = egModal.querySelector("[data-eg-img]");
  const egLabel = egModal.querySelector("[data-eg-label]");
  const egDesc = egModal.querySelector("[data-eg-desc]");
  const egThumbs = egModal.querySelector("[data-eg-thumbs]");
  const egPrev = egModal.querySelector("[data-eg-prev]");
  const egNext = egModal.querySelector("[data-eg-next]");
  const egClose = egModal.querySelector("[data-eg-close]");
  let egKey = null;
  let egIndex = 0;
  let egLast = null;

  function egItems() {
    return (EG[egKey] && EG[egKey].items) || [];
  }

  function renderEg() {
    const pack = EG[egKey];
    const items = egItems();
    if (!pack || !items.length) return;
    const item = items[egIndex];
    egTitle.textContent = pack.title;
    egCount.textContent = egIndex + 1 + " / " + items.length;
    egImg.src = item.src;
    egImg.alt = item.label;
    egLabel.textContent = item.label;
    egDesc.textContent = item.desc;
    egPrev.disabled = items.length < 2;
    egNext.disabled = items.length < 2;
    egThumbs.querySelectorAll("button").forEach((b, i) => {
      b.classList.toggle("is-on", i === egIndex);
      b.setAttribute("aria-selected", i === egIndex ? "true" : "false");
    });
  }

  function buildThumbs() {
    egThumbs.innerHTML = "";
    egItems().forEach((item, i) => {
      const b = document.createElement("button");
      b.type = "button";
      b.setAttribute("role", "tab");
      b.setAttribute("aria-label", item.label);
      b.innerHTML = '<img src="' + item.src + '" alt=""><span class="eg-thumb-label">' + item.label + "</span>";
      b.addEventListener("click", (e) => {
        e.stopPropagation();
        egIndex = i;
        renderEg();
      });
      egThumbs.append(b);
    });
  }

  function openEg(key, trigger) {
    if (!EG[key] || !EG[key].items.length) return;
    egKey = key;
    egIndex = 0;
    egLast = trigger || null;
    buildThumbs();
    renderEg();
    egModal.classList.add("is-on");
    egModal.setAttribute("aria-hidden", "false");
    egClose.focus({ preventScroll: true });
  }

  function closeEg() {
    if (!egModal.classList.contains("is-on")) return;
    egModal.classList.remove("is-on");
    egModal.setAttribute("aria-hidden", "true");
    egImg.removeAttribute("src");
    egKey = null;
    if (egLast) egLast.focus({ preventScroll: true });
  }

  function stepEg(dir) {
    const items = egItems();
    if (items.length < 2) return;
    egIndex = (egIndex + dir + items.length) % items.length;
    renderEg();
  }

  document.addEventListener("click", (e) => {
    const openBtn = e.target.closest("[data-eg]");
    if (!openBtn || openBtn.closest(".eg") || !EG[openBtn.dataset.eg]) return;
    e.preventDefault();
    e.stopPropagation();
    openEg(openBtn.dataset.eg, openBtn);
  });

  document.addEventListener("keydown", (e) => {
    if (egModal.classList.contains("is-on")) return;
    const host = e.target.closest("[data-eg]");
    if (!host || !EG[host.dataset.eg]) return;
    if (e.key !== "Enter" && e.key !== " ") return;
    e.preventDefault();
    openEg(host.dataset.eg, host);
  });

  egPrev.addEventListener("click", (e) => {
    e.stopPropagation();
    stepEg(-1);
  });
  egNext.addEventListener("click", (e) => {
    e.stopPropagation();
    stepEg(1);
  });
  egClose.addEventListener("click", (e) => {
    e.stopPropagation();
    closeEg();
  });
  egModal.addEventListener("click", (e) => {
    if (e.target === egModal) closeEg();
  });
  window.addEventListener("keydown", (e) => {
    if (!egModal.classList.contains("is-on")) return;
    e.stopPropagation();
    if (e.key === "Escape") {
      e.preventDefault();
      closeEg();
    } else if (e.key === "ArrowLeft") {
      e.preventDefault();
      stepEg(-1);
    } else if (e.key === "ArrowRight") {
      e.preventDefault();
      stepEg(1);
    }
  }, true);
})();
