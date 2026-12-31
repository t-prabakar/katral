# Design constraints (being agreed one at a time; started 2026-12-30)
Test: constrain only what is costly to change later or protects a promise.

1. Agreed: design for a cheap (~Rs 10,000) Android phone and also a computer on broadband.
   Proposed limits (untested): web app, phone-first layout, first screen ~5 s on slow mobile data, compressed audio loaded ahead, no video.

2. Agreed: coping with patchy internet is enough (buffer ahead, retry, resume where stopped, test results saved on the phone and sent later). No full offline mode in release 1.

3. Agreed: lesson = slides > phrases (words, pause, audio) + check questions. Permanent IDs; class versions store only changes; published versions never change; plain files, independent of voice engine, framework and database.

4. Agreed: SvelteKit + TypeScript (Svelte 5 style only). Built-in state; no state library. Python only for the SymPy checker (proposed). Gates: pinned versions, type/Svelte checks, player and edit tests, page size limit, agents read current Svelte docs. Revisit React if agents struggle on the lesson player.

5. Agreed direction: pay nothing until production. Build on local Supabase (CLI + Colima, its own containers, not inside the app container). Use a free hosted project in a personal Free org when someone else needs access. Free limits (supabase.com/pricing, 2026-12-30): 2 projects, 500 MB DB, 1 GB files, 5 GB egress, pauses after 1 week idle. Keep our own export/backup. AWS/Terraform postponed.

6. Agreed: every AI provider call goes through one module; results cached so a phrase is never paid for twice; a fake provider for tests.

All constraint areas covered. Student data rules: data-sharing.md. Next: fitness gates.
