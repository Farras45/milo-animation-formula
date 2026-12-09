import os

TEXT = (
    "FORMULA: Milo the Orange Cat and the Rain Lantern. "
    "PROMPT: [CAT] + [scene] + [camera] + [light] + [sound], seed 42. "
    "CAT (identical every scene): orange tabby, green eyes, head:body 1:1.2, red scarf, LoRA milo-v1 w0.75. "
    "SOUND (all scenes): rain -18dB loop, lantern hum 60Hz -24dB, piano 72bpm, thunder -30dB at 0:04 only, no dialogue, title 3s. "
    "TOOLS: Runway Gen-4 v2.1, DPM++ 28 steps CFG 7, motion 5, 24fps 1080p. "
    "S1 RAINY STREET 0-8s: wide shot, wet cobbles, blue-grey light 6500K, Milo under awning shaking rain off, slow dolly-in 0.5m/s. "
    "S2 ALLEY 8-18s: low angle, warm window glow 3200K, Milo follows lantern light down wet bricks, track left 0.4m/s, puddle reflections. "
    "S3 LANTERN GLOW 18-30s: close-up, amber rim light 2200K, Milo touches lantern, glow blooms, static cam, hum +3dB, rain fades -6dB. "
    "GRADE: teal shadows, amber highlights, LUT v2, contrast +12, colour drift \u0394E <3. "
    "WORKFLOW: 1 lock CAT+SOUND, 2 gen S1-S3, 3 face-check >0.95, re-render drift >0.05, 4 grade, 5 export H.264."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
