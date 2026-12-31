import { readFileSync } from 'node:fs';
import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const read = (path: string) => JSON.parse(readFileSync(path, 'utf8'));
const index = read('static/lessons/index.json') as { id: string; version: number }[];

for (const { id, version } of index)
	test(`${id}: every card fits 360px and passes the accessibility scan`, async ({ page }) => {
		const cards = read(`static/lessons/${id}/v${version}/lesson.json`).cards.length;
		await page.goto(`/lessons/${id}`);
		for (let n = 1; n <= cards; n++) {
			await expect(page.getByText(`Card ${n} of ${cards}`)).toBeVisible();
			const wide = await page.evaluate(() =>
				[document.documentElement, ...document.querySelectorAll('.equation')].filter((e) => e.scrollWidth > e.clientWidth).length
			);
			expect(wide, `card ${n}`).toBe(0);
			const scan = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
			expect(scan.violations).toEqual([]);
			if (n < cards) await page.getByRole('button', { name: 'Next' }).click();
		}
	});
