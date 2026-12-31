# Implementation Plan: Lesson format and player

**Branch**: `001-lesson-player` | **Date**: 2026-12-30 | **Spec**: [spec.md](./spec.md)

## Summary
A static SvelteKit site that plays lessons stored as plain files. A build script turns authored source (text + LaTeX) into a published lesson (MathML + one audio file per phrase). No sign-in, database or server.

## Technical Context
- **Language**: TypeScript 6.0.x (strict), Node 24
- **Dependencies** (versions checked 2026-12-30, pin exactly): Svelte 5.64 (runes only), SvelteKit 3.7 + adapter-static 4.0, Vite 8. Build-time only: Temml 0.14 (LaTeX to MathML), Zod 4 (schema). Tests: Vitest 5, Playwright 1.66, @axe-core/playwright
- **Shipped to the phone**: Svelte and SvelteKit only; no maths or validation library
- **Storage**: lesson files under `static/lessons/`; resume point and autoplay in localStorage
- **Target**: Android Chrome on a ~Rs 10,000 phone, iOS Safari, desktop browsers
- **Performance**: first card within 5 s on slow mobile; first-load JS <= 150 KB compressed
- **Scale**: one sample lesson

## Constitution Check
| Principle | Status |
|---|---|
| I Children's data | Pass: none collected |
| II Cheap phone | Pass: size and width gates added here |
| III Lesson format | Pass: defined in `contracts/lesson-format.md` |
| IV Approval and verification | Pass: sample reviewed by Prabu in the PR; no questions yet |
| V One door | Pass: AI only in `scripts/lib/tts.ts`; logging and schema single modules |
| VI No cost | Pass: local only; audio generation uses free Sarvam credit |

## Structure
```text
content/<lessonId>/lesson.source.json   # authored
scripts/build-lesson.ts, lib/{tts,maths}.ts
static/lessons/<lessonId>/v<n>/         # published, never edited
src/lib/lesson/{schema.ts,types.ts}
src/lib/player/{player.svelte.ts,audio.ts,resume.ts}
src/lib/components/  src/lib/log.ts  src/lib/tokens.css
src/routes/  src/routes/lessons/[id]/
tests/{unit,e2e,gates}/
```

## Gates added with this code (`npm run check`)
Type and svelte-check; runes mode on; first-load JS size; new dependency over 30 KB needs a reason; no raw colours/sizes in components; no `console.` outside `log.ts`; no AI import outside `tts.ts`; published lesson folders unchanged against main; lesson validation; no sideways scroll at 360px; axe scan; secret scan. CI runs the same command.

## Not in this plan
Database, sign-in, teacher editing, check questions, hosting, service worker.
