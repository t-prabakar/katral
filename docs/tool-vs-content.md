# Tool and content (Prabu, 2026-12-30)
- **Tool**: the app and build (src, scripts, tests). Changes how lessons are made or played.
- **Content**: lessons (content/, static/lessons/). Changes what is taught and how it is explained.
- A better explanation is a content change, never a new button.
- One change never touches both (a fitness gate). If a lesson needs something the tool cannot do, change the tool first, on its own branch.

## Hosting (not deployed yet)
Cloudflare Workers static assets (`wrangler.jsonc`). Upload from the machine that holds the audio: `npm run build && npx wrangler deploy`. Releases need Prabu. Review https://www.cloudflare.com/terms/ before first upload; a new version applies from 2027-01-15.
