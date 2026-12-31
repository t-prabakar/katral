# Child safety in the AI doubt chat: research (2026-12-30)

Not legal advice. Tags: [P] primary or official page, seen via fetch or search extract; [S] secondary;
[M] from model memory, not checked today. Verify quotes against the Gazette before relying on them.

## 1. What others do

| | Min age | Who reads messages | Detection | Shown to user | Reports to |
|---|---|---|---|---|---|
| Udemy | 18 [S][1]; summaries conflict | May monitor, no duty to [S][1] | Not found | Report-abuse pages [P][2] | Not found |
| Facebook/Instagram | 13 [M] | Staff review reported or flagged content; encrypted chats only if reported [M] | Automated CSAM detection [P][3] | Helpline prompts on self-harm terms [M] | NCMEC; in Sep 2026 agreed to report to India's I4C portal [P][3][S][4] |
| Khanmigo | Not found | Linked adult (teacher, parent; admins if added) can read flagged chats [P][5] | Automated moderation flags, incl. self-harm [P][5] | Not found | Email/in-app alert to adults [P][5]; authorities: not found |
| ChatGPT | 13+, teen mode under 18 [S][6] | Parents not by default; trained staff see flagged cases [P][7] | Automated + human review [P][7] | Not checked | Parents alerted on serious self-harm signs; police for threats to others [P][8] |

- Khan pages were seen only as search extracts (direct fetch refused).
- Pattern: services that keep and read chats act on what they see. None checked combines child users, free-text AI chat and "nothing stored, nobody told". That is a gap in this search, not proof none does.
- Udemy is a weak comparison: adults only. Facebook is user-to-user with a company that reads flagged content.

## 2. India

### POCSO (sexual offences against anyone under 18)
- s.19(1) [S][9]: "any person (including the child)" with "apprehension that an offence ... is likely to be committed" or "knowledge that such an offence has been committed" shall inform the Special Juvenile Police Unit or local police.
- s.21(1) [S][9]: failure to report: up to 6 months, fine, or both. s.21(2): person in charge of a company or institution failing to report an offence by a subordinate: up to 1 year and fine. s.21(3): 21(1) does not apply to a child.
- Companies: "person" normally includes a company [M]. s.21(2) is about subordinates' offences; a user's disclosure about a relative falls under 19(1)/21(1), for whoever knows.
- Knowledge: the Supreme Court in AAA v Linda Sema (July 2026) addressed it [S][10], but I could not read the judgment. **A lawyer should read this first.**
- Automated systems: I found nothing saying software "knowing" counts. Unsettled. My inference: risk is low if no human can ever see the message, and rises sharply once it is stored, flagged, logged or emailed to anyone on our side.
- s.20 puts an extra duty on media, studios, clubs and others who come across exploitative material [S][9]. POCSO Rules 2020 r.11 extends reporting of child sexual abuse material [M]. Relevant if uploads are ever allowed.

### IT Act and Intermediary Rules 2021 (amended Feb 2026)
- r.3(1)(b): reasonable efforts to stop users hosting content harmful to children [S][11]. Takedown duty on "actual knowledge" means court order or government intimation [S][11]; this does not replace POCSO reporting.
- 2026 amendment: users must be told that POCSO-type violations are reportable; one reading says no new reporting duty [S][12].
- Whether a school app with a private AI chat is an "intermediary" for the AI's own replies is unsettled.

### DPDP Act and Rules 2025
- Child means under 18; verifiable parental consent needed, and limits on tracking (s.9) [M].
- Fourth Schedule: s.9(1) and (3) do not apply to an educational institution's tracking/behavioural monitoring for its educational activities or enrolled children's safety; also a purpose exemption for keeping harmful content from a child [P-copy][13].
- Unsettled: whether a vendor app (not the school) can use the school exemption. It does not remove other duties (security, notice).
- Commencement 13 May 2027 for these duties: from earlier research, not re-verified.

