# Dependencies
Every package needs a line here with the reason. None of these ship to the phone except Svelte and SvelteKit.
- svelte, @sveltejs/kit, @sveltejs/adapter-static, @sveltejs/vite-plugin-svelte, vite: the app and its static build
- typescript, svelte-check, @types/node: type checks
- temml: LaTeX to MathML at build time
- zod: lesson format checks at build time
- vitest, @playwright/test, @axe-core/playwright: tests and accessibility scan
