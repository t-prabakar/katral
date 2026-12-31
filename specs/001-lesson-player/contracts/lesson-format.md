# Published lesson: static/lessons/<id>/v<n>/lesson.json
```json
{"id":"union-intro","version":1,"title":"Union of sets",
 "voice":{"provider":"sarvam","speaker":"default","pace":0.9},
 "cards":[{"id":"c1","title":"What is a union?",
  "blocks":[{"id":"b1","type":"equation","latex":"A \\cup B","mathml":"<math>...</math>","alt":"A union B"}],
  "phrases":[{"id":"p1","spoken":"A union B என்பது,","read":"A union B is","pause":"short","audio":"audio/p1-3fa2.m4a"}]}]}
```
Source files are the same without `mathml` and `audio`. Build fails, naming the ID, on: missing text or audio, duplicate ID, maths symbols in `spoken`, invalid LaTeX, missing `alt`.
`static/lessons/index.json` lists id, title and latest version.
