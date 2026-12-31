<script lang="ts">
	import { resolve } from '$app/paths';
	import LessonPlayer from '#lib/components/LessonPlayer.svelte';
	let { data } = $props();
</script>

<svelte:head><title>{data.lesson.title} · Katral</title></svelte:head>

<div class="page">
	<nav class="side" aria-label="Lessons in this chapter">
		<ul>
			{#each data.siblings as l (l.id)}
				<li>
					<a href={resolve('/lessons/[id]', { id: l.id })} aria-current={l.id === data.lesson.id ? 'page' : undefined}>{l.title}</a>
				</li>
			{/each}
		</ul>
	</nav>
	<div>
		<nav aria-label="Breadcrumb"><a href={resolve('/')}>Lessons</a> › {data.lesson.title}</nav>
		<h1>{data.lesson.title}</h1>
		{#key data.lesson.id}
			<LessonPlayer lesson={data.lesson} base={data.base} next={data.next} />
		{/key}
	</div>
</div>

<style>
	.side { display: none; }
	ul { list-style: none; margin: 0; padding: 0; }
	.side a { display: block; }
	.side a { padding: var(--space); border-radius: var(--radius); text-decoration: none; }
	.side a[aria-current='page'] { background: var(--tone); font-weight: 600; }
	/* room for a lesson list only on a full-width window */
	@media (min-width: 75em) {
		.page { display: grid; grid-template-columns: 16rem 1fr; gap: calc(var(--space) * 2); align-items: start; }
		.side { display: block; position: sticky; top: var(--space); }
	}
</style>
