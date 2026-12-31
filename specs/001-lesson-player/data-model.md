# Data model
- **Lesson**: id, version (int), title, voice {provider, speaker, pace}, cards[] (at least 1)
- **Card**: id, title, blocks[], phrases[] (at least 1)
- **Block**: id, type; `equation` {latex, mathml, alt} or `text` {text}. Unknown type: notice, keep playing
- **Phrase**: id, spoken, read, pause (none|short|long), audio (path, filled by build)
IDs: unique in the lesson, never reused. Published `v<n>` is read-only; a fix is `v<n+1>`.
Device state: `katral:resume:<lessonId>` = {version, cardId}; `katral:autoplay` = boolean. If the card is gone, start at card 1.

## Player states
idle -> loading -> playing <-> paused; playing -> pausing (between phrases) -> playing | ended; any -> error -> retry.
On ended: if autoplay and not last card, wait 1.5 s, next card. Next, Back or pause cancels the wait.
