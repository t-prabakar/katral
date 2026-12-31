# Spike: can Sarvam read maths aloud? (2026-12-30)

Bulbul v3, transcribed back with saaras:v3 (a proxy; Prabu to listen). Scripts in spikes/tts/.

| Clip | Heard back | Verdict |
|---|---|---|
| English, raw symbols | "AB equals X, XA aur XB..." | Fails: union, "belongs to", subset dropped |
| English, symbols in words | matches the text | Works |
| Tamil, raw symbols | union, minus, intersection missing | Fails |
| Tamil with English terms, in words | nearly all correct; letter "A" sometimes off | Likely works; needs a listen |

Design consequence: each segment stores on-screen maths and spoken narration separately.
Fitness gate: narration text must contain no maths symbols.

Key: ~/.config/katral/.env (SARVAM_API_KEY, the dev key).

Prabu listened (2026-12-30): very audible, more formal than classroom Tamil, fast for Tamil maths terms.
- Set pace at generation (bulbul `pace`, 0.8 sample made) and also give the student a speed control.
- Narration script should be written in colloquial classroom Tamil; the teacher edits it.
- Discount: https://www.sarvam.ai/educator-partner-programme (teachers and edtech presenters; up to 50%, per search summary; terms unchecked).

## Pauses (Prabu: matters more than speed)
Proposed rule for the ADR: narration is stored as phrases, each with a pause (none/short/long), not as one string.
Each phrase is synthesized separately and joined with silence (spikes/tts/pauses.py), so it does not depend on the voice engine.
AI proposes the breaks (subject rules, e.g. maths: pause between operand and operator); teacher previews and adjusts.
Status: sample 5 sent; Prabu to listen (check for choppiness).

Prabu (2026-12-30): sample 5 much better; accepted as the starting point, tweak later.
Remaining: "A union B" still runs together (it was one phrase). Break operand | operator | operand there too.
