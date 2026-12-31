<script lang="ts">
	import { onMount } from 'svelte';
	import Block from '#lib/components/Block.svelte';
	import { fileUrl } from '#lib/files.ts';
	import type { Lesson } from '#lib/lesson/types.ts';
	import { log } from '#lib/log.ts';
	import { Player } from '#lib/player/player.svelte.ts';
	import { loadAutoplay, resumeIndex, saveAutoplay, saveResume } from '#lib/player/resume.ts';

	let { lesson, base }: { lesson: Lesson; base: string } = $props();
	let player = $state<Player>();
	let reading = $state(false);

	onMount(() => {
		const ids = lesson.cards.map((c) => c.id);
		const p = new Player(
			lesson,
			{
				audio: new Audio(),
				load: async (path) => {
					const res = await fetch(fileUrl(`${base}/${path}`), { signal: AbortSignal.timeout(15000) });
					// A captive portal answers 200 with a web page.
					if (!res.ok || res.headers.get('content-type')?.includes('text/html')) throw new Error(String(res.status));
					return URL.createObjectURL(await res.blob());
				},
				onCard: (i) => saveResume(localStorage, lesson.id, lesson.version, ids[i]),
				onError: (phraseId) => log({ event: 'audio-failed', lessonId: lesson.id, phraseId })
			},
			resumeIndex(localStorage, lesson.id, ids)
		);
		p.autoplay = loadAutoplay(localStorage);
		p.preload();
		player = p;
		return () => p.destroy();
	});

	const index = $derived(player?.card ?? 0);
	const card = $derived(lesson.cards[index]);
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
			<button disabled={!player || index === lesson.cards.length - 1} onclick={() => player?.go(index + 1)}>Next</button>
		</div>
	</section>

	<div>
		<button class="toggle" aria-expanded={reading} aria-controls="read" onclick={() => (reading = !reading)}>
			Read this card
		</button>
		<section id="read" class={['read', { open: reading }]} aria-label="Text of this card">
			{#each card.phrases as phrase, i (phrase.id)}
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
