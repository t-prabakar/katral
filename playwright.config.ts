import { defineConfig } from '@playwright/test';

export default defineConfig({
	testDir: 'tests/e2e',
	use: { channel: 'chrome', baseURL: 'http://localhost:4173', viewport: { width: 360, height: 740 } },
	webServer: { command: 'npm run preview -- --port 4173 --strictPort', port: 4173, reuseExistingServer: false }
});
