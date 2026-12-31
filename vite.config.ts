import adapter from '@sveltejs/adapter-static';
import { sveltekit } from '@sveltejs/kit/vite';
import { defineConfig } from 'vitest/config';

export default defineConfig({
	// Lets a Microsoft dev tunnel reach the local preview.
	preview: { allowedHosts: ['.devtunnels.ms'] },
	plugins: [sveltekit({ compilerOptions: { runes: true }, adapter: adapter() })],
	test: { include: ['tests/unit/**/*.test.ts'] }
});
