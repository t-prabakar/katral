import { fileUrl } from '#lib/files.ts';
import { error } from '@sveltejs/kit';
import type { Lesson, LessonIndex } from '#lib/lesson/types.ts';

export const load = async ({ params, fetch }) => {
	const index = (await (await fetch(fileUrl('lessons/index.json'))).json()) as LessonIndex;
	const entry = index.find((l) => l.id === params.id);
	if (!entry) error(404, 'Lesson not found');
	const base = `lessons/${entry.id}/v${entry.version}`;
	const lesson = (await (await fetch(fileUrl(`${base}/lesson.json`))).json()) as Lesson;
	return { lesson, base };
};
