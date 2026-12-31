import { readFileSync } from 'node:fs';
import { expect, test } from '@playwright/test';

type Entry = { id: string; version: number; title: string; variantOf?: string; sample?: boolean };
const index = JSON.parse(readFileSync('static/lessons/index.json', 'utf8')) as Entry[];

test('the lesson list shows on a wide window only', async ({ page }) => {
	await const first = index.find((l) => !l.sample);
	test.skip(!first, 'only sample lessons');
	await page.goto(`/lessons/${first!.id}`);
	const list = page.getByRole('navigation', { name: 'Lessons in this chapter' });
	await expect(list).toBeHidden();
	await page.setViewportSize({ width: 1440, height: 900 });
	await expect(list.locator('[aria-current="page"]')).toHaveText(first!.title);
});

test('on the last card, Next becomes the next lesson', async ({ page }) => {
	const main = index.filter((l) => !l.variantOf);
	const at = main.findIndex((l, i) => main[i + 1]?.id.split('-')[0] === l.id.split('-')[0]);
	test.skip(at < 0, 'no chapter has two lessons yet');
	const [lesson, next] = [main[at], main[at + 1]];
	const cards = JSON.parse(readFileSync(`static/lessons/${lesson.id}/v${lesson.version}/lesson.json`, 'utf8')).cards.length;
	await page.goto(`/lessons/${lesson.id}`);
	for (let n = 1; n < cards; n++) await page.getByRole('button', { name: 'Next', exact: true }).click();
	await expect(page.getByRole('button', { name: 'Next', exact: true })).toHaveCount(0);
	await page.getByRole('button', { name: `Next lesson: ${next.title}` }).click();
	await expect(page).toHaveURL(new RegExp(next.id));
});
