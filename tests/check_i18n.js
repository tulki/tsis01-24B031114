// Usage: node tests/check_i18n.js
// Fails (exit 1) if kk/ru/en have different keys, a value is empty,
// or index.html uses a key (data-i18n or data-i18n-attr) that does not exist.
const fs = require("fs");
const path = require("path");

const root = path.join(__dirname, "..", "src");
global.window = {};
require(path.join(root, "js", "i18n.js"));
const dict = window.I18N;
const langs = ["kk", "ru", "en"];
const errors = [];

const reference = Object.keys(dict.en);
for (const lang of langs) {
  if (!dict[lang]) { errors.push(`language ${lang} is missing`); continue; }
  const keys = Object.keys(dict[lang]);
  reference.filter(k => !keys.includes(k)).forEach(k => errors.push(`${lang}: missing key ${k}`));
  keys.filter(k => !reference.includes(k)).forEach(k => errors.push(`${lang}: extra key ${k}`));
  keys.filter(k => !String(dict[lang][k]).trim()).forEach(k => errors.push(`${lang}: empty value for ${k}`));
}

const html = fs.readFileSync(path.join(root, "index.html"), "utf8");
const used = new Set();
for (const m of html.matchAll(/data-i18n="([^"]+)"/g)) used.add(m[1]);
for (const m of html.matchAll(/data-i18n-attr="([^"]+)"/g)) {
  m[1].split(";").forEach(pair => used.add(pair.split(":")[1].trim()));
}
[...used].filter(k => !reference.includes(k)).forEach(k => errors.push(`index.html uses unknown key ${k}`));
const unused = reference.filter(k => !used.has(k) && !k.startsWith("meta_"));

console.log(`languages: ${langs.join(", ")}; keys per language: ${reference.length}; keys used in HTML: ${used.size}`);
if (unused.length) console.log(`note: keys not used in HTML: ${unused.join(", ")}`);
if (errors.length) {
  console.log("FAIL");
  errors.forEach(e => console.log(" - " + e));
  process.exit(1);
}
console.log("PASS");
