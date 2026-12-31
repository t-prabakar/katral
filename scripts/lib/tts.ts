// The only module allowed to call an AI provider. Results are cached so a phrase is paid for once.
import { execFileSync } from 'node:child_process';
import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, mkdirSync, readFileSync, unlinkSync, writeFileSync } from 'node:fs';
import { homedir } from 'node:os';
import { join } from 'node:path';

export type Voice = { provider: string; speaker: string; pace: number };
const CACHE = '.cache/tts';

export const audioName = (phraseId: string, spoken: string, voice: Voice) =>
	`${phraseId}-${createHash('sha256').update(JSON.stringify([spoken, voice])).digest('hex').slice(0, 8)}.m4a`;

function apiKey(): string {
	const env = readFileSync(join(homedir(), '.config/katral/.env'), 'utf8');
	const line = env.split('\n').find((l) => l.startsWith('SARVAM_API_KEY'));
	if (!line) throw new Error('SARVAM_API_KEY not found in ~/.config/katral/.env');
	return line.slice(line.indexOf('=') + 1).trim().replace(/^["']|["']$/g, '');
}

export async function speak(phraseId: string, spoken: string, voice: Voice, out: string, fake: boolean) {
	if (fake) return copyFileSync('tests/fixtures/silence.m4a', out);
	mkdirSync(CACHE, { recursive: true });
	const cached = join(CACHE, audioName(phraseId, spoken, voice));
	if (!existsSync(cached)) {
		const res = await fetch('https://api.sarvam.ai/text-to-speech', {
			method: 'POST',
			headers: { 'api-subscription-key': apiKey(), 'content-type': 'application/json' },
			body: JSON.stringify({ text: spoken, target_language_code: 'ta-IN', model: 'bulbul:v3', pace: voice.pace })
		});
		if (!res.ok) throw new Error(`voice provider returned ${res.status} for phrase ${phraseId}`);
		const { audios } = (await res.json()) as { audios: string[] };
		const wav = `${cached}.wav`;
		writeFileSync(wav, Buffer.from(audios[0], 'base64'));
		execFileSync('afconvert', ['-f', 'm4af', '-d', 'aac', '-b', '48000', wav, cached]);
		unlinkSync(wav);
	}
	copyFileSync(cached, out);
}
