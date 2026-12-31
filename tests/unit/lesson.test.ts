import { readFileSync } from 'node:fs';
import { expect, test } from 'vitest';
import { problems, publishedLesson } from '../../src/lib/lesson/schema.ts';

const source = () => JSON.parse(readFileSync('content/union-intro/lesson.source.json', 'utf8'));

test('the sample lesson and its published form are valid', () => {
	expect(problems(source())).toEqual([]);
	expect(problems(JSON.parse(readFileSync('static/lessons/union-intro/v1/lesson.json', 'utf8')), publishedLesson)).toEqual([]);
});
test('names the phrase with a maths symbol in spoken text', () => {
	const l = source();
	l.cards[0].phrases[0].spoken = 'A ∪ B';
	expect(problems(l)).toEqual(['phrase p1: maths symbol in spoken text']);
});
test('rejects a duplicate id, missing text and an equation without alt text', () => {
	const dup = source();
	dup.cards[1].phrases[0].id = 'p1';
	expect(problems(dup)).toContain('duplicate id p1');
	const empty = source();
	empty.cards[0].phrases[0].read = ' ';
	expect(problems(empty)).not.toEqual([]);
	const noAlt = source();
	delete noAlt.cards[0].blocks[0].alt;
	expect(problems(noAlt).join()).toContain('b1: missing alt');
});
test('accepts a block type it does not know', () => {
	const l = source();
	l.cards[0].blocks.push({ id: 'b9', type: 'molecule' });
	expect(problems(l)).toEqual([]);
});
