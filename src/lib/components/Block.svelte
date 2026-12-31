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
{:else if block.type === 'text'}
	<p>{block.text}</p>
{:else}
	<p class="notice">This part needs a newer version of the app.</p>
{/if}

<style>
	p { white-space: pre-line; }
	.equation {
		background: var(--tone);
		border-radius: var(--radius);
		padding: var(--space);
		text-align: center;
	}
</style>
