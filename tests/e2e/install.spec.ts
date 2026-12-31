import { expect, test } from '@playwright/test';

test('the app can be installed: manifest and icons load', async ({ page, request }) => {
	await page.goto('/');
	const href = await page.locator('link[rel="manifest"]').getAttribute('href');
	const manifest = await (await request.get(href!)).json();
	expect(manifest.display).toBe('standalone');
	for (const icon of [...manifest.icons, { src: '/icons/apple-touch-icon.png' }])
		expect((await request.get(icon.src)).headers()['content-type']).toBe('image/png');
});
