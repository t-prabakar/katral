import AxeBuilder from '@axe-core/playwright';
import { expect, test } from '@playwright/test';

const url = '/lessons/union-intro';
const cardText = (n: number) => `Card ${n} of 3`;

test('every card fits a 360px screen and passes the accessibility scan', async ({ page }) => {
	await page.goto(url);
	for (let n = 1; n <= 3; n++) {
		await expect(page.getByText(cardText(n))).toBeVisible();
		const overflow = await page.evaluate(() =>
			[document.documentElement, ...document.querySelectorAll('.equation')].filter((e) => e.scrollWidth > e.clientWidth).length
		);
		expect(overflow, `card ${n}`).toBe(0);
		const scan = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
		expect(scan.violations).toEqual([]);
		if (n < 3) await page.getByRole('button', { name: 'Next' }).click();
	}
});

test('plays, highlights the phrase, and autoplays to the next card', async ({ page }) => {
	await page.goto(url);
	await page.getByRole('button', { name: 'Read this card' }).click();
	await page.getByLabel('Autoplay').check();
	await page.getByRole('button', { name: 'Play', exact: true }).click();
	await expect(page.locator('[aria-current="true"]')).toHaveText('What is A union B?');
	await expect(page.getByText(cardText(2))).toBeVisible({ timeout: 15000 });
});

test('reopens at the same card with the same autoplay choice', async ({ page }) => {
	await page.goto(url);
	await page.getByRole('button', { name: 'Next' }).click();
	await page.getByLabel('Autoplay').check();
	await page.reload();
	await expect(page.getByText(cardText(2))).toBeVisible();
	await expect(page.getByLabel('Autoplay')).toBeChecked();
});

test('offers a retry when the sound cannot load', async ({ page }) => {
	await page.route('**/*.m4a', (r) => r.abort());
	await page.goto(url);
	await page.getByRole('button', { name: 'Play', exact: true }).click();
	await expect(page.getByRole('alert')).toContainText('did not load');
	await page.unroute('**/*.m4a');
	await page.getByRole('button', { name: 'Try again' }).click();
	await expect(page.getByRole('alert')).toBeHidden();
});
