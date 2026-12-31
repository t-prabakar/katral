<script lang="ts">
	import type { Block } from '#lib/lesson/types.ts';
	let { block }: { block: Block } = $props();
	const uid = $props.id();

	const circles = $derived(
		block.apart
			? [ { k: 'a', x: 80, y: 110 }, { k: 'b', x: 220, y: 110 } ]
			: block.sets === 3
			? [ { k: 'a', x: 115, y: 85 }, { k: 'b', x: 185, y: 85 }, { k: 'c', x: 150, y: 140 } ]
			: block.sets === 1
				? [ { k: 'a', x: 150, y: 110 } ]
				: [ { k: 'a', x: 115, y: 110 }, { k: 'b', x: 185, y: 110 } ]
	);
	// Where to write the contents of each region.
	const spots = $derived<Record<string, [number, number]>>(
		block.apart
			? { a: [80, 114], b: [220, 114], u: [268, 192] }
			: block.sets === 3
			? { a: [85, 70], b: [215, 70], c: [150, 175], ab: [150, 62], ac: [112, 128], bc: [188, 128], abc: [150, 106], u: [268, 192] }
			: block.sets === 1
				? { a: [150, 114], u: [268, 192] }
				: { a: [90, 114], b: [210, 114], ab: [150, 114], u: [268, 192] }
	);
	const R = 60;
	const inside = (region: string) => circles.filter((c) => region.includes(c.k));
	const outside = (region: string) => circles.filter((c) => !region.includes(c.k));
</script>

<svg viewBox="0 0 300 215" role="img" aria-label={block.alt}>
	<defs>
		{#each circles as c (c.k)}
			<clipPath id="{uid}-{c.k}"><circle cx={c.x} cy={c.y} r={R} /></clipPath>
		{/each}
		{#each block.shade ?? [] as region (region)}
			<mask id="{uid}-not-{region}">
				<rect width="300" height="215" class="keep" />
				{#each region === 'u' ? circles : outside(region) as c (c.k)}
					<circle cx={c.x} cy={c.y} r={R} class="cut" />
				{/each}
			</mask>
		{/each}
	</defs>
	{#each block.shade ?? [] as region (region)}
		{const clips = $derived(region === 'u' ? [] : inside(region))}
		<g mask="url(#{uid}-not-{region})">
			<g clip-path={clips[0] && `url(#${uid}-${clips[0].k})`}>
				<g clip-path={clips[1] && `url(#${uid}-${clips[1].k})`}>
					<g clip-path={clips[2] && `url(#${uid}-${clips[2].k})`}>
						<rect x="6" y="6" width="288" height="203" class="shade" />
					</g>
				</g>
			</g>
		</g>
	{/each}
	<rect x="6" y="6" width="288" height="203" class="line" />
	<text x="18" y="24">U</text>
	{#each circles as c (c.k)}
		<circle cx={c.x} cy={c.y} r={R} class="line" />
		<text x={block.apart ? c.x : c.k === 'b' ? c.x + 52 : c.k === 'a' ? c.x - 52 : c.x + 62} y={block.apart ? c.y - 68 : c.k === 'c' ? c.y + 46 : c.y - 46} text-anchor="middle">{block.names?.[c.k] ?? c.k.toUpperCase()}</text>
	{/each}
	{#each Object.entries(block.values ?? {}) as [region, value] (region)}
		<!-- a new line in a value starts a new row, centred on the spot -->
		<text x={spots[region][0]} y={spots[region][1]} text-anchor="middle">
			{#each value.split('\n') as line, i (i)}
				<tspan x={spots[region][0]} dy={i ? '1.1em' : `${(1 - value.split('\n').length) * 0.55}em`}>{line}</tspan>
			{/each}
		</text>
	{/each}
</svg>

<style>
	svg { display: block; width: 100%; max-height: 18rem; margin-block: var(--space); }
	.keep { fill: white; }
	.cut { fill: black; }
	.shade { fill: var(--tone); }
	.line { fill: none; stroke: var(--primary); stroke-width: 2; }
	/* a halo keeps a label readable where it crosses a circle */
	text { fill: var(--ink); font-size: 0.9rem; paint-order: stroke; stroke: var(--bg); stroke-width: 5; stroke-linejoin: round; }
</style>
