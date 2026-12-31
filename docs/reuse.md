# What we can reuse (researched 2026-12-30)

Not legal advice. "Checked" = read on the publisher's or project's own page or API. "Unverified" = search summary, secondary source, or background knowledge.

## Recommendation

**Reuse**
- Syllabus and chapter order from the TN class 9 book, as a list of topics. Do not copy its text, figures or exercises.
- [OATutor](https://github.com/CAHLR/OATutor) ideas and its problem/hint/step JSON format (code MIT). Borrow, or fork after a one-day spike.
- [SymPy](https://www.sympy.org) for answer checking.
- AI4Bharat open models where licences allow ([IndicTrans2](https://huggingface.co/ai4bharat/indictrans2-en-indic-1B), MIT), with Sarvam for speech and doubts.
- DIKSHA items only one at a time, where the item's own licence says CC BY (or NC, if we stay free).

**Build**
- A small web app: lesson, curated questions, repeat tests, on-device progress, "ask a doubt" grounded in the current lesson.
- Our own lessons and question bank for TN class 9, AI-drafted and human-reviewed. This is the main work. We found no ready open set for it.
- A licence and source field on every content item. Keep content in a separate folder or repo from code, with its own licence.

**Do not** adopt Sunbird or Moodle for v1. They are platforms to operate, not a tutor.

## Biggest licensing risk

**Assuming that free government content is open content.**
1. TN textbooks: we found no open licence. Treat them as all rights reserved until SCERT or the Textbook Corporation says otherwise in writing.
2. NCERT: DIKSHA's [About page](https://diksha.gov.in/about-us/) says NCERT books are CC BY-NC-ND (checked). NCERT's online textbook terms reportedly prohibit republication and hosting (unverified). ND bars adapting or translating; do not ingest either way without written permission.
3. **School-paid breaks NC.** Khan Academy says use inside a paid offering is not non-commercial ([help article](https://support.khanacademy.org/hc/en-us/articles/202262954), checked). Assume other NC content is equally unsafe in a paid app.

So: if a school might ever pay, use only CC BY, CC0 or our own content.

Still open: whether feeding textbooks to a model for retrieval or drafting is permitted. Do not assume it is.

## Content and question banks

| Source | Licence | Free app | School-paid app | Status / use |
|---|---|---|---|---|
| TN SCERT textbooks ([TN textbook corp](https://textbookcorp.tn.gov.in/)) | None found; corp site says "All rights reserved" (that notice covers the site) | No, without permission | No | Book licence unverified. Link to it; follow its topic order |
| NCERT textbooks ([ncert.nic.in](https://ncert.nic.in/textbook.php)) | Copyright; CC BY-NC-ND per DIKSHA About page | Link only | No | Conflicting terms; [NCERT warning on reproduction](https://newsonair.gov.in/the-ncert-issues-advisory-warning-against-copyright-infringement) (unverified) |
| DIKSHA items | Per item. About page: "all the resources" CC BY-NC-SA. [Sunbird doc](https://project-sunbird.atlassian.net/wiki/spaces/PRD/pages/1053491208/Licensing+and+Attribution+on+DIKSHA): new content defaults to CC BY 4.0; YouTube items differ | Yes if the item is CC BY, or NC terms are met | Only items clearly CC BY | Both checked, and they conflict. No bulk reuse. Full terms of use not read |
| Khan Academy | [CC BY-NC-SA](https://support.khanacademy.org/hc/en-us/articles/202262954), some partner content excluded | Yes, with attribution, "free at khanacademy.org" notice before any login, share-alike | **No** | Checked. Platform itself not licensable. US alignment. AI-use terms not checked |
| [OATutor-Content](https://github.com/CAHLR/OATutor-Content) | README: CC BY 4.0 (checked) | Yes | Yes, after per-item check | Algebra, statistics, calculus; not TN-aligned. Some source OpenStax books may be NC (unverified) |
| NEET / board past papers, coaching banks | Not researched | Assume no | Assume no | Check before the NEET phase |

## Software

Licence and last push checked via the GitHub API on 2026-12-30. Fit is our judgment from general knowledge.

| Project | Licence | Last push | Fit |
|---|---|---|---|
| [OATutor](https://github.com/CAHLR/OATutor) | MIT | Dec 2026 | **Best fit to borrow**: step-wise hints, mastery tracking, lightweight React. No LLM chat or Tamil as we need it (unverified) |
| [Kolibri](https://github.com/learningequality/kolibri) | MIT | Dec 2026 | Strong offline delivery of content channels. Consider if internet is poor; adding an AI tutor is extra work |
| [Oppia](https://github.com/oppia/oppia) | Apache-2.0 | Dec 2026 | Good interactive lesson design to study; heavy to self-host |
| [DeepTutor](https://github.com/HKUDS/DeepTutor) | Apache-2.0 | Dec 2026 | Document-grounded LLM tutor. Study it; likely too broad and token-hungry for a child and $1000/year |
| [Moodle](https://github.com/moodle/moodle) | GPL-3.0 | Dec 2026 | Mature LMS; more than we need. Revisit for school admin |
| [Sunbird Ed](https://github.com/Sunbird-Ed) | MIT | portal: Feb 2026 | Powers DIKSHA; many services, too costly to run alone |

## Public infrastructure

| What | Finding | Use |
|---|---|---|
| [Bodhan AI / Bharat EduAI Stack](https://www.theweek.in/news/sci-tech/2026/09/04/new-multi-lingual-ai-stack-from-iit-madras-aims-to-personalise-education-across-indian-languages.html) (IIT Madras) | Four Indic models: transcribe, speak, translate, OCR. Reported open-weight with hosted APIs (unverified). On [Hugging Face](https://huggingface.co/bodhan-ai) all are tagged `license:other` and access is gated (checked) | Watch. Licence, API access, price and limits unknown. Do not depend on it in v1 |
| [AI4Bharat models](https://huggingface.co/ai4bharat) | Many MIT; some non-commercial (e.g. indic-seamless, CC BY-NC) (checked) | Local translation/speech to save cost; check each model |
| DIKSHA | Content platform on Sunbird (MIT) | Link out; per-item reuse |
| Sarvam AI | Commercial API; not re-researched here | Doubts and speech. Price it before design is fixed |

## Tutor design worth copying (all from secondary summaries, unverified)

| Finding | Source | What we do |
|---|---|---|
| Unrestricted GPT-4 raised practice scores but lowered later unaided exam scores; a hints-only version largely removed the harm (about 1,000 high-school maths students) | Bastani et al., via [Edutopia](https://www.edutopia.org/article/ai-tutors-work-guardrails/) | Hints and next step first; test without AI |
| A research-designed tutor beat in-class active learning on learning per time (undergraduate physics, N=194) | [Kestin et al.](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/) | Give the model the worked solution; one step at a time; short replies |
| Supervised AI tutor did at least as well as human tutors (ages 13-15, N=165) | [LearnLM UK trial](https://arxiv.org/pdf/2512.23633) | Human review of chats; not proof for unsupervised use |
| Students disengaged when the tutor only asked questions back | [KQED on Khanmigo](https://www.kqed.org/mindshift/66662/students-didnt-get-answers-from-khanmigo-they-didnt-want-its-questions-either) | Offer a worked example after a real attempt; do not stonewall |

Cost habits (our proposal): pre-write hints and explanations once, cache common doubts, call the model only for free-form questions, cap daily use.

## Next checks
1. Email SCERT / TN Textbook Corporation asking for reuse permission (needs Prabu's approval to send).
2. Read the copyright page inside the class 9 maths book.
3. Read DIKSHA's full terms, Bodhan's model licence, and Sarvam pricing.
