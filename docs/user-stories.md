# Katral user stories (v2, 2026-12-30)

Scope is locked in AGENTS.md. Test content: class 9 maths, chapter 1.

## Release 1

### Admin (Prabu and Claude)
- A1 Set up a course from a syllabus: board, class, subject, chapters in order.
- A2 For a lesson, say what it must teach and to what depth (the textbook sets the limit).
- A3 Generate a draft once: phrases with pauses, narration in words, on-screen maths, visuals, check questions.
- A4 Preview, edit and regenerate only the changed part.
- A5 Automatic checks before publish: answers verified, no maths symbols in narration, nothing missing.
- A6 Approve, publish and unpublish the vanilla course.
- A7 Add a teacher; see what generation has cost.

### Teacher
- T1 Take a vanilla course for my class and use it unchanged.
- T2 Edit the wording and pauses of a phrase; preview it.
- T3 Switch narration language or speed.
- T4 Replace an example; add or remove a check question.
- T5 Hide or reorder lessons.
- T6 Publish my class version (same checks as A5) and add students with a join code.
- T7 See attempts, hints used and struggles by question and topic (docs/data-sharing.md).

### Student
- S1 Join with a code, see my lessons and resume where I stopped.
- S2 Play a lesson with captions; pause, replay a phrase, change speed.
- S3 Take a check or test, repeat it, see my own progress.
- S4 Press "this is wrong" on anything; it reaches the teacher and admin. (proposed)

## Later
- Parent: child's progress by topic; consent and deletion (consent is needed before real students other than the first).
- Student: AI doubt chat (blocked on docs/backlog.md child safety).
- Teacher: build own courses, new visuals, own textbook, course-wide style, own Sarvam key, keep tweaks when vanilla updates.
- Downloads for weak internet, notifications, school admin, billing.

## Open
- Decided: release 1 narrates in Tamil with English maths terms; on-screen text in English.
- Who checks the Tamil narration (suggested: Prabu).

## School manager (added by Prabu 2026-12-30, release 1)
- M1 Set up the school.
- M2 Add and remove teachers.
- M3 Add students (random ID and join code; the school keeps the name list outside the app) and put them in classes.
First school: Prabu's test school, one teacher (Prabu), one student.

## Added after prototype review (agreed 2026-12-30)
- T9 Ask an AI assistant to change a block; compare before and after; accept or reject.
- T10 Set course style (text size, theme) from presets.
- S5 After 2-3 wrong tries, see the worked solution.
