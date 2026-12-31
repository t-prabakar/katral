import { readFileSync } from 'node:fs';

// Every lesson gets a page, including ones no list links to.
export const entries = () =>
	(JSON.parse(readFileSync('static/lessons/index.json', 'utf8')) as { id: string }[]).map(({ id }) => ({ id }));