### Physical punishment and RTE
- RTE s.17 [M]: no child shall be subjected to physical punishment or mental harassment; contravention leads to disciplinary action under service rules. It places no reporting duty on an app that I know of. JJ Act s.75 (cruelty to a child) may also apply [M].
- Self-harm and non-sexual abuse fall outside POCSO. No general reporting duty on a private app is known to me [M, unconfirmed].

## 3. Options

| Option | For | Against |
|---|---|---|
| A. No free text: doubt picked from buttons per segment | No disclosures can arise; little legal exposure; no moderation | Weak help for real doubts |
| B. Free text, not stored; fixed safety card on detection; nobody told | Matches current rule 8; private; small to build | No one can help unless child acts; missed/false detections; s.19 position unconfirmed |
| C. Keep flagged messages; trained adult reviews and reports | Closest to Khan/ChatGPT; a real person can act | Creates knowledge and a duty to report; needs staff, speed, records, Tamil/English skill |
| D. Auto-alert teacher or parent | Cheap, no staff of ours | The adult may be the abuser; false alarms from kids testing; recipient still bound by s.19 |

**Suggested:** release 1 without chat (already planned). Pilot chat as B, only after a lawyer answers the questions below; A is the fallback if the answer is bad.

If B, also:
1. Say it plainly on screen: "No person reads this chat. If you are in danger, tell a trusted adult or call 1098 / 112." Never promise the AI will get help; never imply it is a person.
2. Fixed text, not AI-written; for self-harm too. The AI then stops that topic, without questioning.
3. Check the whole chain for "not stored": our logs, crash reports and the AI provider's retention and abuse monitoring. A provider may keep or review messages under its own terms.
4. Always-visible help button, so help does not depend on detection.
5. A manual "tell us about a problem" channel creates real knowledge: have a named person and a reporting procedure ready for it. The same applies to anything a teacher or founder hears offline.

## Questions for a lawyer
- Does s.19 apply to a company whose software processes a disclosure that no human sees?
- Is deliberately not storing or reading a risk ("wilful blindness")?
- Do s.21(2) or school policies put duties on the school for our chat?
- Are we an intermediary, a processor for the school, or a data fiduciary ourselves?

Not covered: CBSE/Tamil Nadu school safety circulars, other countries' law, Character.AI and similar products.

## Sources
[1]: https://conductatlas.com/platform/udemy/udemy-terms-of-use/
[2]: https://support.udemy.com/hc/en-us/sections/206457327-Trust-Safety-general
[3]: https://about.fb.com/news/2026/10/measures-weve-put-in-place-to-fight-child-exploitation/
[4]: https://www.deccanherald.com/india/meta-to-report-child-safety-cases-to-cybercrime-portal-2-4147263
[5]: https://support.khanacademy.org/hc/en-us/articles/46963145054861-Why-was-my-conversation-with-Khanmigo-flagged
[6]: https://techcrunch.com/2025/12/19/openai-adds-new-teen-safety-rules-to-models-as-lawmakers-weigh-ai-standards-for-minors/
[7]: https://openai.com/index/why-teens-deserve-access-safe-ai
[8]: https://cdn.openai.com/pdf/OAI%20Teen%20Safety%20Blueprint.pdf
[9]: https://vidhijudicial.com/sec-19-to-23-chapter-v-(procedure-for-reporting-of-cases)-the-protection-of-children-from-sexual-offences-act,-2012.html
[10]: https://www.livelaw.in/pdf_upload/2026/07/20/2026-livelaw-sc-659-aaa-v-linda-sema-9-jul-2026-687971.pdf
[11]: https://chambers.com/articles/is-meta-still-just-an-intermediary-why-india-is-rethinking-safe-harbour
[12]: https://mondaq.com/india/media-entertainment-law/1752466/safe-harbour-and-ai-the-2026-intermediary-guidelines-amendment
[13]: https://www.dpdpa.com/schedule/schedule4.html
