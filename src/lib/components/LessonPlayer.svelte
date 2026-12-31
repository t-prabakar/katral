<script module lang="ts">
	// One audio element for the whole visit, so phones keep allowing playback across lessons.
	let shared: HTMLAudioElement | undefined;
	// Set when autoplay moves to the next lesson.
	let continuing = false;
</script>

<script lang="ts">
	import { goto } from '$app/navigation';
	import { resolve } from '$app/paths';
	import { onMount } from 'svelte';
	import Block from '#lib/components/Block.svelte';
	import { fileUrl } from '#lib/files.ts';
	import type { Lesson } from '#lib/lesson/types.ts';
	import { log } from '#lib/log.ts';
	import { Player } from '#lib/player/player.svelte.ts';
	import { loadAutoplay, resumeIndex, saveAutoplay, saveResume } from '#lib/player/resume.ts';

	let { lesson, base, next }: { lesson: Lesson; base: string; next?: { id: string; title: string } } = $props();
	const openNext = () => next && goto(resolve('/lessons/[id]', { id: next.id }));
	let player = $state<Player>();
	let reading = $state(false);

	onMount(() => {
		const ids = lesson.cards.map((c) => c.id);
		const p = new Player(
			lesson,
			{
				audio: (shared ??= new Audio()),
				hasNext: !!next,
				onFinish: () => {
					continuing = true;
					openNext();
				},
				load: async (path) => {
					const res = await fetch(fileUrl(`${base}/${path}`), { signal: AbortSignal.timeout(15000) });
					// A captive portal answers 200 with a web page.
					if (!res.ok || res.headers.get('content-type')?.includes('text/html')) throw new Error(String(res.status));
					return URL.createObjectURL(await res.blob());
				},
				onCard: (i) => saveResume(localStorage, lesson.id, lesson.version, ids[i]),
				onError: (phraseId) => log({ event: 'audio-failed', lessonId: lesson.id, phraseId })
			},
			continuing ? 0 : resumeIndex(localStorage, lesson.id, ids)
		);
		p.autoplay = loadAutoplay(localStorage);
		p.preload();
		player = p;
		if (continuing) {
			continuing = false;
			p.play();
		}
		return () => p.destroy();
	});

	const index = $derived(player?.card ?? 0);
	const card = $derived(lesson.cards[index]);
	const phrases = $derived(player?.why && card.why ? card.why : card.phrases);
	const last = $derived(index === lesson.cards.length - 1);
</script>

<div class="lesson">
	<section aria-label="Slide">
		<h2>{card.title}</h2>
		{#each card.blocks as block (block.id)}
			<Block {block} />
		{/each}

		<div class="row">
			<button class="main" disabled={!player} onclick={() => (player?.active ? player.pause() : player?.play())}>
				{player?.active ? 'Pause' : 'Play'}
			</button>
			<button disabled={!player} onclick={() => player?.replay()}>Replay phrase</button>
			{#if card.why}
				<button
					aria-pressed={player?.why ?? false}
					disabled={!player}
					onclick={() => {
						if (!player) return;
						reading = !player.why;
						player.explain(!player.why);
					}}
				>
					Why?
				</button>
			{/if}
		</div>
		{#if player?.status === 'error'}
			<p role="alert">The sound did not load. Check your connection. <button onclick={() => player?.play()}>Try again</button></p>
		{/if}

		<div class="row" role="group" aria-label="Speed">
			{#each [0.8, 1, 1.2] as r (r)}
				<button aria-pressed={(player?.rate ?? 1) === r} onclick={() => player?.setRate(r)}>{r}×</button>
			{/each}
			<label>
				<input
					type="checkbox"
					checked={player?.autoplay ?? false}
					onchange={(e) => {
						if (!player) return;
						player.autoplay = e.currentTarget.checked;
						saveAutoplay(localStorage, player.autoplay);
					}}
				/>
				Autoplay
			</label>
		</div>

		<p class="note">The voice is AI-generated.</p>

		<div class="row between">
			<button disabled={!player || index === 0} onclick={() => player?.go(index - 1)}>Back</button>
			<span aria-live="polite">Card {index + 1} of {lesson.cards.length}</span>
			<button disabled={!player || last} onclick={() => player?.go(index + 1)}>Next</button>
		</div>
		{#if last && next}
			<button class="main" onclick={openNext}>Next lesson: {next.title}</button>
		{/if}
	</section>

	<div>
		<button class="toggle" aria-expanded={reading} aria-controls="read" onclick={() => (reading = !reading)}>
			Read this card
		</button>
		<section id="read" class={['read', { open: reading }]} aria-label="Text of this card">
			{#each phrases as phrase, i (phrase.id)}
				{const current = $derived(player?.phrase === i && player.status !== 'idle' && player.status !== 'ended')}
				<button class={['phrase', { current }]} aria-current={current ? 'true' : undefined} onclick={() => player?.replay(i)}>
					{phrase.read}
				</button>
			{/each}
		</section>
	</div>
</div>

<style>
	.row { display: flex; flex-wrap: wrap; align-items: center; gap: var(--space); margin-block: var(--space); }
	.between { justify-content: space-between; }
	.note { color: var(--muted); }
	label { display: flex; align-items: center; gap: 0.5rem; min-height: var(--tap); }
	.read { display: none; background: var(--surface); border-radius: var(--radius); padding: var(--space); }
	.read.open { display: block; }
	.phrase { display: block; width: 100%; text-align: start; background: none; border-radius: var(--radius); }
	.phrase.current { background: var(--mark); }
	/* wide screens: text beside the slide */
	@media (min-width: 56em) {
		.lesson { display: grid; grid-template-columns: 1fr 1fr; gap: var(--space); align-items: start; }
		.read { display: block; }
		.toggle { display: none; }
	}
</style>
