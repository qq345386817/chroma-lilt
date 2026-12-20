(() => {
  "use strict";

  const DATA = window.CHROMALILT_DATA || { artworks: [], moods: [] };
  const ARTWORKS = DATA.artworks || [];
  const MOODS = DATA.moods || [];
  const reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  const darkQuery = window.matchMedia("(prefers-color-scheme: dark)");

  const byId = (id) => ARTWORKS.find((a) => a.id === id) || ARTWORKS[0];
  const moodById = (id) => MOODS.find((m) => m.id === id) || MOODS[0];

  function rgba(rgb, alpha) {
    const a = Math.max(0, Math.min(1, alpha));
    return `rgba(${rgb[0]}, ${rgb[1]}, ${rgb[2]}, ${a.toFixed(3)})`;
  }

  function isDark() {
    return darkQuery.matches;
  }

  /* --------------------------------------------------------------------------
     1. Morphing Floating Pill Header & Mobile Drawer
     -------------------------------------------------------------------------- */
  const header = document.querySelector(".cl-header");
  const menuBtn = document.querySelector(".cl-menu-btn");

  if (header) {
    const updateScrolled = () => {
      header.dataset.scrolled = window.scrollY > 24 ? "true" : "false";
    };
    updateScrolled();
    window.addEventListener("scroll", updateScrolled, { passive: true });

    if (menuBtn) {
      menuBtn.addEventListener("click", () => {
        const open = header.dataset.open === "true";
        header.dataset.open = open ? "false" : "true";
        menuBtn.setAttribute("aria-expanded", String(!open));
      });
      header.querySelectorAll(".cl-mobile-drawer a").forEach((link) => {
        link.addEventListener("click", () => {
          header.dataset.open = "false";
          menuBtn.setAttribute("aria-expanded", "false");
        });
      });
    }
  }

  /* --------------------------------------------------------------------------
     2. Scroll-Coupled Duo Progress (--duo-p: 0 -> 1)
     -------------------------------------------------------------------------- */
  const duo = document.querySelector(".cl-duo");
  if (duo && !reducedMotion) {
    let rafDuo = 0;
    const syncDuo = () => {
      rafDuo = 0;
      if (window.innerWidth < 960) {
        duo.style.setProperty("--duo-p", "0");
        return;
      }
      const rect = duo.getBoundingClientRect();
      const travel = Math.max(1, rect.height - window.innerHeight);
      const progress = Math.max(0, Math.min(1, -rect.top / travel));
      duo.style.setProperty("--duo-p", progress.toFixed(4));
    };
    const onScrollDuo = () => {
      if (!rafDuo) rafDuo = requestAnimationFrame(syncDuo);
    };
    syncDuo();
    window.addEventListener("scroll", onScrollDuo, { passive: true });
    window.addEventListener("resize", onScrollDuo, { passive: true });
  }

  /* --------------------------------------------------------------------------
     3. IntersectionObserver + Scroll-Fallback Reveals
     -------------------------------------------------------------------------- */
  const revealNodes = Array.from(document.querySelectorAll("[data-reveal]"));
  if (revealNodes.length) {
    if (reducedMotion || !("IntersectionObserver" in window)) {
      revealNodes.forEach((el) => el.classList.add("is-visible"));
    } else {
      document.documentElement.classList.add("cl-anim-ready");
      const revealInView = () => {
        const vh = window.innerHeight || 900;
        revealNodes.forEach((el) => {
          if (el.classList.contains("is-visible")) return;
          const r = el.getBoundingClientRect();
          if (r.top < vh * 0.96) {
            el.classList.add("is-visible");
          }
        });
      };
      const io = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              entry.target.classList.add("is-visible");
              io.unobserve(entry.target);
            }
          });
        },
        { threshold: 0.01, rootMargin: "0px 0px 40px 0px" }
      );
      revealNodes.forEach((el) => io.observe(el));
      revealInView();
      window.addEventListener("scroll", revealInView, { passive: true });
      window.addEventListener("hashchange", () => setTimeout(revealInView, 60));
    }
  }

  if (!ARTWORKS.length || !MOODS.length) return;

  /* --------------------------------------------------------------------------
     4. Shared ChromaLilt Canvas Rendering Primitives
        (Faithful port of ColoringCanvasView.swift & ReplayShareExporter.swift)
     -------------------------------------------------------------------------- */
  const pathCache = new Map();
  function getPath2D(svgPath) {
    let p = pathCache.get(svgPath);
    if (!p) {
      p = new Path2D(svgPath);
      pathCache.set(svgPath, p);
    }
    return p;
  }

  function sizeCanvas(canvas) {
    const rect = canvas.getBoundingClientRect();
    if (!rect.width || !rect.height) return null;
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const w = Math.round(rect.width * dpr);
    const h = Math.round(rect.height * dpr);
    if (canvas.width !== w || canvas.height !== h) {
      canvas.width = w;
      canvas.height = h;
    }
    return { w, h, dpr };
  }

  function artworkMetrics(w, h, paddingRatio = 0.88) {
    const scale = Math.min(w, h) * paddingRatio;
    return {
      x: (w - scale) / 2,
      y: (h - scale) / 2,
      scale,
    };
  }

  function drawPaper(ctx, w, h) {
    const dark = isDark();
    ctx.fillStyle = dark ? "#221f26" : "#fcf5e8";
    ctx.fillRect(0, 0, w, h);
    ctx.fillStyle = dark ? "rgba(255,255,255,0.032)" : "rgba(45,32,24,0.028)";
    for (let i = 0; i < 64; i++) {
      const px = (((i * 37) % 100) / 100) * w;
      const py = (((i * 61) % 100) / 100) * h;
      const r = (1 + (i % 3)) * (w / 520);
      ctx.beginPath();
      ctx.arc(px, py, Math.max(0.7, r), 0, Math.PI * 2);
      ctx.fill();
    }
  }

  function clipRegion(ctx, artwork, regionID, metrics) {
    const region = artwork.regions.find((r) => r.id === regionID);
    if (region) {
      ctx.translate(metrics.x, metrics.y);
      ctx.scale(metrics.scale, metrics.scale);
      ctx.clip(getPath2D(region.path), "evenodd");
      ctx.setTransform(1, 0, 0, 1, 0, 0);
      return true;
    }
    if (regionID === "background") {
      const bg = new Path2D();
      bg.rect(metrics.x, metrics.y, metrics.scale, metrics.scale);
      const m = new DOMMatrix().translate(metrics.x, metrics.y).scale(metrics.scale, metrics.scale);
      for (const r of artwork.regions) {
        bg.addPath(getPath2D(r.path), m);
      }
      ctx.clip(bg, "evenodd");
      return true;
    }
    return false;
  }

  function drawBloomEvent(ctx, artwork, event, metrics, progress = 1) {
    if (progress <= 0) return;
    const cx = metrics.x + event.ux * metrics.scale;
    const cy = metrics.y + event.uy * metrics.scale;
    const radius = Math.max(8, event.radius * metrics.scale * progress);
    ctx.save();
    if (!clipRegion(ctx, artwork, event.regionID, metrics)) {
      ctx.restore();
      return;
    }
    const softness = Math.min(0.94, Math.max(0.25, event.softness ?? 0.65));
    const midStop = Math.min(0.7, Math.max(0.24, 0.56 - softness * 0.28));
    const edgeStop = Math.min(0.94, Math.max(0.58, 0.66 + softness * 0.22));
    const grad = ctx.createRadialGradient(cx, cy, 1, cx, cy, radius);
    const op = (event.opacity ?? 0.78) * progress;
    grad.addColorStop(0, rgba(event.rgb, op * 0.96));
    grad.addColorStop(midStop, rgba(event.rgb, op * 0.62));
    grad.addColorStop(edgeStop, rgba(event.rgb, op * 0.2));
    grad.addColorStop(1, rgba(event.rgb, 0));
    ctx.fillStyle = grad;
    ctx.beginPath();
    ctx.arc(cx, cy, radius, 0, Math.PI * 2);
    ctx.fill();
    ctx.restore();
  }

  function drawBrushStroke(ctx, artwork, stroke, metrics, progress = 1) {
    if (!stroke.points || stroke.points.length < 2 || progress <= 0) return;
    const count = Math.max(2, Math.ceil(stroke.points.length * progress));
    ctx.save();
    if (!clipRegion(ctx, artwork, stroke.regionID, metrics)) {
      ctx.restore();
      return;
    }
    ctx.strokeStyle = rgba(stroke.rgb, stroke.opacity ?? 0.72);
    ctx.lineCap = "round";
    ctx.lineJoin = "round";
    ctx.lineWidth = Math.max(3, (stroke.width ?? 0.058) * metrics.scale);
    ctx.beginPath();
    const p0 = stroke.points[0];
    ctx.moveTo(metrics.x + p0[0] * metrics.scale, metrics.y + p0[1] * metrics.scale);
    for (let i = 1; i < count; i++) {
      const pt = stroke.points[i];
      ctx.lineTo(metrics.x + pt[0] * metrics.scale, metrics.y + pt[1] * metrics.scale);
    }
    ctx.stroke();
    ctx.restore();
  }

  function drawLineArt(ctx, artwork, metrics, activeRegionID = null, lineWidthPx = 2.4) {
    const dark = isDark();
    ctx.save();
    ctx.translate(metrics.x, metrics.y);
    ctx.scale(metrics.scale, metrics.scale);

    if (activeRegionID) {
      const reg = artwork.regions.find((r) => r.id === activeRegionID);
      if (reg) {
        ctx.save();
        ctx.strokeStyle = dark ? "rgba(132, 220, 214, 0.72)" : "rgba(31, 107, 102, 0.52)";
        ctx.lineWidth = (lineWidthPx * 2.4) / metrics.scale;
        ctx.stroke(getPath2D(reg.path));
        ctx.restore();
      }
    }

    ctx.strokeStyle = dark ? "rgba(232, 219, 206, 0.86)" : "rgba(43, 33, 30, 0.82)";
    ctx.lineWidth = lineWidthPx / metrics.scale;
    ctx.lineJoin = "round";
    ctx.lineCap = "round";
    const lines = artwork.lineArtPaths && artwork.lineArtPaths.length ? artwork.lineArtPaths : artwork.regions;
    for (const seg of lines) {
      ctx.stroke(getPath2D(seg.path));
    }
    ctx.restore();
  }

  function hitTestRegion(ctx, artwork, ux, uy) {
    if (ux < 0 || ux > 1 || uy < 0 || uy > 1) return null;
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    let found = null;
    for (let i = artwork.regions.length - 1; i >= 0; i--) {
      if (ctx.isPointInPath(getPath2D(artwork.regions[i].path), ux, uy, "evenodd")) {
        found = artwork.regions[i].id;
        break;
      }
    }
    ctx.restore();
    return found || "background";
  }

  /* Approximate center of a region by sampling a light grid inside [0,1]^2 */
  const centroidCache = new Map();
  function regionCentroid(ctx, artwork, region) {
    const key = `${artwork.id}:${region.id}`;
    if (centroidCache.has(key)) return centroidCache.get(key);
    const path = getPath2D(region.path);
    ctx.save();
    ctx.setTransform(1, 0, 0, 1, 0, 0);
    let sx = 0;
    let sy = 0;
    let n = 0;
    for (let gx = 0.06; gx <= 0.94; gx += 0.055) {
      for (let gy = 0.06; gy <= 0.94; gy += 0.055) {
        if (ctx.isPointInPath(path, gx, gy)) {
          sx += gx;
          sy += gy;
          n++;
        }
      }
    }
    ctx.restore();
    const res = n > 0 ? { ux: sx / n, uy: sy / n } : { ux: 0.5, uy: 0.5 };
    centroidCache.set(key, res);
    return res;
  }

  /* --------------------------------------------------------------------------
     5. Hero + Try-It Interactive iPhone Sandbox
     -------------------------------------------------------------------------- */
  const heroCanvas = document.getElementById("cl-hero-canvas");
  let loadArtworkIntoSandbox = null;

  if (heroCanvas) {
    const ctx = heroCanvas.getContext("2d");
    const artTabBtns = document.querySelectorAll("[data-sandbox-art]");
    const modeBtns = document.querySelectorAll("[data-sandbox-mode]");
    const swatchContainer = document.getElementById("cl-sandbox-swatches");
    const moodCycleBtn = document.getElementById("cl-sandbox-mood-btn");
    const undoBtn = document.getElementById("cl-sandbox-undo");
    const replayBtn = document.getElementById("cl-sandbox-replay");
    const clearBtn = document.getElementById("cl-sandbox-clear");
    const progressLabel = document.getElementById("cl-sandbox-progress");
    const badgeEl = document.getElementById("cl-sandbox-badge");
    const hintEl = document.getElementById("cl-phone-hint");
    const earnedCard = document.getElementById("cl-try-earned");
    const earnedTitle = document.getElementById("cl-earned-title");
    const earnedBody = document.getElementById("cl-earned-body");
    const earnedReplayBtn = document.getElementById("cl-earned-replay");
    const stepEls = document.querySelectorAll("[data-try-step]");

    const copy = {
      blooming: heroCanvas.dataset.labelBlooming || "Hold to Bloom",
      brushing: heroCanvas.dataset.labelBrushing || "Smart Edge Brush",
      replaying: heroCanvas.dataset.labelReplaying || "Bloom Replay",
      unlockedTitle: earnedCard?.dataset.unlockedTitle || "Color unfolded inside the lines.",
      unlockedBody: earnedCard?.dataset.unlockedBody || "Switch to Brush or tap Replay to watch your marks bloom back.",
    };

    const state = {
      artwork: byId("sample-bloom"),
      moodIndex: 2, // Dreamy by default for luminous first impression
      swatchIndex: 0,
      mode: "bloom",
      events: [],
      strokes: [],
      history: [],
      activeBloom: null,
      activeStroke: null,
      replaying: false,
      replayStart: 0,
      hasInteracted: false,
      didBloom: false,
      didBrush: false,
      didReplay: false,
      seededIntro: true,
    };

    function currentMood() {
      return MOODS[state.moodIndex] || MOODS[0];
    }

    function currentSwatch() {
      const m = currentMood();
      return m.swatches[state.swatchIndex] || m.swatches[0];
    }

    function renderSwatches() {
      if (!swatchContainer) return;
      const m = currentMood();
      swatchContainer.innerHTML = "";
      m.swatches.forEach((sw, idx) => {
        const btn = document.createElement("button");
        btn.type = "button";
        btn.className = "cl-swatch" + (idx === state.swatchIndex ? " is-active" : "");
        btn.style.setProperty("--swatch-color", `rgb(${sw.rgb.join(",")})`);
        btn.setAttribute("aria-label", sw.name);
        btn.title = sw.name;
        btn.addEventListener("click", () => {
          state.swatchIndex = idx;
          renderSwatches();
        });
        swatchContainer.appendChild(btn);
      });
      if (moodCycleBtn) {
        moodCycleBtn.textContent = m.name;
      }
    }

    function seedIntroBlooms(artwork) {
      state.events = [];
      state.strokes = [];
      state.history = [];
      state.seededIntro = true;
      const m = moodById(artwork.mood) || currentMood();
      const targetCount = Math.min(22, Math.max(8, Math.round(artwork.regions.length * 0.42)));
      const step = Math.max(1, Math.floor(artwork.regions.length / targetCount));
      const previewRegions = artwork.regions.filter((_, i) => i % step === 0).slice(0, targetCount);
      previewRegions.forEach((reg, idx) => {
        const c = regionCentroid(ctx, artwork, reg);
        const sw = m.swatches[idx % m.swatches.length];
        state.events.push({
          regionID: reg.id,
          ux: c.ux,
          uy: c.uy,
          rgb: sw.rgb,
          radius: 0.36,
          opacity: m.maxOpacity * 0.94,
          softness: 0.7,
          bornAt: performance.now() + idx * 55,
          growMs: 900,
        });
        state.history.push("bloom");
      });
      updateStats();
    }

    function updateStats() {
      const colored = new Set();
      state.events.forEach((e) => {
        if (e.regionID !== "background") colored.add(e.regionID);
      });
      state.strokes.forEach((s) => {
        if (s.regionID !== "background") colored.add(s.regionID);
      });
      const total = Math.max(1, state.artwork.regions.length);
      const pct = Math.min(100, Math.round((colored.size / total) * 100));
      if (progressLabel) {
        progressLabel.textContent = `${colored.size}/${total} · ${pct}%`;
      }

      stepEls.forEach((el) => {
        const step = el.dataset.tryStep;
        el.classList.toggle("is-done", (step === "1" && state.didBloom) || (step === "2" && state.didBrush) || (step === "3" && state.didReplay));
      });

      if (earnedCard && state.hasInteracted && earnedCard.dataset.unlocked !== "true") {
        earnedCard.dataset.unlocked = "true";
        if (earnedTitle) earnedTitle.textContent = copy.unlockedTitle;
        if (earnedBody) earnedBody.textContent = copy.unlockedBody;
      }
    }

    function setBadge(text) {
      if (!badgeEl) return;
      const span = badgeEl.querySelector("span:last-child");
      if (span) span.textContent = text;
    }

    function setMode(mode) {
      state.mode = mode;
      modeBtns.forEach((b) => {
        const active = b.dataset.sandboxMode === mode;
        b.classList.toggle("is-active", active);
        b.setAttribute("aria-pressed", String(active));
      });
      setBadge(mode === "bloom" ? copy.blooming : copy.brushing);
    }

    function startReplay() {
      if (!state.events.length && !state.strokes.length) {
        seedIntroBlooms(state.artwork);
      }
      state.replaying = true;
      state.replayStart = performance.now();
      state.didReplay = true;
      if (replayBtn) replayBtn.classList.add("is-playing");
      setBadge(copy.replaying);
      updateStats();
    }

    function stopReplay() {
      state.replaying = false;
      if (replayBtn) replayBtn.classList.remove("is-playing");
      setBadge(state.mode === "bloom" ? copy.blooming : copy.brushing);
    }

    function selectArtwork(artId, resetSeed = true) {
      const art = byId(artId);
      if (!art) return;
      stopReplay();
      state.artwork = art;
      const matchedMoodIdx = MOODS.findIndex((m) => m.id === art.mood);
      if (matchedMoodIdx >= 0) {
        state.moodIndex = matchedMoodIdx;
        state.swatchIndex = 0;
        renderSwatches();
      }
      artTabBtns.forEach((b) => {
        b.classList.toggle("is-active", b.dataset.sandboxArt === art.id);
      });
      if (resetSeed) {
        seedIntroBlooms(art);
      } else {
        state.events = [];
        state.strokes = [];
        state.history = [];
        updateStats();
      }
    }

    loadArtworkIntoSandbox = (artId) => {
      selectArtwork(artId, false);
      requestHeroRender();
      const target = document.getElementById("try") || heroCanvas;
      target.scrollIntoView({ behavior: reducedMotion ? "auto" : "smooth", block: "center" });
    };

    function pointerToUnit(evt) {
      const rect = heroCanvas.getBoundingClientRect();
      const dpr = heroCanvas.width / rect.width;
      const x = (evt.clientX - rect.left) * dpr;
      const y = (evt.clientY - rect.top) * dpr;
      const m = artworkMetrics(heroCanvas.width, heroCanvas.height, 0.88);
      return {
        ux: (x - m.x) / m.scale,
        uy: (y - m.y) / m.scale,
        px: x,
        py: y,
      };
    }

    heroCanvas.addEventListener("pointerdown", (evt) => {
      evt.preventDefault();
      heroCanvas.setPointerCapture(evt.pointerId);
      if (state.replaying) stopReplay();
      if (hintEl) hintEl.classList.add("is-hidden");

      const pt = pointerToUnit(evt);
      const regionID = hitTestRegion(ctx, state.artwork, pt.ux, pt.uy);
      if (!regionID) return;

      const mood = currentMood();
      const sw = currentSwatch();
      state.hasInteracted = true;

      if (state.mode === "bloom") {
        state.activeBloom = {
          regionID,
          ux: pt.ux,
          uy: pt.uy,
          rgb: sw.rgb,
          startedAt: performance.now(),
          maxOpacity: mood.maxOpacity,
          speed: mood.bloomSpeed,
          softness: 0.66,
        };
      } else {
        state.activeStroke = {
          regionID,
          rgb: sw.rgb,
          opacity: Math.min(0.84, mood.maxOpacity),
          width: 0.062,
          points: [[pt.ux, pt.uy]],
        };
      }
    });

    heroCanvas.addEventListener("pointermove", (evt) => {
      if (!state.activeStroke) return;
      evt.preventDefault();
      const pt = pointerToUnit(evt);
      const pts = state.activeStroke.points;
      const prev = pts[pts.length - 1];
      const dist = Math.hypot(pt.ux - prev[0], pt.uy - prev[1]);
      if (dist > 0.008) {
        pts.push([pt.ux, pt.uy]);
      }
    });

    const finishPointer = () => {
      if (state.activeBloom) {
        const heldSec = (performance.now() - state.activeBloom.startedAt) / 1000;
        const radius = Math.min(0.54, Math.max(0.24, 0.16 + heldSec * 0.28 * state.activeBloom.speed));
        state.events.push({
          regionID: state.activeBloom.regionID,
          ux: state.activeBloom.ux,
          uy: state.activeBloom.uy,
          rgb: state.activeBloom.rgb,
          radius,
          opacity: Math.min(state.activeBloom.maxOpacity, 0.52 + heldSec * 0.25),
          softness: state.activeBloom.softness,
          bornAt: performance.now(),
          growMs: heldSec < 0.22 ? 420 : 120,
          fromRadius: Math.min(radius, 0.08 + heldSec * 0.28 * state.activeBloom.speed),
        });
        state.history.push("bloom");
        state.activeBloom = null;
        state.didBloom = true;
        // Gently advance swatch for effortless multi-color delight
        state.swatchIndex = (state.swatchIndex + 1) % currentMood().swatches.length;
        renderSwatches();
        updateStats();
      }
      if (state.activeStroke) {
        if (state.activeStroke.points.length > 1) {
          state.strokes.push(state.activeStroke);
          state.history.push("stroke");
          state.didBrush = true;
          updateStats();
        }
        state.activeStroke = null;
      }
    };

    heroCanvas.addEventListener("pointerup", finishPointer);
    heroCanvas.addEventListener("pointercancel", finishPointer);

    artTabBtns.forEach((btn) => {
      btn.addEventListener("click", () => selectArtwork(btn.dataset.sandboxArt, true));
    });

    modeBtns.forEach((btn) => {
      btn.addEventListener("click", () => setMode(btn.dataset.sandboxMode));
    });

    if (moodCycleBtn) {
      moodCycleBtn.addEventListener("click", () => {
        state.moodIndex = (state.moodIndex + 1) % MOODS.length;
        state.swatchIndex = 0;
        renderSwatches();
      });
    }

    if (undoBtn) {
      undoBtn.addEventListener("click", () => {
        stopReplay();
        const last = state.history.pop();
        if (last === "bloom") state.events.pop();
        else if (last === "stroke") state.strokes.pop();
        updateStats();
      });
    }

    if (clearBtn) {
      clearBtn.addEventListener("click", () => {
        stopReplay();
        state.events = [];
        state.strokes = [];
        state.history = [];
        updateStats();
      });
    }

    if (replayBtn) {
      replayBtn.addEventListener("click", () => {
        if (state.replaying) stopReplay();
        else startReplay();
      });
    }

    if (earnedReplayBtn) {
      earnedReplayBtn.addEventListener("click", startReplay);
    }

    stepEls.forEach((el) => {
      el.addEventListener("click", () => {
        const s = el.dataset.tryStep;
        if (s === "1") setMode("bloom");
        if (s === "2") setMode("brush");
        if (s === "3") startReplay();
      });
    });

    let heroNeedsRender = true;
    function requestHeroRender() {
      heroNeedsRender = true;
    }

    function drawHeroFrame(now) {
      const animatingEvents = state.events.some(
        (ev) => ev.bornAt && ev.growMs && now - ev.bornAt < ev.growMs + 60
      );
      const isActiveAnim = Boolean(
        state.replaying || state.activeBloom || state.activeStroke || animatingEvents
      );
      if (heroNeedsRender || isActiveAnim) {
        heroNeedsRender = false;
        const sz = sizeCanvas(heroCanvas);
        if (sz) {
          const m = artworkMetrics(sz.w, sz.h, 0.88);
          drawPaper(ctx, sz.w, sz.h);

          if (state.replaying) {
            const elapsed = (now - state.replayStart) / 1000;
            const bDelay = 0.42;
            const bDur = 0.95;
            const sDelay = 0.35;
            const sDur = 0.85;

            state.events.forEach((ev, idx) => {
              const local = Math.max(0, elapsed - idx * bDelay);
              const p = Math.min(1, 1 - Math.pow(1 - Math.min(1, local / bDur), 2.4));
              if (p > 0) drawBloomEvent(ctx, state.artwork, ev, m, p);
            });

            const strokeBase = state.events.length * bDelay;
            state.strokes.forEach((st, idx) => {
              const local = Math.max(0, elapsed - strokeBase - idx * sDelay);
              const p = Math.min(1, local / sDur);
              if (p > 0) drawBrushStroke(ctx, state.artwork, st, m, p);
            });

            const totalBloom = state.events.length ? (state.events.length - 1) * bDelay + bDur : 0;
            const totalStroke = state.strokes.length ? strokeBase + (state.strokes.length - 1) * sDelay + sDur : 0;
            if (elapsed > Math.max(totalBloom, totalStroke) + 0.9) {
              stopReplay();
              heroNeedsRender = true;
            }
          } else {
            state.events.forEach((ev) => {
              let progress = 1;
              if (ev.bornAt && ev.growMs) {
                const t = Math.max(0, Math.min(1, (now - ev.bornAt) / ev.growMs));
                progress = 1 - Math.pow(1 - t, 2.4);
              }
              if (progress > 0) drawBloomEvent(ctx, state.artwork, ev, m, progress);
            });

            state.strokes.forEach((st) => drawBrushStroke(ctx, state.artwork, st, m, 1));

            if (state.activeBloom) {
              const heldSec = (now - state.activeBloom.startedAt) / 1000;
              const radius = Math.min(0.54, 0.08 + heldSec * 0.28 * state.activeBloom.speed);
              const opacity = Math.min(state.activeBloom.maxOpacity, 0.46 + heldSec * 0.25);
              drawBloomEvent(
                ctx,
                state.artwork,
                {
                  regionID: state.activeBloom.regionID,
                  ux: state.activeBloom.ux,
                  uy: state.activeBloom.uy,
                  rgb: state.activeBloom.rgb,
                  radius,
                  opacity,
                  softness: state.activeBloom.softness,
                },
                m,
                1
              );
            }

            if (state.activeStroke) {
              drawBrushStroke(ctx, state.artwork, state.activeStroke, m, 1);
            }
          }

          const activeRegion =
            state.activeBloom?.regionID || state.activeStroke?.regionID || null;
          drawLineArt(ctx, state.artwork, m, activeRegion, 2.3 * sz.dpr);

          // Haptic touch ripple while holding
          if (state.activeBloom) {
            const heldSec = (now - state.activeBloom.startedAt) / 1000;
            const cx = m.x + state.activeBloom.ux * m.scale;
            const cy = m.y + state.activeBloom.uy * m.scale;
            const ripple = (14 + ((heldSec * 46) % 34)) * sz.dpr;
            const alpha = 0.55 * (1 - ((heldSec * 46) % 34) / 34);
            ctx.save();
            ctx.strokeStyle = rgba(state.activeBloom.rgb, alpha);
            ctx.lineWidth = 2 * sz.dpr;
            ctx.beginPath();
            ctx.arc(cx, cy, ripple, 0, Math.PI * 2);
            ctx.stroke();
            ctx.restore();
          }
        }
      }

      requestAnimationFrame(drawHeroFrame);
    }

    window.addEventListener("resize", requestHeroRender, { passive: true });
    darkQuery.addEventListener?.("change", requestHeroRender);
    [undoBtn, clearBtn, replayBtn, earnedReplayBtn, ...artTabBtns].forEach((el) =>
      el?.addEventListener("click", requestHeroRender)
    );
    heroCanvas.addEventListener("pointerup", requestHeroRender);
    heroCanvas.addEventListener("pointercancel", requestHeroRender);

    renderSwatches();
    setMode("bloom");
    selectArtwork("sample-bloom", true);
    requestAnimationFrame(drawHeroFrame);
  }

  /* --------------------------------------------------------------------------
     6. Beat 4: "See ChromaLilt in Action" 3-Tab Product Theater
     -------------------------------------------------------------------------- */
  const tabBtns = document.querySelectorAll("[data-theater-tab]");
  const tabPanels = document.querySelectorAll("[data-theater-panel]");

  if (tabBtns.length) {
    tabBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        const key = btn.dataset.theaterTab;
        tabBtns.forEach((b) => {
          const on = b.dataset.theaterTab === key;
          b.classList.toggle("is-active", on);
          b.setAttribute("aria-selected", String(on));
        });
        tabPanels.forEach((panel) => {
          panel.classList.toggle("is-active", panel.dataset.theaterPanel === key);
        });
      });
    });
  }

  /* --- Tab 1: Smart Edge Clipping Interactive Demo --- */
  const clipCanvas = document.getElementById("cl-clip-canvas");
  if (clipCanvas) {
    const ctx = clipCanvas.getContext("2d");
    const art = byId("sample-bloom");
    const resetClipBtn = document.getElementById("cl-clip-reset");
    const clipState = {
      userStrokes: [],
      activeStroke: null,
      autoT: 0,
      userTookOver: false,
      colorIdx: 0,
    };
    const brushPalette = [
      [235, 130, 176],
      [122, 163, 224],
      [130, 199, 176],
      [242, 204, 97],
      [173, 140, 219],
    ];

    function toUnit(evt) {
      const rect = clipCanvas.getBoundingClientRect();
      const dpr = clipCanvas.width / rect.width;
      const x = (evt.clientX - rect.left) * dpr;
      const y = (evt.clientY - rect.top) * dpr;
      const m = artworkMetrics(clipCanvas.width, clipCanvas.height, 0.86);
      return { ux: (x - m.x) / m.scale, uy: (y - m.y) / m.scale };
    }

    clipCanvas.addEventListener("pointerdown", (evt) => {
      evt.preventDefault();
      clipCanvas.setPointerCapture(evt.pointerId);
      const pt = toUnit(evt);
      const rid = hitTestRegion(ctx, art, pt.ux, pt.uy);
      if (!rid || rid === "background") return;
      clipState.userTookOver = true;
      clipState.activeStroke = {
        regionID: rid,
        rgb: brushPalette[clipState.colorIdx % brushPalette.length],
        opacity: 0.78,
        width: 0.085,
        points: [[pt.ux, pt.uy]],
      };
    });

    clipCanvas.addEventListener("pointermove", (evt) => {
      if (!clipState.activeStroke) return;
      evt.preventDefault();
      const pt = toUnit(evt);
      clipState.activeStroke.points.push([pt.ux, pt.uy]);
    });

    const endClip = () => {
      if (clipState.activeStroke) {
        if (clipState.activeStroke.points.length > 1) {
          clipState.userStrokes.push(clipState.activeStroke);
          clipState.colorIdx++;
        }
        clipState.activeStroke = null;
      }
    };
    clipCanvas.addEventListener("pointerup", endClip);
    clipCanvas.addEventListener("pointercancel", endClip);

    if (resetClipBtn) {
      resetClipBtn.addEventListener("click", () => {
        clipState.userStrokes = [];
        clipState.userTookOver = false;
        clipState.autoT = 0;
      });
    }

    function drawClipDemo(now) {
      const panel = clipCanvas.closest(".cl-theater-panel");
      if (panel && panel.classList.contains("is-active")) {
        const sz = sizeCanvas(clipCanvas);
        if (sz) {
          const m = artworkMetrics(sz.w, sz.h, 0.86);
          drawPaper(ctx, sz.w, sz.h);

          if (!clipState.userTookOver) {
            // Animated figure-8 stroke sweeping boldly OUTSIDE petalTop while staying clipped INSIDE
            const cycle = ((now / 1000) % 4.6) / 4.6;
            const steps = Math.max(2, Math.floor(cycle * 64));
            const pts = [];
            for (let i = 0; i <= steps; i++) {
              const t = (i / 64) * Math.PI * 2;
              const ux = 0.5 + Math.sin(t * 2) * 0.28;
              const uy = 0.27 + Math.cos(t) * 0.14;
              pts.push([ux, uy]);
            }
            const autoStroke = {
              regionID: "petalTop",
              rgb: [235, 130, 176],
              opacity: 0.78,
              width: 0.088,
              points: pts,
            };
            // Subtle ghost trajectory outside the clip so users SEE the overshooting brush
            ctx.save();
            ctx.strokeStyle = isDark() ? "rgba(255,255,255,0.12)" : "rgba(23,20,18,0.08)";
            ctx.setLineDash([5 * sz.dpr, 5 * sz.dpr]);
            ctx.lineWidth = 1.6 * sz.dpr;
            ctx.beginPath();
            pts.forEach((p, i) => {
              const px = m.x + p[0] * m.scale;
              const py = m.y + p[1] * m.scale;
              if (i === 0) ctx.moveTo(px, py);
              else ctx.lineTo(px, py);
            });
            ctx.stroke();
            ctx.restore();

            drawBrushStroke(ctx, art, autoStroke, m, 1);
            drawLineArt(ctx, art, m, "petalTop", 2.4 * sz.dpr);

            // Moving brush cursor tip
            const tip = pts[pts.length - 1];
            const tx = m.x + tip[0] * m.scale;
            const ty = m.y + tip[1] * m.scale;
            ctx.save();
            ctx.fillStyle = "rgba(235, 130, 176, 0.9)";
            ctx.strokeStyle = "#ffffff";
            ctx.lineWidth = 2.5 * sz.dpr;
            ctx.beginPath();
            ctx.arc(tx, ty, 8 * sz.dpr, 0, Math.PI * 2);
            ctx.fill();
            ctx.stroke();
            ctx.restore();
          } else {
            clipState.userStrokes.forEach((st) => drawBrushStroke(ctx, art, st, m, 1));
            if (clipState.activeStroke) {
              drawBrushStroke(ctx, art, clipState.activeStroke, m, 1);
            }
            drawLineArt(ctx, art, m, clipState.activeStroke?.regionID || null, 2.4 * sz.dpr);
          }
        }
      }
      requestAnimationFrame(drawClipDemo);
    }
    requestAnimationFrame(drawClipDemo);
  }

  /* --- Tab 2: SVG / PNG Line-Art Import Before/After Compare --- */
  const importBefore = document.getElementById("cl-import-before");
  const importAfter = document.getElementById("cl-import-after");
  const importCompare = document.getElementById("cl-import-compare");
  const importRange = document.getElementById("cl-import-range");
  const importPresetBtns = document.querySelectorAll("[data-import-preset]");

  if (importBefore && importAfter && importCompare) {
    let presetArt = byId("tea-corner");

    function renderImportCanvases() {
      const szA = sizeCanvas(importBefore);
      const szB = sizeCanvas(importAfter);
      if (!szA || !szB) return;

      // BEFORE: Original multi-colored graphic / noisy sketch
      const ctxA = importBefore.getContext("2d");
      const mA = artworkMetrics(szA.w, szA.h, 0.84);
      ctxA.fillStyle = isDark() ? "#272530" : "#eef2f7";
      ctxA.fillRect(0, 0, szA.w, szA.h);
      // Grid checkerboard hinting at raw SVG/image file
      ctxA.fillStyle = isDark() ? "rgba(255,255,255,0.035)" : "rgba(15,23,42,0.04)";
      const cell = 18 * szA.dpr;
      for (let x = 0; x < szA.w; x += cell) {
        for (let y = 0; y < szA.h; y += cell) {
          if (((x / cell + y / cell) | 0) % 2 === 0) ctxA.fillRect(x, y, cell, cell);
        }
      }
      const rawFills = ["#d97757", "#6b9ac4", "#e3b23c", "#74a57f", "#9e7bb5", "#d16666"];
      ctxA.save();
      ctxA.translate(mA.x, mA.y);
      ctxA.scale(mA.scale, mA.scale);
      presetArt.regions.forEach((reg, i) => {
        ctxA.fillStyle = rawFills[i % rawFills.length];
        ctxA.globalAlpha = 0.72;
        ctxA.fill(getPath2D(reg.path));
        ctxA.globalAlpha = 1;
        ctxA.strokeStyle = isDark() ? "rgba(246, 241, 235, 0.78)" : "#1e293b";
        ctxA.lineWidth = (2.2 * szA.dpr) / mA.scale;
        ctxA.stroke(getPath2D(reg.path));
      });
      ctxA.restore();

      // AFTER: Clean ChromaLilt line art on warm cotton paper ready to bloom
      const ctxB = importAfter.getContext("2d");
      const mB = artworkMetrics(szB.w, szB.h, 0.84);
      drawPaper(ctxB, szB.w, szB.h);
      // Gentle bloom on first 2 regions to show instant fillability
      const warm = moodById("warm");
      presetArt.regions.slice(0, 2).forEach((reg, i) => {
        const c = regionCentroid(ctxB, presetArt, reg);
        drawBloomEvent(
          ctxB,
          presetArt,
          {
            regionID: reg.id,
            ux: c.ux,
            uy: c.uy,
            rgb: warm.swatches[i].rgb,
            radius: 0.36,
            opacity: 0.72,
            softness: 0.7,
          },
          mB,
          1
        );
      });
      drawLineArt(ctxB, presetArt, mB, null, 2.5 * szB.dpr);
    }

    if (importRange) {
      importRange.addEventListener("input", () => {
        importCompare.style.setProperty("--split", `${importRange.value}%`);
      });
    }

    importPresetBtns.forEach((btn) => {
      btn.addEventListener("click", () => {
        presetArt = byId(btn.dataset.importPreset);
        importPresetBtns.forEach((b) => b.classList.toggle("is-active", b === btn));
        renderImportCanvases();
      });
    });

    const redrawOnVisible = () => {
      requestAnimationFrame(() => {
        renderImportCanvases();
        setTimeout(renderImportCanvases, 80);
      });
    };
    tabBtns.forEach((b) => b.addEventListener("click", redrawOnVisible));
    window.addEventListener("resize", renderImportCanvases, { passive: true });
    darkQuery.addEventListener?.("change", renderImportCanvases);
    setTimeout(renderImportCanvases, 120);
  }

  /* --- Tab 3: Shared Coloring Process Replay Theater --- */
  const replayCanvas = document.getElementById("cl-replay-canvas");
  if (replayCanvas) {
    const ctx = replayCanvas.getContext("2d");
    const toggleBtn = document.getElementById("cl-replay-toggle");
    const restartBtn = document.getElementById("cl-replay-restart");
    const fillBar = document.getElementById("cl-replay-progress");
    const urlText = document.getElementById("cl-replay-url");
    const artBtns = document.querySelectorAll("[data-replay-art]");

    const replayState = {
      artwork: byId("pocket-planet"),
      mood: moodById("dreamy"),
      events: [],
      paused: false,
      elapsed: 0,
      lastNow: performance.now(),
      forcePaint: false,
    };

    darkQuery.addEventListener?.("change", () => {
      replayState.forcePaint = true;
    });

    function buildReplayChoreography(artId) {
      const art = byId(artId);
      const m = moodById(art.mood) || moodById("dreamy");
      replayState.artwork = art;
      replayState.mood = m;
      replayState.events = art.regions.map((reg, idx) => {
        const c = regionCentroid(ctx, art, reg);
        return {
          regionID: reg.id,
          ux: c.ux,
          uy: c.uy,
          rgb: m.swatches[idx % m.swatches.length].rgb,
          radius: 0.42,
          opacity: m.maxOpacity * 0.94,
          softness: 0.64,
        };
      });
      replayState.elapsed = 0;
      replayState.paused = false;
      if (urlText) urlText.textContent = `chromalilt-api.luopeike.com/r/${art.id}`;
      artBtns.forEach((b) => b.classList.toggle("is-active", b.dataset.replayArt === art.id));
    }

    if (toggleBtn) {
      toggleBtn.addEventListener("click", () => {
        replayState.paused = !replayState.paused;
        toggleBtn.textContent = replayState.paused
          ? toggleBtn.dataset.labelPlay || "Play"
          : toggleBtn.dataset.labelPause || "Pause";
      });
    }

    if (restartBtn) {
      restartBtn.addEventListener("click", () => {
        replayState.elapsed = 0;
        replayState.paused = false;
        if (toggleBtn) toggleBtn.textContent = toggleBtn.dataset.labelPause || "Pause";
      });
    }

    artBtns.forEach((btn) => {
      btn.addEventListener("click", () => buildReplayChoreography(btn.dataset.replayArt));
    });

    buildReplayChoreography("pocket-planet");

    function drawReplayFrame(now) {
      const dt = Math.min(0.05, (now - replayState.lastNow) / 1000);
      replayState.lastNow = now;
      const panel = replayCanvas.closest(".cl-theater-panel");
      if (panel && panel.classList.contains("is-active")) {
        const sz = sizeCanvas(replayCanvas);
        if (sz && (!replayState.paused || replayState.forcePaint)) {
          replayState.forcePaint = false;
          const delay = 0.44;
          const dur = 0.98;
          const total = Math.max(1, (replayState.events.length - 1) * delay + dur + 1.4);
          if (!replayState.paused) {
            replayState.elapsed = (replayState.elapsed + dt) % total;
          }
          const m = artworkMetrics(sz.w, sz.h, 0.86);
          drawPaper(ctx, sz.w, sz.h);
          replayState.events.forEach((ev, idx) => {
            const local = Math.max(0, replayState.elapsed - idx * delay);
            const p = Math.min(1, 1 - Math.pow(1 - Math.min(1, local / dur), 2.4));
            if (p > 0) drawBloomEvent(ctx, replayState.artwork, ev, m, p);
          });
          drawLineArt(ctx, replayState.artwork, m, null, 2.3 * sz.dpr);
          if (fillBar) {
            const pct = Math.min(100, (replayState.elapsed / (total - 0.8)) * 100);
            fillBar.style.width = `${pct.toFixed(1)}%`;
          }
        }
      }
      requestAnimationFrame(drawReplayFrame);
    }
    requestAnimationFrame(drawReplayFrame);
  }

  /* --------------------------------------------------------------------------
     7. Beat 5: Interactive Full-Bleed Mood Atelier
     -------------------------------------------------------------------------- */
  const moodsSection = document.querySelector(".cl-moods");
  const moodCanvas = document.getElementById("cl-mood-canvas");

  if (moodsSection && moodCanvas) {
    const ctx = moodCanvas.getContext("2d");
    const pillBtns = moodsSection.querySelectorAll("[data-mood-select]");
    const swatchesRow = document.getElementById("cl-mood-swatches");
    const paceBar = document.getElementById("cl-mood-pace-bar");
    const softBar = document.getElementById("cl-mood-soft-bar");
    const captionMood = document.getElementById("cl-mood-caption");
    const art = byId("moon-vase");

    let activeMood = moodById("calm");
    let animStart = performance.now();
    let moodEvents = [];
    let moodNeedsRender = true;

    function activateMood(moodId) {
      activeMood = moodById(moodId);
      moodsSection.style.setProperty("--th-a", activeMood.glowA);
      moodsSection.style.setProperty("--th-b", activeMood.glowB);
      moodsSection.style.setProperty("--th-c", activeMood.glowC);

      pillBtns.forEach((b) => {
        const on = b.dataset.moodSelect === activeMood.id;
        b.classList.toggle("is-active", on);
        b.setAttribute("aria-pressed", String(on));
      });

      if (swatchesRow) {
        swatchesRow.innerHTML = "";
        activeMood.swatches.forEach((sw) => {
          const chip = document.createElement("span");
          chip.className = "cl-mood-chip";
          chip.innerHTML = `<i style="background:rgb(${sw.rgb.join(",")})"></i>${sw.name}`;
          swatchesRow.appendChild(chip);
        });
      }

      if (paceBar) {
        const pct = Math.round(((activeMood.bloomSpeed - 0.5) / 0.65) * 100);
        paceBar.style.width = `${Math.max(24, Math.min(100, pct))}%`;
      }

      if (softBar) {
        const pct = Math.round(activeMood.maxOpacity * 100);
        softBar.style.width = `${pct}%`;
      }

      if (captionMood) {
        captionMood.textContent = `${activeMood.name} · ${art.title}`;
      }

      moodEvents = art.regions.map((reg, idx) => {
        const c = regionCentroid(ctx, art, reg);
        return {
          regionID: reg.id,
          ux: c.ux,
          uy: c.uy,
          rgb: activeMood.swatches[idx % activeMood.swatches.length].rgb,
          radius: 0.4,
          opacity: activeMood.maxOpacity * 0.94,
          softness: 0.68,
        };
      });
      animStart = performance.now();
      moodNeedsRender = true;
    }

    pillBtns.forEach((btn) => {
      btn.addEventListener("click", () => activateMood(btn.dataset.moodSelect));
    });

    activateMood("calm");
    window.addEventListener("resize", () => { moodNeedsRender = true; }, { passive: true });
    darkQuery.addEventListener?.("change", () => { moodNeedsRender = true; });

    function drawMoodFrame(now) {
      const elapsed = (now - animStart) / 1000;
      const stagger = Math.min(0.05, 0.72 / Math.max(1, moodEvents.length));
      const stillAnimating = !reducedMotion && elapsed < moodEvents.length * stagger + 0.95;
      if (moodNeedsRender || stillAnimating) {
        moodNeedsRender = false;
        const sz = sizeCanvas(moodCanvas);
        if (sz) {
          const m = artworkMetrics(sz.w, sz.h, 0.88);
          drawPaper(ctx, sz.w, sz.h);
          moodEvents.forEach((ev, idx) => {
            const local = Math.max(0, elapsed - idx * stagger);
            const p = reducedMotion
              ? 1
              : Math.min(1, 1 - Math.pow(1 - Math.min(1, local / 0.78), 2.4));
            if (p > 0) drawBloomEvent(ctx, art, ev, m, p);
          });
          drawLineArt(ctx, art, m, null, 2.2 * sz.dpr);
        }
      }
      requestAnimationFrame(drawMoodFrame);
    }
    requestAnimationFrame(drawMoodFrame);
  }

  /* --------------------------------------------------------------------------
     8. Beat 7: Live Real-Artwork Collection Shelf Renderer
     -------------------------------------------------------------------------- */
  const shelfItems = document.querySelectorAll("[data-shelf-art]");
  if (shelfItems.length) {
    function renderShelf() {
      shelfItems.forEach((btn) => {
        const art = byId(btn.dataset.shelfArt);
        const canvas = btn.querySelector("canvas");
        if (!art || !canvas) return;
        const sz = sizeCanvas(canvas);
        if (!sz) return;
        const ctx = canvas.getContext("2d");
        const m = artworkMetrics(sz.w, sz.h, 0.84);
        drawPaper(ctx, sz.w, sz.h);
        const mood = moodById(art.mood);
        art.regions.slice(0, 3).forEach((reg, i) => {
          const c = regionCentroid(ctx, art, reg);
          drawBloomEvent(
            ctx,
            art,
            {
              regionID: reg.id,
              ux: c.ux,
              uy: c.uy,
              rgb: mood.swatches[i % mood.swatches.length].rgb,
              radius: 0.36,
              opacity: 0.58,
              softness: 0.72,
            },
            m,
            1
          );
        });
        drawLineArt(ctx, art, m, null, 1.9 * sz.dpr);
      });
    }

    shelfItems.forEach((btn) => {
      btn.addEventListener("click", () => {
        if (loadArtworkIntoSandbox) {
          loadArtworkIntoSandbox(btn.dataset.shelfArt);
        }
      });
    });

    setTimeout(renderShelf, 100);
    window.addEventListener("resize", renderShelf, { passive: true });
    darkQuery.addEventListener?.("change", renderShelf);
  }
})();
