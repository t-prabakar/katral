import { PAUSE_MS } from '#lib/lesson/pause.ts';
import type { Lesson } from '#lib/lesson/types.ts';

export type Status = 'idle' | 'loading' | 'playing' | 'pausing' | 'paused' | 'ended' | 'error';
export type AudioLike = {
	src: string;
	playbackRate: number;
	defaultPlaybackRate: number;
	play(): Promise<void>;
	pause(): void;
	onended: ((e: Event) => unknown) | null;
	onerror: unknown;
};
type Options = {
	audio: AudioLike;
	load: (path: string) => Promise<string>;
	onCard?: (index: number) => void;
	onError?: (phraseId: string) => void;
};

const NEXT_CARD_MS = 1500;
const PRELOAD = 3;

export class Player {
	card = $state(0);
	phrase = $state(0);
	status = $state<Status>('idle');
	rate = $state(1);
	autoplay = $state(false);

	readonly lesson: Lesson;
	#o: Options;
	#cache = new Map<string, Promise<string>>();
	#timer: ReturnType<typeof setTimeout> | undefined;
	// Every user action bumps this, so late loads and events are ignored.
	#turn = 0;
	// What "play" should do after being paused between phrases.
	#resume: 'phrase' | 'audio' = 'phrase';

	constructor(lesson: Lesson, options: Options, start = 0) {
		this.lesson = lesson;
		this.#o = options;
		this.card = start;
	}

	get cards() {
		return this.lesson.cards;
	}
	get active() {
		return this.status === 'loading' || this.status === 'playing' || this.status === 'pausing';
	}

	play() {
		if (this.status === 'paused' && this.#resume === 'audio') return this.#start(this.#turn);
		if (this.status === 'ended') this.phrase = 0;
		return this.#playPhrase();
	}

	pause() {
		if (!this.active) return;
		if (this.status === 'playing') {
			this.#resume = 'audio';
		} else {
			this.#resume = 'phrase';
			this.#turn++;
		}
		clearTimeout(this.#timer);
		this.#o.audio.pause();
		this.status = 'paused';
	}

	replay(index = this.phrase) {
		this.phrase = index;
		return this.#playPhrase();
	}

	go(index: number) {
		if (index < 0 || index >= this.cards.length) return;
		this.#stop();
		this.card = index;
		this.phrase = 0;
		this.status = 'idle';
		this.#o.onCard?.(index);
		this.preload();
	}

	setRate(rate: number) {
		this.rate = rate;
		this.#o.audio.defaultPlaybackRate = rate;
		this.#o.audio.playbackRate = rate;
	}

	destroy() {
		this.#stop();
	}

	preload() {
		const rest = [
			...this.cards[this.card].phrases.slice(this.phrase),
			...this.cards.slice(this.card + 1).flatMap((c) => c.phrases)
		];
		for (const p of rest.slice(0, PRELOAD)) this.#load(p.audio).catch(() => {});
	}

	#load(path: string) {
		let hit = this.#cache.get(path);
		if (!hit) {
			hit = this.#o.load(path);
			this.#cache.set(path, hit);
			// A failed load must be retried, not remembered.
			hit.catch(() => this.#cache.delete(path));
		}
		return hit;
	}

	#stop() {
		this.#turn++;
		this.#resume = 'phrase';
		clearTimeout(this.#timer);
		this.#o.audio.pause();
	}

	async #playPhrase() {
		this.#stop();
		const turn = this.#turn;
		const phrase = this.cards[this.card].phrases[this.phrase];
		this.status = 'loading';
		try {
			const src = await this.#load(phrase.audio);
			if (turn !== this.#turn) return;
			this.#o.audio.src = src;
			this.#o.audio.playbackRate = this.rate;
		} catch {
			if (turn === this.#turn) this.#fail();
			return;
		}
		this.preload();
		await this.#start(turn);
	}

	async #start(turn: number) {
		this.#o.audio.onended = () => turn === this.#turn && this.#ended(turn);
		this.status = 'playing';
		try {
			await this.#o.audio.play();
		} catch (e) {
			if (turn !== this.#turn) return;
			// The browser blocked autoplay: wait for a tap.
			if ((e as Error).name === 'NotAllowedError') {
				this.status = 'paused';
				this.#resume = 'audio';
			} else if ((e as Error).name !== 'AbortError') this.#fail();
		}
	}

	#fail() {
		this.status = 'error';
		this.#resume = 'phrase';
		this.#o.onError?.(this.cards[this.card].phrases[this.phrase].id);
	}

	#ended(turn: number) {
		const phrases = this.cards[this.card].phrases;
		const wait = PAUSE_MS[phrases[this.phrase].pause] / this.rate;
		if (this.phrase < phrases.length - 1) {
			this.status = 'pausing';
			this.#timer = setTimeout(() => {
				if (turn !== this.#turn) return;
				this.phrase++;
				this.#playPhrase();
			}, wait);
		} else if (this.autoplay && this.card < this.cards.length - 1) {
			this.status = 'pausing';
			this.#timer = setTimeout(() => {
				if (turn !== this.#turn) return;
				this.go(this.card + 1);
				this.#playPhrase();
			}, NEXT_CARD_MS);
		} else this.status = 'ended';
	}
}
