import { afterEach, beforeEach, expect, test, vi } from 'vitest';
import type { Lesson } from '../../src/lib/lesson/types.ts';
import { Player, type AudioLike } from '../../src/lib/player/player.svelte.ts';
import { loadAutoplay, resumeIndex, saveResume } from '../../src/lib/player/resume.ts';

const phrase = (id: string) => ({ id, spoken: id, read: id, pause: 'long' as const, audio: id });
const lesson: Lesson = {
	id: 'l', version: 1, title: 't',
	cards: [
		{ id: 'c1', title: '', blocks: [], phrases: [phrase('a'), phrase('b')] },
		{ id: 'c2', title: '', blocks: [], phrases: [phrase('c')] }
	]
};
let audio: AudioLike;
const end = () => audio.onended?.(new Event('ended'));
const flush = () => vi.advanceTimersByTimeAsync(0);
const make = (load = async (p: string) => p) => new Player(lesson, { audio, load });

beforeEach(() => {
	vi.useFakeTimers();
	audio = { src: '', playbackRate: 1, defaultPlaybackRate: 1, play: vi.fn(async () => {}), pause: vi.fn(), onended: null, onerror: null };
});
afterEach(() => vi.useRealTimers());

test('plays phrases in order with the pause between them', async () => {
	const p = make();
	await p.play();
	expect(audio.src).toBe('a');
	end();
	await vi.advanceTimersByTimeAsync(799);
	expect(audio.src).toBe('a');
	await vi.advanceTimersByTimeAsync(1);
	expect(audio.src).toBe('b');
});
test('pausing between phrases holds, and play continues with the next one', async () => {
	const p = make();
	await p.play();
	end();
	p.pause();
	await vi.advanceTimersByTimeAsync(5000);
	expect(audio.src).toBe('a');
	await p.play();
	expect(p.status).toBe('playing');
});
test('pausing in a gap does not repeat the phrase just heard', async () => {
	const p = make();
	await p.play();
	end();
	p.pause();
	await p.play();
	expect(audio.src).toBe('b');
});
test('switching autoplay off during the wait stays on the card', async () => {
	const p = make();
	p.autoplay = true;
	await p.replay(1);
	end();
	p.autoplay = false;
	await vi.advanceTimersByTimeAsync(5000);
	expect([p.card, p.status]).toEqual([0, 'ended']);
});
test('autoplay past the last card asks for the next lesson', async () => {
	const onFinish = vi.fn();
	const p = new Player(lesson, { audio, load: async (path) => path, hasNext: true, onFinish }, 1);
	p.autoplay = true;
	await p.play();
	end();
	await vi.advanceTimersByTimeAsync(1500);
	expect(onFinish).toHaveBeenCalledOnce();
});
test('autoplay off stays on the card; on moves to the next and stops at the last', async () => {
	const off = make();
	await off.replay(1);
	end();
	await vi.advanceTimersByTimeAsync(5000);
	expect([off.card, off.status]).toEqual([0, 'ended']);

	const on = make();
	on.autoplay = true;
	await on.replay(1);
	end();
	await vi.advanceTimersByTimeAsync(1500);
	expect([on.card, audio.src]).toEqual([1, 'c']);
	end();
	await vi.advanceTimersByTimeAsync(5000);
	expect([on.card, on.status]).toEqual([1, 'ended']);
});
test('a failed load shows an error and can be retried', async () => {
	let fail = true;
	const p = make(async (path) => {
		if (fail) throw new Error('offline');
		return path;
	});
	await p.play();
	expect(p.status).toBe('error');
	fail = false;
	await p.play();
	expect(p.status).toBe('playing');
});
test('going to another card cancels a late load', async () => {
	let release = () => {};
	const p = make((path) => (path === 'a' ? new Promise((r) => (release = () => r(path))) : Promise.resolve(path)));
	const playing = p.play();
	p.go(1);
	release();
	await playing;
	await flush();
	expect([p.card, p.status, audio.src]).toEqual([1, 'idle', '']);
});
test('resume and autoplay survive bad or missing storage', () => {
	const map = new Map<string, string>();
	const store = { getItem: (k: string) => map.get(k) ?? null, setItem: (k: string, v: string) => void map.set(k, v) };
	expect(resumeIndex(store, 'l', ['c1', 'c2'])).toBe(0);
	saveResume(store, 'l', 1, 'c2');
	expect(resumeIndex(store, 'l', ['c1', 'c2'])).toBe(1);
	expect(resumeIndex(store, 'l', ['c1'])).toBe(0);
	map.set('katral:autoplay', '{bad');
	expect(loadAutoplay(store)).toBe(false);
});
