// npm run lesson:build -- <lessonId> [--fake]
import { execFileSync } from 'node:child_process';
import { existsSync, mkdirSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
import { problems, sourceLesson } from '../src/lib/lesson/schema.ts';
import { toMathML } from './lib/maths.ts';
import { audioName, speak } from './lib/tts.ts';

const out = (msg: string) => process.stdout.write(msg + '\n');
const [id, ...flags] = process.argv.slice(2);
const fake = flags.includes('--fake');
if (!id) throw new Error('usage: lesson:build -- <lessonId> [--fake]');

const source: unknown = JSON.parse(readFileSync(`content/${id}/lesson.source.json`, 'utf8'));
const found = problems(source);
if (found.length) throw new Error(found.join('\n'));
const lesson = sourceLesson.parse(source);

const dir = `static/lessons/${lesson.id}/v${lesson.version}`;
mkdirSync(join(dir, 'audio'), { recursive: true });
const published = structuredClone(lesson) as unknown as { cards: { blocks: Record<string, unknown>[]; phrases: Record<string, unknown>[] }[] };
// Listing hints live in the index, not in the published lesson.
delete (published as { sample?: boolean }).sample;

for (const [i, card] of lesson.cards.entries()) {
	for (const [j, b] of card.blocks.entries())
		if (b.type === 'equation') published.cards[i].blocks[j].mathml = toMathML(b.latex as string);
	for (const [j, p] of card.phrases.entries()) {
		const file = `audio/${audioName(p.id, p.spoken, lesson.voice)}`;
		published.cards[i].phrases[j].audio = file;
		// Real narration is never regenerated; only missing or silent placeholder files are written.
		const have = existsSync(join(dir, file)) && readFileSync(join(dir, file));
		if (!have || (!fake && have.equals(readFileSync('tests/fixtures/silence.m4a')))) await speak(p.id, p.spoken, lesson.voice, join(dir, file), fake);
	}
}

const json = JSON.stringify(published, null, '\t') + '\n';
const target = join(dir, 'lesson.json');
const released = () => {
	try {
		execFileSync('git', ['cat-file', '-e', `main:${target}`], { stdio: 'ignore' });
		return true;
	} catch {
		return false;
	}
};
if (existsSync(target) && readFileSync(target, 'utf8') !== json && (!flags.includes('--draft') || released()))
	throw new Error(`${target} is already published; raise "version" (or pass --draft before first release)`);
writeFileSync(target, json);

const indexPath = 'static/lessons/index.json';
const index: { id: string; title: string; version: number }[] = existsSync(indexPath) ? JSON.parse(readFileSync(indexPath, 'utf8')) : [];
const entry = { id: lesson.id, title: lesson.title, version: lesson.version, ...(lesson.variantOf && { variantOf: lesson.variantOf }), ...(lesson.sample && { sample: true }) };
const at = index.findIndex((e) => e.id === lesson.id);
if (at < 0) index.push(entry);
else index[at] = entry;
writeFileSync(indexPath, JSON.stringify(index, null, '\t') + '\n');
out(`built ${target}${fake ? ' (silent audio)' : ''}`);
