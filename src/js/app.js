(function () {
  "use strict";

  var LANGS = ["kk", "ru", "en"];
  var STORAGE_KEY = "lang";
  var dict = window.I18N || {};

  function isLang(value) {
    return LANGS.indexOf(value) !== -1;
  }

  // localStorage can throw (private mode, blocked storage), so every access is guarded.
  var storage = {
    get: function () { try { return localStorage.getItem(STORAGE_KEY); } catch (e) { return null; } },
    set: function (v) { try { localStorage.setItem(STORAGE_KEY, v); } catch (e) { /* ignore */ } }
  };

  // Order: ?lang= in the URL, saved choice, browser language, English.
  function pickLang() {
    var candidates = [
      new URLSearchParams(location.search).get("lang"),
      storage.get(),
      (navigator.language || "").slice(0, 2).toLowerCase()
    ];
    return candidates.filter(isLang)[0] || "en";
  }

  function applyLang(lang) {
    var texts = dict[lang];
    if (!texts) return;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var text = texts[el.dataset.i18n];
      if (text !== undefined) el.textContent = text;
    });

    // data-i18n-attr="attribute:key;attribute:key"
    document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.dataset.i18nAttr.split(";").forEach(function (pair) {
        var parts = pair.split(":").map(function (s) { return s.trim(); });
        if (texts[parts[1]] !== undefined) el.setAttribute(parts[0], texts[parts[1]]);
      });
    });

    document.documentElement.lang = lang;
    document.title = texts.meta_title;
    document.querySelector('meta[name="description"]').setAttribute("content", texts.meta_description);

    document.querySelectorAll("[data-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", String(btn.dataset.lang === lang));
    });
  }

  function setupReveal() {
    var reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) return;
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        io.unobserve(entry.target);
      });
    }, { threshold: 0.1 });
    document.querySelectorAll(".reveal").forEach(function (s) { io.observe(s); });
  }

  document.addEventListener("DOMContentLoaded", function () {
    applyLang(pickLang());

    // One listener for the whole switcher instead of one per button.
    document.querySelector(".lang-switch").addEventListener("click", function (e) {
      var btn = e.target.closest("[data-lang]");
      if (!btn) return;
      applyLang(btn.dataset.lang);
      storage.set(btn.dataset.lang);
      // F-03: keep a shared ?lang= link from overriding the new choice on reload
      var url = new URL(location.href);
      if (url.searchParams.has("lang")) {
        url.searchParams.set("lang", btn.dataset.lang);
        history.replaceState(null, "", url);
      }
    });

    setupReveal();
  });
})();
