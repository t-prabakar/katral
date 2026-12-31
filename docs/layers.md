# Design decisions, layer by layer (bottom up)
At each layer ask: security, privacy, cost, failure, accessibility.
Layers: 1 environments/infra, 2 data, 3 sign-in/roles, 4 application, 5 AI, 6 UI/accessibility (WCAG 2.2 AA proposed), 7 operations (logs, audit logs, alerts), 8 delivery (tests, fitness gates, releases).
Fitness gate = checks how it is built; test = checks what it does.
Sign-in proposal (decide at layer 3): Supabase Auth; Google for adults (name, email only); students ID + PIN, no social login.

## Layer 1 (agreed 2026-12-30)
- Two environments: dev (local Supabase on the Mac), prod (free hosted project, Mumbai). Staging later, if needed.
- Separate keys per environment (-dev / -prod) in ~/.config/katral/ and the host's secret store; never in git.
- Made-up data only in dev; never copy prod data down.
- Database changes only as migration files. Terraform for cloud setup from first deploy.
- Web hosting: static SvelteKit on Cloudflare Pages free tier (terms unchecked).
- Server-side AI calls: Supabase Edge Functions.
- Gates: no secrets in git; no prod address or key in code; no schema change outside migrations.
Open: where the Python SymPy check runs when a teacher edits (layer 4).

## Layer 2: data (agreed 2026-12-30)
- Records in the database; lesson text and audio as files. Random permanent IDs.
- Row-level security on every table, deny by default. Every school-owned record has a school ID.
- Weekly export to the Mac once real data exists, with a test restore.
- Student data kept 2 years (from creation, proposed reading), or deleted sooner on request. Applies to backups too.
- Lessons are unpublished, not deleted; published versions never overwritten.
- Gates: RLS on every table; school ID on every school-owned table.

## Layer 3: sign-in and roles (agreed 2026-12-30)
- Supabase Auth, invite only. Adults: Google (name, email). Admins: plus authenticator second step.
- Students: school-issued ID + 6-digit PIN, lockout on repeated wrong tries; teacher or school manager resets.
- Sign-out button and idle sign-out for shared phones.
- Roles: admin, school manager, teacher, student (parent later); one person may hold several.
- Gates: every page and server function declares allowed roles; checks on server and database, not only in the UI.

## Layer 4: application (agreed 2026-12-30)
- Server is truth; phone keeps resume point and unsent answers. Plain reads/saves direct with RLS; secrets and rules in server functions.
- One shared schema and formatting module; plain error messages; resent answers count once.
- TypeScript checker for choice, number, set; SymPy extra check at authoring. Unverifiable questions marked and teacher-confirmed.
- Gates: no date/maths formatting in pages; secret keys only in server functions.
- Proofs: 9th book has them (geometry), not chapter 1; 10th has trig identities (solution sites, unofficial). Question types must be pluggable. Later: order the steps / fill the gap, then typed steps via MathLive keypad checked step by step; paper + compare with model proof. Students never write LaTeX.

## Layer 5: AI (agreed 2026-12-30)
- One module, cached results, fake provider for tests.
- Vanilla courses drafted in Claude Code sessions on the Mac; voice is Sarvam; teacher assistant is a Sarvam text model after testing maths and Tamil (swappable; price/quality unchecked).
- Textbook chapter is the source; a person approves before publish. No student data to any AI.
- Prompts are versioned files; each lesson records the version.
- Teacher assistant limit: Rs 200 per teacher per month, stops at the limit.
- If AI is down, published lessons still play.
- Gates: AI only through the module, every call counted against a limit; AI code cannot read student tables; tests use the fake.

## Layer 6: screens and accessibility (agreed 2026-12-30)
- Simple Material-style, phone first; design tokens with course presets; own small components, Bits UI for menus/dialogs.
- Breadcrumbs on inner screens, bottom tabs for main areas.
- WCAG 2.2 AA; text to 200%; everything spoken readable; nothing by colour or sound alone.
- Equations fit or wrap, with screen-reader text. System fonts; light theme first.
- Every screen handles loading, empty, failed, offline.
- Gates: no raw colours/sizes in pages; automatic accessibility scan on every screen; no sideways scroll at 360px; first-load JS under 150 KB compressed (warn only, untested guess).
- Before real use: try a lesson with a phone screen reader.

## Layer 7: operations (agreed 2026-12-30)
- One logging module: time, random request ID, failure. No names, emails, answers, PINs, keys. Kept 30 days at most.
- Append-only audit table (IDs only), kept 3 years: publishing, account/role changes, PIN resets, viewing a student's detail, exports, deletions.
- Errors saved in our database; no outside tracker. Email alerts: spend limit, failed backup, error spike. Weekly health check.
- One-page leak plan: switch off access, find what was seen, tell the school.
- Gates: logging only through the module (no console.log); app cannot update/delete audit rows; every listed action writes a record.

## Layer 8: delivery (agreed 2026-12-30)
- Private GitHub repo; books, private notes, keys ignored. One branch and PR per story; main always works.
- Agents may commit, push and merge without asking until go-live (changed by Prabu 2026-12-30).
- Unit, database access and a few browser tests; GitHub Actions runs tests and gates on each PR.
- Broken rule blocks merge; size and speed warn for now.
- A second agent reviews each PR. 2-3 parallel agents at most, on separate files.
- Prod changes only when Prabu says, with rollback. Done = acceptance criteria, checks pass, Prabu has seen it work.

## Added to layer 8 (Prabu, 2026-12-30)
- Each agent or branch works in its own git worktree.

## Runtime quality (agreed 2026-12-30)
- Observability: request ID from browser to server to AI call; app version on every log; health page; counts of errors, slow requests, failed audio, AI spend.
- Debuggability: reproduce from a lesson ID + version and the request ID; private source maps; local run with fake AI and made-up data.
- Crashes: browser and server errors to our own database; queued while offline.
- Logging by allow-list of fields (safer than scrubbing); test that student data never appears. "This is wrong" is a pick-list, no free text.
- Loading: split by route; heavy libraries loaded only when needed, preloaded just before; next 2-3 audio phrases preloaded.
- Gates: first-load JS over 150 KB compressed blocks the merge; any new dependency over 30 KB needs a written reason; teacher-only code never in the student bundle. Speed timings warn only.

## Considered, not adopted (2026-12-30)
- Rattle (anthropics/rattle: verified Rust-like, x86-64 Linux only, research preview, unmaintained) and Blood (anomalyco/blood: pre-alpha, agent-oriented). Stay with TypeScript/SvelteKit.
- Borrow: one `check` command agents run after every edit; contracts as schema validation plus property tests on the answer checker.
