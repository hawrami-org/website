import { special } from "../layout-rows.ts";

/**
 * Given the character before the cursor and the one just pressed, returns the text
 * that replaces the earlier character, or null when the press is typed as it is.
 * Second press: ss -> š. Third press: šs -> ss.
 */
export function press(before: string, key: string): string | null {
  const base = key.toLowerCase();
  const mark = special[base];
  if (!mark) return null;
  if (before === base && key === base) return mark;
  if (before === base.toUpperCase()) return mark.toUpperCase();
  if (before === mark && key === base) return base + base;
  if (before === mark.toUpperCase()) return base.toUpperCase() + key;
  return null;
}

const doubled = new RegExp(`([${Object.keys(special).join("")}])\\1{1,2}`, "gi");

/** Turns the quick spelling into the full one: knacee -> knacê, and a tripled letter into a plain double. */
export const expand = (text: string) =>
  text.replace(doubled, (run) => {
    const mark = special[run[0].toLowerCase()];
    if (run.length === 3) return run.slice(0, 2);
    return run[0] === run[0].toLowerCase() ? mark : mark.toUpperCase();
  });
