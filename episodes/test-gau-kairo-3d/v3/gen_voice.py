#!/usr/bin/env python3
"""Voice-over for the Gấu Kairo 3D story test v3 (~30s, story format like the benchmark).
Run: ytb-tools/.venv-chatterbox/bin/python episodes/test-gau-kairo-3d/v3/gen_voice.py
"""
import os, sys
sys.path.insert(0, "/Applications/code/science-knowledge/ytb-tools/scripts")
import kairo_chatterbox_tts as kc

HERE = os.path.dirname(os.path.abspath(__file__))
# (text, exaggeration)
CHUNKS = [
    ("He poured salt all over his ice, and the whole street burst out laughing.", 0.62),
    ("You see, it was the hottest day of the summer, and two ice cream carts were fighting over one corner.", 0.58),
    ("Salt melts ice, genius!", 0.85),
    ("And they were right. His ice started melting way faster.", 0.60),
    ("But then, something weird happened. His bucket got colder.", 0.64),
    ("Way colder. Twenty degrees below freezing.", 0.66),
    ("Because melting ice pulls heat out of everything it touches, and salt makes it melt faster.", 0.58),
    ("By noon, his rival was selling soup. And the whole line was standing at his cart.", 0.64),
]

if __name__ == "__main__":
    device = kc.get_device()
    ref = kc.ensure_ref_voice_clip()
    model = kc.load_chatterbox(device)
    out = os.path.join(HERE, "voice_raw.mp3")
    kc.synthesize_chunks(model, CHUNKS, out, audio_prompt_path=ref, exaggeration=0.6, cfg_weight=0.35, pause_sec=0.10)
