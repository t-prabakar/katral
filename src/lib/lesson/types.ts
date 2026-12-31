export type Pause = 'none' | 'short' | 'long';
export type Phrase = { id: string; spoken: string; read: string; pause: Pause; audio: string };
export type Block = { id: string; type: string; mathml?: string; alt?: string; text?: string };
export type Card = { id: string; title: string; blocks: Block[]; phrases: Phrase[] };
export type Lesson = { id: string; version: number; title: string; cards: Card[] };
export type LessonIndex = { id: string; title: string; version: number }[];
