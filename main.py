"""Lock the Character entry: writes the AI-video formula to /output/entry.txt."""

import os

ENTRY = """LOCK PIP
1 SHEET: round face, amber eyes, cheek mole, black bob+teal streak, mustard hoodie #E8A812, red scarf, navy shorts, 3-head build. Front/side/back+6 faces+4 poses+palette=PIP_REF_v1.
2 SHOT: "[PIP_REF_v1+anchors] [action/expression] [place/props], [shot/lens/camera], soft key, flat2D storybook | NEGATIVE extra fingers, changed hair/outfit/mole, text, watermark, morphing"
3 LOCK: same seed+model; char-ref/LoRA/adapter ON (ref .75-.9, denoise .35-.5); fixed wardrobe/props/bg; storyboard; end N=start N+1 or scarf match-cut; reject drift vs sheet.
4 SOUND: one voice (warm child, pitch+2, pace .95, same TTS/actor); lines 1 session, 150wpm, .3s pauses; viseme lip-sync, blink 3-4s; ambience -30dB, music -18dB ducked, SFX on action -14LUFS/-1dBTP.
5 FINISH: 720p>takes>deflicker>fix hands/eyes>upscale2x>interp24 if stutter>grain3%>1080p H264 16Mbps+captions.
FIX drift:raise ref/lower denoise|outfit:restate+NEG|voice:reuse profile|flicker:deflicker/lower motion|lip:shift 80ms"""


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    for token in ("PIP_REF_v1", "NEGATIVE", "LoRA", "seed", "lip-sync",
                  "-14LUFS", "upscale2x", "match-cut", "FIX"):
        assert token in ENTRY, token
    # Deterministic: same bytes every run, no network, stdlib only.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
