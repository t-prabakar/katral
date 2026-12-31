<script lang="ts">
	import { resolve } from '$app/paths';
	let { data } = $props();
</script>

<svelte:head><title>Katral</title></svelte:head>

<h1>Katral</h1>
<ul>
	{#each data.lessons.filter((l) => !l.sample) as l (l.id)}
		<li><a href={resolve('/lessons/[id]', { id: l.id })}>{l.title}</a></li>
	{/each}
</ul>
