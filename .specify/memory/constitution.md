# Katral Constitution

Detail and reasons: `docs/layers.md`, `docs/constraints.md`, `docs/data-sharing.md`. Scope: `AGENTS.md`.

## Core Principles

### I. Protect children's data
No names or demographics; random IDs. Row-level security on every table, deny by default; school ID on every school-owned table. No student data to any AI. Kept 2 years or less. Never used to punish or rank.

### II. Cheap phone first
Works on a ~Rs 10,000 Android phone with patchy internet. First-load JavaScript at most 150 KB compressed (blocks merge). Route splitting; heavy libraries loaded just before use; next 2-3 audio phrases preloaded. A new dependency over 30 KB needs a written reason. No sideways scroll at 360px. WCAG 2.2 AA.

### III. The lesson format is the contract
Lesson > slides > phrases (words, pause, audio) + check questions. Permanent IDs; published versions never change; class versions store only changes; plain files independent of voice engine, framework, database. New block and question types must not break old lessons.

### IV. A person approves, code verifies
The textbook is the source. Nothing publishes without approval. Answers are checked by code or marked unverified.

### V. One door for each shared concern
AI calls, logging, formatting and the lesson schema each have exactly one module. AI results are cached; tests use a fake; spend is limited (Rs 200 per teacher per month). Logging allows only listed fields.

### VI. Pay nothing until production
Local Supabase for dev, free hosted tiers for prod. SvelteKit + TypeScript, Svelte 5 style only, no state library. Read current Svelte docs before writing Svelte.

## Fitness gates and tests
Gates check how the code is built; tests check what it does. A gate or test is added with the first code it governs. Broken gates and tests block merge; speed timings only warn. One `check` command runs them all; run it after every edit.

## Delivery
One branch, git worktree and PR per story. Until go-live, agents may commit, push and merge to main without asking; releases need Prabu. A second agent reviews each PR. At most 3 parallel agents, on separate files. Done = acceptance criteria met, checks pass, Prabu has seen it work.

## Governance
This file yields only to Prabu. Change it by PR, together with the matching decision doc.

**Version**: 1.0.0 | **Ratified**: 2026-12-30 | **Last Amended**: 2026-12-30
