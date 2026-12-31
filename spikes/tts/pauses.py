"""Speak phrase by phrase and join with chosen silences (milliseconds)."""
import base64, io, json, urllib.request, wave
from speak import HERE, key

# (text, pause after). Short 350 around operators, long 800 between sentences.
PHRASES = [
    ("A union B என்பது,", 350),
    ("A-ல அல்லது B-ல இருக்கிற எல்லா elements-உம் உள்ள set.", 800),
    ("n of A union B,", 350), ("equals,", 350),
    ("n of A,", 350), ("plus,", 350),
    ("n of B,", 350), ("minus,", 350),
    ("n of A intersection B.", 0),
]

frames, params = b"", None
for text, pause in PHRASES:
    req = urllib.request.Request("https://api.sarvam.ai/text-to-speech",
        data=json.dumps({"text": text, "target_language_code": "ta-IN", "model": "bulbul:v3", "pace": 0.9}).encode(),
        headers={"api-subscription-key": key(), "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=60) as res:
        audio = base64.b64decode(json.load(res)["audios"][0])
    with wave.open(io.BytesIO(audio)) as w:
        params = w.getparams()
        frames += w.readframes(w.getnframes())
    frames += b"\0" * (int(params.framerate * pause / 1000) * params.nchannels * params.sampwidth)

with wave.open(str(HERE / "out" / "5-tamil-pauses.wav"), "wb") as out:
    out.setparams(params)
    out.writeframes(frames)
print("chars", sum(len(t) for t, _ in PHRASES))
