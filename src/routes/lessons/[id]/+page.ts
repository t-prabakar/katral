import { fileUrl } from '#lib/files.ts';
import { error } from '@sveltejs/kit';
import type { Lesson, LessonIndex } from '#lib/lesson/types.ts';

export const load = async ({ params, fetch }) => {
	const index = (await (await fetch(fileUrl('lessons/index.json'))).json()) as LessonIndex;
	const entry = index.find((l) => l.id === params.id);
	if (!entry) error(404, 'Lesson not found');
	const base = `lessons/${entry.id}/v${entry.version}`;
	const lesson = (await (await fetch(fileUrl(`${base}/lesson.json`))).json()) as Lesson;
	// The next lesson of the same chapter, skipping alternative versions.
	const chapter = (id: string) => id.split('-')[0];
	const main = index.filter((l) => !l.variantOf && chapter(l.id) === chapter(entry.id));
	const next = main[main.findIndex((l) => l.id === (entry.variantOf ?? entry.id)) + 1];
	const siblings = index.filter((l) => chapter(l.id) === chapter(entry.id) && !l.sample);
	return { lesson, base, next, siblings };
};
