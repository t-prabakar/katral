# Math tutor

Multilingual maths learning app. v1 covers Tamil Nadu state board maths: 9th now, 10th next. No code until user stories and first ADRs are agreed.

## Decided
- Curated question bank, not AI-generated questions. Progress measured by repeated tests. Government curriculum.
- AI stays in teaching mode and never implies a child is bad at something. Several angles per lesson.
- Student data: minimal progress summary syncs to the server with consent; chat stays unsaved (docs/data-sharing.md). Replaces the earlier device-only rule. No Aadhaar, no demographics, no student-to-student chat.
- Sarvam AI for regional language and speech; local models where they save cost. Indian servers where possible.
- Spec Kit, ADRs, fitness gates. Open source.

## Proposed, not decided
- Board, class and syllabus as data. Check maths answers with code (SymPy). Defer portals and billing. v2 bridges to CBSE 11th.

Personal context is in CONTEXT.private.md, which git ignores. Keep it out of commits: this repo will be public.

## Vision (restated by Prabu 2026-12-30)
- All core subjects (maths, physics, ...), classes 6 to 12, across India, up to NEET-level exam prep. "math-tutor" is only the folder name.
- Course first, AI second: the student gets a ready course; an AI tutor (with Sarvam's help) answers questions on it.
- Cost is the main constraint. Do not rebuild what already exists: reuse open content, open source and public infrastructure.
- First course: 9th maths, state board.

## Depth rule (Prabu, 2026-12-30)
Teach to the depth of the student's textbook chapter, not the topic's full depth (e.g. sets and algebra go far beyond class 9). The book sets the boundary of each lesson and question bank.

App name (Prabu, 2026-12-30): Katral.

## Scope (locked by Prabu, 2026-12-30)
- Layers: syllabus -> vanilla course -> teacher's class version.
- Release 1: Prabu and Claude are admins; we build and publish courses. Teachers only tweak them.
- Later: teachers build their own courses with the same authoring tool. Keep board, class and syllabus as data.

## Commits (agreed by Prabu 2026-12-30; overrides the workspace "only when asked" rule for this repo's branches)
Agents may commit, push and merge to main without asking until Katral goes live with a real student (Prabu, 2026-12-30); guardrails get added then. Releases to production still need Prabu.
