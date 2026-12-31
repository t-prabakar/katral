// The one logging module. Only these fields can be logged; never student data.
type Event = { event: 'audio-failed' | 'lesson-load-failed'; lessonId: string; phraseId?: string };
export function log(e: Event) {
	console.warn(JSON.stringify({ time: new Date().toISOString(), ...e }));
}
