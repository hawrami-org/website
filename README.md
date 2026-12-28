# hawrami.org

Website and keyboard for the Hawrami language, in a 38-letter Latin alphabet:

> a ǎ b c d đ e ê f g ǧ h ħ i î j k l ł m n ň o p q r ř s š t u û v w x y z ž
>
> The roof marks a short vowel: u is long (dur), û is short (kûř). The very short vowel is usually not written (dł); î shows it when needed (dîł). There are no capital letters.

Astro static site in Hawrami (default, `/`), English (`/en/`), Sorani (`/ckb/`), Persian (`/fa/`) and Arabic (`/ar/`).

| What | Where |
|---|---|
| Page text | `src/i18n/*.json` |
| Letters, sounds and example words | `src/alphabet.ts` |
| Word pictures ([Noto Emoji](https://github.com/googlefonts/noto-emoji), Apache License 2.0) | `public/images/words/` |
| Voice recordings | `public/audio/` |
| Writing guide for AI agents, served at [/llms.txt](https://hawrami.org/llms.txt) | `public/llms.txt` |
| Key layout and double-press letters | `src/layout-rows.ts` |
| Double-press rule | `src/lib/typing.ts` |
| Android keyboard source (Keyman) | `keyboard/hewrami_latin/` |
| Keyboard download | `public/downloads/hewrami_latin.kmp` |
| Font download (Poppins with ǎ, ǧ, ħ added by `scripts/build-font.py`) | `public/downloads/HewramiPoppins.zip` |
| Printable alphabet, made by `scripts/print.py` | `public/downloads/print/` |

## Adding voices

Save a recording as `public/audio/<name>.mp3`, where the name is the word as you type it: `hheft.mp3` for ħeft, `ver.mp3` for ver. A play button then appears on that card. Cards without a recording show no button. Then run `python3 scripts/voices.py`: the forest on the homepage takes the shape of the word you tap.

## Commands

Needs Node 22.18 or newer.

```bash
npm install
npm run dev     # local site
npm test        # build, then check typing rules, alphabet, translations and links
```

To rebuild the Android keyboard after changing its source:

```bash
npx @keymanapp/kmc build keyboard/hewrami_latin
cp keyboard/hewrami_latin/build/hewrami_latin.kmp public/downloads/
```

## Deploy

Every push to `main` is tested and published to GitHub Pages by `.github/workflows/deploy-pages.yml`. The custom domain is set in the repository's Pages settings.

## License

The code is [MIT](LICENSE). The alphabet and texts are CC BY 4.0. The voice recordings are not free to reuse. Details: [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
