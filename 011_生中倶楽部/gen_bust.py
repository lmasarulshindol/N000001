"""生中倶楽部 三人のバストアップ。イメージカラーの透けベビードール。

使い方: uv run python gen_bust.py [枚数/人] [riko|yuzu|kanon ...]
必須プロンプトは gen_04 の PREFIX / NEG（sd-required-prompts.mdc と同一）を流用。
"""
from __future__ import annotations

import base64
import json
import random
import sys
import urllib.request
from pathlib import Path

sys.path.insert(0, r"c:\Users\lmasa\Cursor\N000001\010_LovelyBloom\images")
import gen_04_new_actresses as g  # noqa: E402

ROOT = Path(r"c:\Users\lmasa\Cursor\N000001\011_生中倶楽部")

SHOT = (
    "(upper body:1.5), (bust shot:1.4), portrait, (looking at viewer:1.4), "
    "(cute face:1.3), (youthful:1.2), (beautiful detailed eyes:1.3), (eye highlights:1.3), sparkling eyes, "
    "indoors, soft lighting, blurry background, "
)

SHOT_STAND = (
    "(from above:1.5), (high angle:1.4), (full body:1.4), (standing:1.5), (looking up at viewer:1.5), "
    "arms at sides, indoors, love hotel room, large bed, soft lighting, "
)

CHARS = {
    "riko": {
        "dir": "莉子",
        "extra_neg": ", (mature face:1.4), (sharp eyes:1.4), narrow eyes, half-closed eyes, (long eyelashes:1.2), (thick eyelashes:1.2), (smug:1.3), (smirk:1.3), (evil smile:1.3)",
        "desc": (
            "1girl, solo, (18 years old:1.3), (youthful face:1.3), (round face:1.2), soft cheeks, (petite:1.2), small breasts, "
            "(light pink hair:1.45), (medium hair:1.3), (wavy hair:1.35), (solid color hair:1.4), "
            "(blue eyes:1.5), (bright blue eyes:1.3), soft pale skin, delicate features, "
            "(large round eyes:1.3), (big eyes:1.2), (soft seductive smile:1.2), (parted lips:1.1), blush, "
            "(pink babydoll:1.6), (see-through babydoll:1.5), sheer fabric, frilled, lace trim, "
            "thin straps, (no bra:1.4), nipples visible through clothes, "
        ),
    },
    "yuzu": {
        "dir": "ゆず",
        "extra_neg": ", (pale skin:1.3), (sickly white skin:1.4)",
        "desc": (
            "1girl, solo, (18 years old:1.3), (youthful face:1.3), (round face:1.2), soft cheeks, (petite:1.2), slender, (small breasts:1.3), "
            "(honey brown hair:1.4), twintails, fluffy hair, "
            "(large round eyes:1.3), (amber eyes:1.3), (fair healthy skin tone:1.2), "
            "cheerful smile, blush, "
            "(lemon yellow babydoll:1.6), (see-through babydoll:1.5), sheer fabric, thin straps, "
            "(no bra:1.4), nipples visible through clothes, "
        ),
    },
    "kanon": {
        "dir": "かのん",
        "extra_neg": ", (mature face:1.4), (sharp eyes:1.4), narrow eyes, half-closed eyes, (long eyelashes:1.2), (thick eyelashes:1.2), (tan:1.4), (dark skin:1.4), (tanned:1.3), long hair, very long hair",
        "desc": (
            "1girl, solo, (18 years old:1.3), (youthful face:1.3), (round face:1.2), soft cheeks, (petite:1.2), (pale skin:1.3), (fair skin:1.2), narrow shoulders, slim waist, "
            "(large breasts:1.5), (huge breasts:1.2), "
            "(dark brown hair:1.4), (shoulder length hair:1.4), (medium hair:1.3), inward curled ends, bangs, "
            "(large round eyes:1.3), (big eyes:1.2), (slightly droopy eyes:1.1), (dark brown eyes:1.3), "
            "gentle expression, (shy smile:1.2), blush, "
            "(lavender babydoll:1.6), (see-through babydoll:1.5), sheer fabric, frilled neckline, "
            "thin straps, (no bra:1.4), nipples visible through clothes, "
        ),
    },
}


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--stand"]
    stand = "--stand" in sys.argv
    count = int(args[0]) if args else 2
    names = args[1:] or list(CHARS)
    rng = random.SystemRandom()
    for name in names:
        c = CHARS[name]
        out = ROOT / c["dir"] / "image"
        out.mkdir(parents=True, exist_ok=True)
        for _ in range(count):
            seed = rng.randrange(1, 2**31 - 1)
            body = g.payload({"desc": c["desc"]}, seed)
            body["prompt"] = g.PREFIX + c["desc"] + (SHOT_STAND if stand else SHOT) + g.TAIL
            body["negative_prompt"] = (
                g.NEG.replace("sitting, lying, from behind,", "sitting, lying, from behind," if stand else "full body, from behind,")
                + c["extra_neg"]
            )
            body["width"], body["height"] = (1024, 1344) if stand else (1024, 1216)
            dest = out / f"{name}_{'stand_down' if stand else 'bust'}_{seed}.png"
            req = urllib.request.Request(
                g.URL, data=json.dumps(body).encode("utf-8"),
                headers={"Content-Type": "application/json"},
            )
            print("start", name, seed, flush=True)
            with urllib.request.urlopen(req, timeout=900) as resp:
                data = json.loads(resp.read().decode("utf-8"))
            dest.write_bytes(base64.b64decode(data["images"][0]))
            dest.with_suffix(".json").write_text(
                json.dumps({"seed": seed, "prompt": body["prompt"],
                            "negative_prompt": body["negative_prompt"]},
                           ensure_ascii=False, indent=2), encoding="utf-8")
            print("done", dest, flush=True)


if __name__ == "__main__":
    main()
