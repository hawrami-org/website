import { special } from "./layout-rows.ts";

export interface Letter {
  letter: string;
  ipa: string;
  arabic: string;
  word: string;
  script: string;
  gloss: { en: string; ckb: string; fa: string; ar: string };
}

const l = (letter: string, ipa: string, arabic: string, word: string, script: string, en: string, ckb: string, fa: string, ar: string): Letter =>
  ({ letter, ipa, arabic, word, script, gloss: { en, ckb, fa, ar } });

export const alphabet: Letter[] = [
  l("a", "aː", "ا", "awi", "ئاوی", "water", "ئاو", "آب", "ماء"),
  l("ǎ", "ʕ", "ع", "ǎeqł", "عەقڵ", "mind", "عەقڵ", "عقل", "عقل"),
  l("b", "b", "ب", "bra", "برا", "brother", "برا", "برادر", "أخ"),
  l("c", "tʃ", "چ", "cem", "چەم", "eye", "چاو", "چشم", "عين"),
  l("d", "d", "د", "des", "دەس", "hand", "دەست", "دست", "يد"),
  l("đ", "ð̞ˠ", "ڎ", "eđa", "ئەڎا", "mother", "دایک", "مادر", "أم"),
  l("e", "ɛ ~ a", "ە", "wer", "وەر", "sun; front", "خۆر؛ پێش", "خورشید؛ جلو", "شمس؛ أمام"),
  l("ê", "e", "ێ", "yerê", "یەرێ", "three", "سێ", "سه", "ثلاثة"),
  l("f", "f", "ف", "fre", "فرە", "many", "زۆر", "زیاد", "كثير"),
  l("g", "ɡ", "گ", "goš", "گۆش", "ear", "گوێ", "گوش", "أذن"),
  l("ǧ", "ɣ", "غ", "ǧezeł", "غەزەڵ", "ghazal, love poem", "غەزەل", "غزل", "غزل"),
  l("h", "h", "ه", "hic", "هیچ", "nothing", "هیچ", "هیچ", "لا شيء"),
  l("ħ", "ħ", "ح", "ħeft", "حەفت", "seven", "حەوت", "هفت", "سبعة"),
  l("i", "iː", "ی", "ženi", "ژەنی", "woman", "ژن", "زن", "امرأة"),
  // The very short vowel: everyday spelling leaves it out (dł), and Arabic script has no letter for it.
  l("î", "ɪ", "", "dîł", "دڵ", "heart", "دڵ", "دل", "قلب"),
  l("j", "dʒ", "ج", "jar", "جار", "time, occasion", "جار", "بار، دفعه", "مرّة"),
  l("k", "k", "ک", "knacê", "کناچێ", "girl", "کچ", "دختر", "فتاة"),
  l("l", "l", "ل", "la", "لا", "side", "لا", "کنار", "جانب"),
  l("ł", "ɫ", "ڵ", "sał", "ساڵ", "year", "ساڵ", "سال", "سنة"),
  l("m", "m", "م", "mar", "مار", "snake", "مار", "مار", "ثعبان"),
  l("n", "n", "ن", "nane", "نانە", "bread", "نان", "نان", "خبز"),
  l("ň", "nˠː", "نن", "eňaze", "ئەننازە", "measure", "ئەندازە", "اندازه", "قياس"),
  l("o", "oː", "ۆ", "to", "تۆ", "you", "تۆ", "تو", "أنت"),
  l("p", "p", "پ", "pa", "پا", "foot", "پێ", "پا", "قدم"),
  l("q", "q", "ق", "qsê", "قسێ", "talk", "قسە", "حرف، گفت‌وگو", "كلام"),
  l("r", "ɾ", "ر", "kar", "کار", "work", "کار", "کار", "عمل"),
  l("ř", "r", "ڕ", "řo", "ڕۆ", "day", "ڕۆژ", "روز", "يوم"),
  l("s", "s", "س", "sere", "سەرە", "head", "سەر", "سر", "رأس"),
  l("š", "ʃ", "ش", "šewe", "شەوە", "night", "شەو", "شب", "ليل"),
  l("t", "t", "ت", "taš", "تاش", "rock", "تاشەبەرد", "صخره", "صخرة"),
  l("u", "uː", "وو", "dur", "دوور", "far", "دوور", "دور", "بعيد"),
  l("û", "ʊ", "و", "kûř", "کوڕ", "boy", "کوڕ", "پسر", "ولد"),
  l("v", "v", "ڤ", "ver", "ڤەر", "sun, in some accents", "خۆر، لە هەندێک شێوەزاردا", "خورشید، در بعضی لهجه‌ها", "شمس، في بعض اللهجات"),
  l("w", "w", "و", "waran", "واران", "rain", "باران", "باران", "مطر"),
  l("x", "x", "خ", "xas", "خاس", "good", "باش", "خوب", "جيّد"),
  l("y", "j", "ی", "yane", "یانە", "house", "ماڵ", "خانه", "بيت"),
  l("z", "z", "ز", "zwan", "زوان", "tongue, language", "زمان", "زبان", "لسان"),
  l("ž", "ʒ", "ژ", "žir", "ژیر", "clever", "زیرەک", "باهوش", "ذكي"),
];

const typed = new Map(Object.entries(special).map(([base, mark]) => [mark, base + base]));
/** Plain file and link name: the keys you press to type it, so ħewt is "hhewt". */
export const slug = (text: string) => [...text].map((c) => typed.get(c) ?? c).join("");
export const vowels = new Set([..."aeêiîouû"]);

const sounds = new Map(alphabet.map((l) => [l.letter, l.ipa.split(" ~ ")[0]]));
/** Broad phonetics of a word, one sound per letter: eđa is ["ɛ", "ð̞ˠ", "aː"]. */
export const phonetics = (word: string) => [...word].map((c) => sounds.get(c) ?? c);
