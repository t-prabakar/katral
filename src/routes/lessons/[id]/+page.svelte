<script lang="ts">
	import { resolve } from '$app/paths';
	import LessonPlayer from '#lib/components/LessonPlayer.svelte';
	let { data } = $props();
</script>

<svelte:head><title>{data.lesson.title} · Katral</title></svelte:head>

<nav aria-label="Breadcrumb"><a href={resolve('/')}>Lessons</a> › {data.lesson.title}</nav>
<h1>{data.lesson.title}</h1>
{#key data.lesson.id}
	<LessonPlayer lesson={data.lesson} base={data.base} next={data.next} />
{/key}
