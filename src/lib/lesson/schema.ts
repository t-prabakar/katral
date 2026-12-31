// The one definition of the lesson format. Used by the build and tests, never shipped to the phone.
import { z } from 'zod';

const MATHS_SYMBOLS = /[∪∩∈∉⊂⊆∅√×÷=+<>^{}\\|−≠≤≥∖*]|\s[-/]\s/;
const id = z.string().regex(/^[a-z0-9-]+$/);
const text = z.string().trim().min(1);

const block = z
	.looseObject({ id, type: text })
	.superRefine((b, ctx) => {
		const need = b.type === 'equation' ? ['latex', 'alt'] : b.type === 'text' ? ['text'] : b.type === 'venn' ? ['alt'] : [];
		for (const k of need)
			if (typeof b[k] !== 'string' || !b[k].trim()) ctx.addIssue({ code: 'custom', message: `block ${b.id}: missing ${k}` });
		if (b.type === 'table') {
			const all = [b.head, ...((b.rows as unknown[]) ?? [])] as string[][];
			if (all.length < 2 || !all.every((r) => Array.isArray(r) && r.length === all[0]?.length))
				ctx.addIssue({ code: 'custom', message: `block ${b.id}: a table needs a head and rows of equal length` });
		}
		if (b.type === 'venn') {
			const regions = b.sets === 3 ? ['a', 'b', 'c', 'ab', 'ac', 'bc', 'abc', 'u'] : b.sets === 1 ? ['a', 'u'] : b.apart ? ['a', 'b', 'u'] : ['a', 'b', 'ab', 'u'];
			const used = [...((b.shade as string[]) ?? []), ...Object.keys((b.values as object) ?? {})];
			if (b.sets !== 1 && b.sets !== 2 && b.sets !== 3) ctx.addIssue({ code: 'custom', message: `block ${b.id}: sets must be 1, 2 or 3` });
			if (b.apart && b.sets !== 2) ctx.addIssue({ code: 'custom', message: `block ${b.id}: only two sets can be apart` });
			for (const r of used) if (!regions.includes(r)) ctx.addIssue({ code: 'custom', message: `block ${b.id}: unknown region ${r}` });
		}
	});

const sourcePhrase = z.object({
	id,
	spoken: text,
	read: text,
	pause: z.enum(['none', 'short', 'long'])
});

export const sourceLesson = z.object({
	id,
	// Set on an alternative version of another lesson; autoplay never leads into it.
	variantOf: id.optional(),
	// A test or demo lesson: reachable by address, not listed.
	sample: z.boolean().optional(),
	version: z.number().int().positive(),
	title: text,
	voice: z.object({ provider: text, speaker: text, pace: z.number().positive() }),
	cards: z.array(z.object({ id, title: text, blocks: z.array(block), phrases: z.array(sourcePhrase).min(1) })).min(1)
});

export const publishedLesson = sourceLesson.extend({
	cards: z
		.array(
			z.object({
				id,
				title: text,
				blocks: z.array(block),
				phrases: z.array(sourcePhrase.extend({ audio: text })).min(1)
			})
		)
		.min(1)
});

export type SourceLesson = z.infer<typeof sourceLesson>;

/** Returns every problem, naming the ID at fault. Empty means valid. */
export function problems(data: unknown, schema: typeof sourceLesson | typeof publishedLesson = sourceLesson): string[] {
	const parsed = schema.safeParse(data);
	if (!parsed.success) return parsed.error.issues.map((i) => `${i.path.join('.')}: ${i.message}`);
	const out: string[] = [];
	const seen = new Set<string>();
	for (const card of parsed.data.cards)
		for (const item of [card, ...card.blocks, ...card.phrases]) {
			if (seen.has(item.id)) out.push(`duplicate id ${item.id}`);
			seen.add(item.id);
		}
	for (const card of parsed.data.cards)
		for (const p of card.phrases)
			if (MATHS_SYMBOLS.test(p.spoken)) out.push(`phrase ${p.id}: maths symbol in spoken text`);
	return out;
}
