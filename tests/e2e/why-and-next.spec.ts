import { expect, test } from '@playwright/test';

test('Why? shows and plays the explanation, and can be closed', async ({ page }) => {
	await page.goto('/lessons/ch01-03-subsets-why');
	await page.getByRole('button', { name: 'Why?' }).click();
	await expect(page.locator('[aria-current="true"]')).toContainText('"Sub" means');
	await page.getByRole('button', { name: 'Why?' }).click();
	await expect(page.getByText('Suppose you have a pen and a book.')).toBeAttached();
});

test('autoplay carries on into the next lesson', async ({ page }) => {
	test.setTimeout(90000);
	await page.goto('/lessons/ch01-05-difference');
	await page.getByRole('button', { name: 'Next', exact: true }).click();
	await page.getByRole('button', { name: 'Next', exact: true }).click();
	await page.getByLabel('Autoplay').check();
	for (const rate of ['1.2×']) await page.getByRole('button', { name: rate }).click();
	await page.getByRole('button', { name: 'Play', exact: true }).click();
	await expect(page).toHaveURL(/ch01-06-commutative/, { timeout: 60000 });
	await expect(page.getByText('Card 1 of 4')).toBeVisible();
	await expect(page.getByRole('button', { name: 'Pause' })).toBeVisible();
});

test('the second version leads on to lesson 1.4', async ({ page }) => {
	await page.goto('/lessons/ch01-03-subsets-why');
	for (let n = 1; n < 7; n++) await page.getByRole('button', { name: 'Next', exact: true }).click();
	await page.getByRole('button', { name: /Next lesson: 1\.4/ }).click();
	await expect(page).toHaveURL(/ch01-04-operations/);
});
