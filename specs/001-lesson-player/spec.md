# Feature Specification: Lesson format and player

**Feature Branch**: `001-lesson-player` | **Created**: 2026-12-30 | **Status**: Draft
**Input**: Stories S2, A3 and the lesson format in the constitution (principle III). Look and feel: `prototype/katral-prototype.html`.

## User Scenarios & Testing

### Story 1 - Play a lesson (P1)
A student moves through a lesson's cards, hearing narration and seeing maths.
**Independent test**: open the sample lesson on a 360px screen.
1. Given a lesson, when the student presses play, then the card's phrases play in order with their pauses.
2. Given a card, when Next or Back is pressed, then that card shows and "Card n of m" is correct.
3. Given playback, when the student changes speed (0.8, 1, 1.2) or pauses, then it applies at once and resumes where it paused.
4. Given autoplay is on, when a card's audio ends, then the next card starts; when off, the student presses Next.
5. Given a long equation on a 360px screen, then it wraps or fits with no sideways scroll.

### Story 2 - Read instead of listen (P2)
1. Given any card, then everything spoken is available as formatted text (beside the card on wide screens, behind "Read this card" on phones).
2. Given a screen reader, then controls are named and each equation has a text description.

### Story 3 - Survive patchy internet (P2)
1. Given playback, then the next 2-3 phrases are already loading.
2. Given the connection drops, then loaded phrases keep playing, a plain message offers retry, and text stays readable.
3. Given the student leaves and returns, then the lesson reopens at the same card.

### Story 4 - A lesson is checkable data (P1, needed first)
1. Given a lesson file, when validated, then missing text, missing audio, duplicate IDs or maths symbols in spoken words are rejected with the phrase ID.
2. Given a published version, then no tool can overwrite it.

### Edge Cases
Empty card list; audio file missing or unsupported; browser blocks autoplay; very long phrase; 200% text size; unknown block type from a newer lesson (show a notice, keep playing).

## Requirements
- **FR-001**: A lesson MUST be: id, version, ordered cards; card: id, visual blocks, ordered phrases; phrase: id, spoken text, read text, pause after (none, short, long), audio file.
- **FR-002**: IDs MUST be permanent and unique; block types MUST be extensible without changing existing lessons.
- **FR-003**: Equations MUST be authored in LaTeX and delivered ready to display, with a text description.
- **FR-004**: Spoken text MUST contain no maths symbols.
- **FR-005**: The player MUST offer play, pause, replay phrase, next, back and speed, all usable by keyboard and touch.
- **FR-006**: The player MUST NOT call any AI service.
- **FR-007**: The player MUST keep the resume position on the device.
- **FR-008**: The player MUST highlight the read text of the phrase being spoken (phrase level, not word level).
- **FR-009**: The player MUST offer an "autoplay" switch, off by default and remembered on the device. When on, the next card starts after a short pause when audio ends, and stops at the last card. Next and Back always work.

### Key Entities
Lesson, Card, Visual block, Phrase, Audio file. Check questions are a separate feature.

## Success Criteria
- **SC-001**: On a slow mobile profile the first card is usable within 5 seconds.
- **SC-002**: A 10-minute lesson downloads about 5 MB.
- **SC-003**: First-load JavaScript is at most 150 KB compressed.
- **SC-004**: The automatic accessibility scan passes.

## Assumptions
- No sign-in, database or teacher editing here: the player reads a sample lesson from files.
- The sample lesson is chapter 1, "union of sets", written by us (no textbook text copied).
- Narration is Tamil with English maths terms; screen text is English.
