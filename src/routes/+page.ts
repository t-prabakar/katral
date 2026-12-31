import { fileUrl } from '#lib/files.ts';
import type { LessonIndex } from '#lib/lesson/types.ts';

export const load = async ({ fetch }) => {
	const res = await fetch(fileUrl('lessons/index.json'));
	return { lessons: (await res.json()) as LessonIndex };
};
