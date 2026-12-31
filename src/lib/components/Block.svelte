<script lang="ts">
	import Venn from '#lib/components/Venn.svelte';
	import type { Block } from '#lib/lesson/types.ts';
	let { block }: { block: Block } = $props();
</script>

{#if block.type === 'equation'}
	<div class="equation" role="math" aria-label={block.alt}>
		<!-- MathML comes from our own build step, never from a user. -->
		{@html block.mathml}
	</div>
{:else if block.type === 'venn'}
	<Venn {block} />
{:else if block.type === 'table'}
	<table>
		<thead>
			<tr>{#each block.head ?? [] as cell, i (i)}<th scope="col">{cell}</th>{/each}</tr>
		</thead>
		<tbody>
			{#each block.rows ?? [] as row, r (r)}
				<tr>{#each row as cell, i (i)}<td>{cell}</td>{/each}</tr>
			{/each}
		</tbody>
	</table>
{:else if block.type === 'text'}
	<p>{block.text}</p>
{:else}
	<p class="notice">This part needs a newer version of the app.</p>
{/if}

<style>
	p { white-space: pre-line; }
	table { width: 100%; border-collapse: collapse; margin-block: var(--space); }
	th, td { text-align: left; vertical-align: top; padding: calc(var(--space) / 2); border-bottom: thin solid var(--tone); }
	.equation {
		margin-block: var(--space);
		background: var(--tone);
		border-radius: var(--radius);
		padding: var(--space);
		text-align: center;
	}
</style>
