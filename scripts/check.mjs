// Checks the typing rules, the translations and every internal link in dist/.
import { existsSync, readFileSync, readdirSync } from "node:fs";
import { join } from "node:path";
import { expand, press } from "../src/lib/typing.ts";
import { pages as keyPages, special } from "../src/layout-rows.ts";

const { alphabet, slug } = await import("../src/alphabet.ts");
const errors = [];
const expect = (name, got, want) => { if (got !== want) errors.push(`${name}: got ${got}, expected ${want}`); };

const type = (keys) => [...keys].reduce((text, key) => {
  const joined = text ? press(text.at(-1), key) : null;
  return joined === null ? text + key : text.slice(0, -1) + joined;
}, "");
for (const [b, s] of Object.entries(special)) {
  const B = b.toUpperCase(), S = s.toUpperCase();
  for (const [keys, want] of [[b + b, s], [b + b + b, b + b], [B + B, S], [B + b, S], [B + b + b, B + b], [B + B + B, B + B]]) expect(keys, type(keys), want);
}
for (const [keys, want] of Object.entries({ hheft: "ħeft", aaeqll: "ǎeqł", edda: "eđa", rro: "řo", verve: "verve", ennaze: "eňaze", enne: "eňe", nnn: "nn" })) expect(keys, type(keys), want);

for (const [quick, full] of Object.entries({ knacee: "knacê", diill: "dîł", kuurr: "kûř", dur: "dur", hheft: "ħeft", ssewe: "šewe", ennaze: "eňaze", "Ssewe SSEWE": "Šewe ŠEWE", sss: "ss", "nane, šewe": "nane, šewe" })) expect(quick, expand(quick), full);
for (const l of alphabet) expect(l.word, expand(slug(l.word)), l.word);

const kmn = readFileSync("keyboard/hewrami_latin/source/hewrami_latin.kmn", "utf8");
for (const [b, s] of Object.entries(special)) if (!kmn.includes(`'${b}' + '${b}' > '${s}'`)) errors.push(`Android keyboard does not turn ${b}${b} into ${s}`);

expect("letters in the alphabet", alphabet.length, 38);
const known = new Set(alphabet.map((l) => l.letter));
for (const l of alphabet) {
  if (!l.word.includes(l.letter)) errors.push(`${l.word} does not show ${l.letter}`);
  if (!existsSync(`public/images/words/${slug(l.word)}.svg`)) errors.push(`${l.word} has no picture`);
  for (const c of l.word) if (!known.has(c)) errors.push(`${l.word} uses ${c}, which is not in the alphabet`);
}

// The guide for AI agents must list the same letters, sounds and words.
const llms = readFileSync("public/llms.txt", "utf8");
for (const l of alphabet) if (!llms.includes(`| ${l.letter} | ${l.arabic || "(not written)"} | /${l.ipa}/ | ${l.word} | ${l.script} |`)) errors.push(`llms.txt is out of step for ${l.letter}`);

const guide = [...readFileSync("src/pages/[...lang]/alphabet.astro", "utf8").matchAll(/\["([^"]+)", t\.mark/g)].map((m) => m[1]).join("");
expect("letters in the marks guide", [...guide].sort().join(""), Object.values(special).sort().join(""));

// The website and the phone keyboard must show the same keys.
const touch = JSON.parse(readFileSync("keyboard/hewrami_latin/source/hewrami_latin.keyman-touch-layout", "utf8")).phone.layer;
const plain = (rows) => rows.map((r) => r.filter((k) => [...k].length === 1).join("")).join(" ");
for (const [page, id] of [["letters", "default"], ["symbols", "numeric"]])
  expect(`${page} page`, plain(keyPages[page]), plain(touch.find((l) => l.id === id).row.map((r) => r.key.map((k) => k.text))));

const text = (f) => JSON.parse(readFileSync(join("src/i18n", f), "utf8"));
const keys = Object.keys(text("en.json")).sort().join();
for (const f of readdirSync("src/i18n")) if (Object.keys(text(f)).sort().join() !== keys) errors.push(`${f} has different keys from en.json`);

const names = new Set(alphabet.map((l) => `${slug(l.word)}.mp3`));
for (const f of readdirSync("public/audio")) if (f.endsWith(".mp3") && !names.has(f)) errors.push(`public/audio/${f} matches no word`);

const voices = JSON.parse(readFileSync("src/voices.json", "utf8"));
for (const f of readdirSync("public/audio")) if (f.endsWith(".mp3") && !voices[f.slice(0, -4)]) errors.push(`${f} is not in src/voices.json: run scripts/voices.py`);

// The printable sheets must be made from the current letters, words and translations.
const printed = JSON.parse(readFileSync("public/downloads/print/made-from.json", "utf8"));
for (const l of alphabet) if (printed[l.letter] !== [l.word, l.script, l.ipa, l.arabic, ...Object.values(l.gloss)].join("|")) errors.push(`The printable alphabet is out of step for ${l.letter}: run scripts/print.py`);

const pages = readdirSync("dist", { recursive: true }).filter((f) => f.endsWith(".html"));
let links = 0;
for (const page of pages) {
  for (const [, url] of readFileSync(join("dist", page), "utf8").matchAll(/(?:href|src)="(\/[^"#]*)/g)) {
    links++;
    if (!existsSync(join("dist", url.endsWith("/") ? `${url}index.html` : url))) errors.push(`${page} -> ${url}`);
  }
}
console.log(`${pages.length} pages, ${links} internal links checked`);
if (errors.length) { console.error(errors.join("\n")); process.exit(1); }
console.log("Typing rules, alphabet, translations and links are all fine.");
