# Prototype feedback (Prabu, 2026-12-30)
Overall: looks clean.
- Breadcrumbs. (done in prototype)
- A lesson spans several cards; check everything fits on screen. (done; long equations must wrap)
- Readable, formatted transcript on screen for browser users. (done; phone via "Read this card")
- Proper equations: author in LaTeX, render to MathML at build time (proposed; prototype uses hand-written MathML).
- Teaching style is a course-level setting (Prabu thinks); one style at first. (mocked)
- Define how questions are asked. Proposed: after each lesson, pick-one and typed answer, hint, unlimited retry. Awaiting Prabu.
- Later subjects: chemistry structures and animated electron movement. Keep visuals as a pluggable slide block type.

## Teacher editing (agreed 2026-12-30)
- Question types accepted: check per lesson + chapter test; pick-one or typed; hint, retry, solution after 2-3 tries; marked by code.
- No free-form WYSIWYG. Edit structured blocks (text, LaTeX equation, pause) with live preview; style is a course-level preset (text size, theme).
- AI assistant proposes a change to one block; teacher compares and accepts; same checks apply; goes through the provider module; needs a cost cap.
- Equations auto-fit the screen (desktop looked too big).
- If rich text is needed: Tiptap or Lexical (MIT), MathLive (MIT) for equations (npm licences checked 2026-12-30). TinyMCE and CKEditor have own licence files.
