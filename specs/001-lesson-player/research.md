# Decisions
- **SvelteKit 3, not 2** (3.0 released 2026-10-01). Config lives in the `sveltekit()` Vite plugin, no `svelte.config.js`; `$lib` is now `#lib`. Agents must read the v3 docs: their training is mostly v2.
- **TypeScript 6, not 7**: supported by both SvelteKit 3 and svelte-check today with less risk.
- **MathML at build time (Temml)**: no maths library on the phone. Rejected: KaTeX in the browser.
- **One audio file per phrase, pauses timed by the player** (short 350 ms, long 800 ms from the voice spike). Editing a pause needs no new audio. Risk: phones may delay timers when the screen locks; test on a real phone. Fallback: bake silence into files at build.
- **One reused audio element**, so iOS allows later plays after the first tap. Preload the next 3 files with retry.
- **AAC (.m4a, mono, ~48 kbps)**: plays on Android and iOS; 10 min is under 4 MB. Encode with `afconvert` on the Mac; ffmpeg is not installed. CI never regenerates audio.
- **Audio cached by hash** of text, voice and pace, so a phrase is paid for once.
- **Schema checked at build and in CI**, not on the phone.
- **Unchecked**: whether Sarvam's terms allow publishing generated audio in a public repository. Check before committing audio; otherwise keep it out of git.
