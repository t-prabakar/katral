export type Pause = 'none' | 'short' | 'long';
export type Phrase = { id: string; spoken: string; read: string; pause: Pause; audio: string };
export type Block = {
	id: string;
	type: string;
	mathml?: string;
	alt?: string;
	text?: string;
	head?: string[];
	rows?: string[][];
	sets?: 1 | 2 | 3;
	/** Two sets with nothing in common, drawn without overlapping. */
	apart?: boolean;
	shade?: string[];
	names?: Record<string, string>;
	values?: Record<string, string>;
};
export type Card = { id: string; title: string; blocks: Block[]; phrases: Phrase[] };
export type Lesson = { id: string; version: number; title: string; cards: Card[] };
export type LessonIndex = { id: string; title: string; version: number; variantOf?: string; sample?: boolean }[];
