"""Transcribe the clips back to text to see what was actually spoken."""
import json, uuid, urllib.request, urllib.error
from speak import HERE, CASES, key

for name, (lang, _) in CASES.items():
    b = uuid.uuid4().hex
    body = b""
    for field, value in (("model", "saaras:v3"), ("language_code", lang)):
        body += f'--{b}\r\nContent-Disposition: form-data; name="{field}"\r\n\r\n{value}\r\n'.encode()
    body += f'--{b}\r\nContent-Disposition: form-data; name="file"; filename="a.wav"\r\nContent-Type: audio/wav\r\n\r\n'.encode()
    body += (HERE / "out" / f"{name}.wav").read_bytes() + f"\r\n--{b}--\r\n".encode()
    req = urllib.request.Request("https://api.sarvam.ai/speech-to-text", data=body,
        headers={"api-subscription-key": key(), "Content-Type": f"multipart/form-data; boundary={b}"})
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            print(name, "->", json.load(res).get("transcript"))
    except urllib.error.HTTPError as err:
        print(name, "FAILED", err.code, err.read().decode()[:300])
        break
