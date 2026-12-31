"""Speech spike: can Sarvam read maths aloud? Usage: python3 speak.py"""
import base64, json, os, pathlib, urllib.request, urllib.error

HERE = pathlib.Path(__file__).parent
ENV = pathlib.Path.home() / ".config/katral/.env"

def key():
    for line in ENV.read_text().splitlines():
        name, _, value = line.replace("export ", "", 1).partition("=")
        if name.strip() == "SARVAM_API_KEY":
            return value.strip().strip("\"'")
    raise SystemExit("SARVAM_API_KEY not found")

CASES = {
    "1-english-symbols": ("en-IN", "A ∪ B = {x : x ∈ A or x ∈ B}. Also, A ∩ B ⊆ A."),
    "2-english-words": ("en-IN", "A union B is the set of all x, such that x belongs to A, or x belongs to B. A intersection B is a subset of A."),
    "3-tamil-symbols": ("ta-IN", "A ∪ B என்பது A அல்லது B-இல் உள்ள உறுப்புகளின் கணம். n(A ∪ B) = n(A) + n(B) − n(A ∩ B)."),
    "4-tamil-english-words": ("ta-IN", "A union B என்பது A-ல அல்லது B-ல இருக்கிற எல்லா elements-உம் உள்ள set. n of A union B equals, n of A, plus n of B, minus n of A intersection B."),
}

for name, (lang, text) in (CASES.items() if __name__ == "__main__" else ()):
    req = urllib.request.Request(
        "https://api.sarvam.ai/text-to-speech",
        data=json.dumps({"text": text, "target_language_code": lang, "model": "bulbul:v3"}).encode(),
        headers={"api-subscription-key": key(), "Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=60) as res:
            audio = base64.b64decode(json.load(res)["audios"][0])
    except urllib.error.HTTPError as err:
        print(name, "FAILED", err.code, err.read().decode()[:300])
        break
    (HERE / "out" / f"{name}.wav").write_bytes(audio)
    print(name, len(text), "chars", len(audio) // 1024, "KB")
