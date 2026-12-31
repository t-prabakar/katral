type Store = Pick<Storage, 'getItem' | 'setItem'>;
const read = (s: Store, k: string): unknown => {
	try {
		return JSON.parse(s.getItem(k) ?? 'null');
	} catch {
		return null;
	}
};
const write = (s: Store, k: string, v: unknown) => {
	try {
		s.setItem(k, JSON.stringify(v));
	} catch {
		// storage full or blocked: the lesson still plays
	}
};
export const resumeIndex = (s: Store, lessonId: string, cardIds: string[]) => {
	const saved = read(s, `katral:resume:${lessonId}`) as { cardId?: string } | null;
	return Math.max(0, cardIds.indexOf(saved?.cardId ?? ''));
};
export const saveResume = (s: Store, lessonId: string, version: number, cardId: string) =>
	write(s, `katral:resume:${lessonId}`, { version, cardId });
export const loadAutoplay = (s: Store) => read(s, 'katral:autoplay') === true;
export const saveAutoplay = (s: Store, on: boolean) => write(s, 'katral:autoplay', on);
