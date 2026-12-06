(function () {
  "use strict";

  var LANGS = ["kk", "ru", "en"];
  var DEFAULT_LANG = "en";
  var STORAGE_KEY = "lang";
  var dict = window.I18N || {};

  function readSaved() {
    try { return window.localStorage.getItem(STORAGE_KEY); } catch (e) { return null; }
  }

  function save(lang) {
    try { window.localStorage.setItem(STORAGE_KEY, lang); } catch (e) { /* storage blocked: ignore */ }
  }

  function pickLang() {
    var fromUrl = new URLSearchParams(window.location.search).get("lang");
    if (LANGS.indexOf(fromUrl) !== -1) return fromUrl;
    var saved = readSaved();
    if (LANGS.indexOf(saved) !== -1) return saved;
    var browser = (navigator.language || "").slice(0, 2).toLowerCase();
    if (LANGS.indexOf(browser) !== -1) return browser;
    return DEFAULT_LANG;
  }

  function applyLang(lang) {
    var texts = dict[lang];
    if (!texts) return;

    document.querySelectorAll("[data-i18n]").forEach(function (el) {
      var key = el.getAttribute("data-i18n");
      if (texts[key] !== undefined) el.textContent = texts[key];
    });

    // data-i18n-attr="alt:avatar_alt;aria-label:nav_label"
    document.querySelectorAll("[data-i18n-attr]").forEach(function (el) {
      el.getAttribute("data-i18n-attr").split(";").forEach(function (pair) {
        var parts = pair.split(":");
        if (parts.length === 2 && texts[parts[1]] !== undefined) {
          el.setAttribute(parts[0].trim(), texts[parts[1].trim()]);
        }
      });
    });

    document.documentElement.lang = lang;
    document.title = texts.meta_title;
    var desc = document.querySelector('meta[name="description"]');
    if (desc) desc.setAttribute("content", texts.meta_description);

    document.querySelectorAll("[data-lang]").forEach(function (btn) {
      btn.setAttribute("aria-pressed", btn.getAttribute("data-lang") === lang ? "true" : "false");
    });
  }

  function setupReveal() {
    var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
    if (reduce || !("IntersectionObserver" in window)) return;
    var sections = document.querySelectorAll(".reveal");
    document.documentElement.classList.add("js-reveal");
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("is-visible");
          io.unobserve(entry.target);
        }
      });
    }, { threshold: 0.1 });
    sections.forEach(function (s) { io.observe(s); });
  }

  document.addEventListener("DOMContentLoaded", function () {
    applyLang(pickLang());

    document.querySelectorAll("[data-lang]").forEach(function (btn) {
      btn.addEventListener("click", function () {
        var lang = btn.getAttribute("data-lang");
        applyLang(lang);
        save(lang);
      });
    });

    setupReveal();
  });
})();
