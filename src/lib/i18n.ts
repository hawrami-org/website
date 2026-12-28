import hac from "../i18n/hac.json";
import en from "../i18n/en.json";
import ckb from "../i18n/ckb.json";
import fa from "../i18n/fa.json";
import ar from "../i18n/ar.json";

export const texts = { hac, en, ckb, fa, ar };
export type Lang = keyof typeof texts;
export const defaultLang: Lang = "hac";

export const languages: Record<Lang, { name: string; dir: "ltr" | "rtl"; tag: string }> = {
  hac: { name: "hewrami", dir: "ltr", tag: "hac-Latn" },
  en: { name: "English", dir: "ltr", tag: "en" },
  ckb: { name: "کوردی", dir: "rtl", tag: "ckb" },
  fa: { name: "فارسی", dir: "rtl", tag: "fa" },
  ar: { name: "العربية", dir: "rtl", tag: "ar" },
};
export const langs = Object.keys(languages) as Lang[];

/** Hawrami lives at the root; every other language under its own code. */
export const href = (lang: Lang, page = "") =>
  `/${lang === defaultLang ? "" : `${lang}/`}${page ? `${page}/` : ""}`;

export const langPaths = () =>
  langs.map((lang) => ({ params: { lang: lang === defaultLang ? undefined : lang }, props: { lang } }));
