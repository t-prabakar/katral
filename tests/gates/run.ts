// Fitness gates: check how the code is built. Run after `vite build`.
import { execFileSync } from 'node:child_process';
import { existsSync, readdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';
import { gzipSync } from 'node:zlib';

const failures: string[] = [];
const fail = (m: string) => void failures.push(m);
const files = (dir: string): string[] =>
	existsSync(dir) ? readdirSync(dir, { recursive: true, withFileTypes: true }).filter((e) => e.isFile()).map((e) => join(e.parentPath, e.name)) : [];
const git = (...args: string[]) => execFileSync('git', args, { encoding: 'utf8' });

// First-load JavaScript of the lesson page: at most 150 KB compressed.
const html = readFileSync('build/lessons/union-intro.html', 'utf8');
const scripts = new Set([...html.matchAll(/_app\/immutable\/[^"']+?\.js/g)].map((m) => m[0]));
const bytes = [...scripts].reduce((n, f) => n + gzipSync(readFileSync(join('build', f))).length, 0);
if (!scripts.size) fail('size: found no scripts to measure');
if (bytes > 150 * 1024) fail(`size: first-load JS is ${bytes} bytes`);

for (const f of files('src')) {
	const t = readFileSync(f, 'utf8');
	if (f.endsWith('.svelte') && /#[0-9a-f]{3,8}\b|\b(rgb|hsl)a?\(|\b\d+px\b/i.test(t.replace(/\{#\w+/g, ''))) fail(`tokens: raw colour or size in ${f}`);
	if (/\bconsole\./.test(t) && f !== 'src/lib/log.ts') fail(`logging: console used in ${f}`);
	if (/from '(zod|temml)'/.test(t) && f !== 'src/lib/lesson/schema.ts') fail(`bundle: build-only library imported in ${f}`);
	if (/lesson\/schema\.ts/.test(t) && !/import type[^;]+lesson\/schema\.ts/.test(t)) fail(`bundle: schema shipped by ${f}`);
}
for (const f of [...files('src'), ...files('scripts')])
	if (/api\.sarvam\.ai|SARVAM_API_KEY/.test(readFileSync(f, 'utf8')) && f !== 'scripts/lib/tts.ts') fail(`ai: provider used outside tts.ts: ${f}`);

const pkg = JSON.parse(readFileSync('package.json', 'utf8'));
const listed = readFileSync('docs/dependencies.md', 'utf8');
for (const [name, version] of Object.entries<string>({ ...pkg.dependencies, ...pkg.devDependencies })) {
	if (!listed.includes(name)) fail(`dependencies: ${name} has no reason in docs/dependencies.md`);
	if (!/^\d/.test(version)) fail(`dependencies: ${name} is not pinned`);
}

// Published lessons never change once they are on main.
let base = git('branch', '-a', '--list', 'origin/main').trim() ? 'origin/main' : 'main';
// On main itself, compare with the previous commit.
if (git('rev-parse', base) === git('rev-parse', 'HEAD')) base = 'HEAD^';
for (const line of git('diff', '--name-status', base, '--', 'static/lessons').split('\n'))
	if (/^[MDR].*\/v\d+\/lesson\.json$/.test(line)) fail(`published lesson changed: ${line}`);

// Tool and lesson content change separately, so it is always clear which one improved.
const changed = git('diff', '--name-only', base).split('\n');
const content = changed.find((f) => /^(content|static\/lessons)\//.test(f));
const tool = changed.find((f) => /^(src|scripts)\//.test(f));
if (content && tool) fail(`separation: one change touches lessons (${content}) and the tool (${tool})`);

for (const f of files('static/lessons').filter((f) => f.endsWith('lesson.json')))
	for (const card of JSON.parse(readFileSync(f, 'utf8')).cards)
		for (const p of card.phrases)
			if (!existsSync(join(f, '..', p.audio))) fail(`audio: ${p.id} has no file (${p.audio})`);

for (const f of git('ls-files', '-co', '--exclude-standard').split('\n').filter(Boolean)) {
	if (/(^|\/)\.env($|\.)/.test(f)) fail(`secret file: ${f}`);
	if (!/\.(m4a|png|html)$/.test(f) && existsSync(f) && /\bsk_[A-Za-z0-9_]{16,}|BEGIN [A-Z ]*PRIVATE KEY/.test(readFileSync(f, 'utf8'))) fail(`secret in ${f}`);
}

if (failures.length) {
	process.stderr.write(failures.join('\n') + '\n');
	process.exit(1);
}
process.stdout.write(`gates passed (first-load JS ${(bytes / 1024).toFixed(1)} KB compressed)\n`);
