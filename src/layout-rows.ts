// The keys, and what a second press of each one gives.
// Keep in step with keyboard/hewrami_latin/source/hewrami_latin.kmn (npm run check compares them).
export const special: Record<string, string> = {
  a: "ǎ", e: "ê", i: "î", u: "û", s: "š", d: "đ", r: "ř", l: "ł", n: "ň", h: "ħ", g: "ǧ", z: "ž",
};

const bottom = (page: string) => [page, ",", "space", ".", "?", "enter"];

/** Two pages, as on the phone keyboard. There is no Shift, because Hawrami has no capitals. */
export const pages: Record<"letters" | "symbols", string[][]> = {
  letters: [
    [..."1234567890"],
    [..."qwertyuiop"],
    [..."asdfghjkl'"],
    [..."-zxcvbnm!", "back"],
    bottom("123"),
  ],
  symbols: [
    [..."1234567890"],
    [..."@#$%^&*_=+"],
    [...':;"/\\|~`«»'],
    [..."()[]{}<>", "back"],
    bottom("abc"),
  ],
};
