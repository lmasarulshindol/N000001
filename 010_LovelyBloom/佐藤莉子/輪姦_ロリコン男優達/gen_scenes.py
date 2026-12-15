"""輪姦_ロリコン男優達 シーン画像生成。

佐藤莉子(18歳・成人)のSD正本は 001_BabyDoll/_rp_sd_riko.json。
positive先頭とnegativeは .cursor/rules/sd-required-prompts.mdc の必須タグをそのまま使う。
"""
from __future__ import annotations

import base64
import json
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OUT = HERE / "画像"
URL = "http://127.0.0.1:7860/sdapi/v1/txt2img"

CANON = json.loads((ROOT / "001_BabyDoll" / "_rp_sd_riko.json").read_text(encoding="utf-8"))

PREFIX = "score_9, score_8_up, score_7_up, rating_safe, source_anime, year_2024, masterpiece, ultra detailed, cinematic lighting,nsfw,Uncensored, "
NEG_REQUIRED = (
    "score_4, score_5, score_6, (worst quality), (low quality), (bad anatomy), text, watermark, signaturescore_4, score_5, score_6, (worst quality), (low quality), (bad anatomy), text, watermark, signature,\n"
    "worst quality, low quality, bad anatomy, extra fingers, deformed eyes, deformed ears, animal ears, elf ears, ahegao, tongue out, hair ornament, jewelry, earrings, piercing, tattoo, mature body, tall, adult woman, censored, mosaic, watermark, signature, text, lens flare,multiple heads, mutated head, extra body parts, deformed, bad anatomy, two faces,censored"
)

HEROINE = CANON["heroine_core"]
OUTFIT = CANON["outfit_default"]
MALE = CANON["male_hetero_core"]
LOCATION = CANON["location_studio_white"]
FEMALE_NEG = ",".join(
    [CANON["eye_negative_extra"], CANON["skin_negative_extra"], CANON["hair_negative_extra"]]
)
MALE_NEG = CANON["male_negative_extra"]
MULTI_MALE = "(1girl, 3boys:1.35), (group sex:1.35), (gangbang:1.3), faceless male, adult man, dark-skinned male, short black hair, nude male, three men:1.3"
PRIVATE = (
    "navy blue tailored blazer, gold buttons, white dress shirt, large burgundy ribbon bow, "
    "grey plaid pleated skirt, black kneehigh socks, brown loafers"
)
SOLO_NEG = ", 2girls, multiple girls, duplicate character, twins, reflection, mirror image, second girl"

SCENES = [
    {
        "file": "scene01_intro",
        "seed": 20260901,
        "w": 1024,
        "h": 1344,
        "prompt": HEROINE + ", (solo:1.6), (only one girl:1.5), " + PRIVATE + ", sitting on chair, interview, (smug:1.35), (smirk:1.3), looking at viewer, blush, indoors, studio interview",
        "neg_extra": FEMALE_NEG + SOLO_NEG + ", standing, full body standing",
    },
    {
        "file": "scene02_meeting",
        "seed": 20261002,
        "w": 1344,
        "h": 1024,
        "prompt": HEROINE + ", " + OUTFIT + ", (1girl, 3boys:1.4), (three adult men:1.35), (clothed male:1.5), shirt, slacks, fully clothed men, three adult men standing close around bed in foreground, men full bodies visible close to camera, looking at girl, girl sitting on bed edge between men, height difference:1.45, looking at viewer, blush, " + LOCATION,
        "neg_extra": FEMALE_NEG + "," + MALE_NEG + ", nude male, penis, sex, erection, naked, undressed, distant men, tiny men, background men, far away men, small background figures",
    },
    {
        "file": "scene03_foreplay",
        "seed": 20260803,
        "w": 1344,
        "h": 1024,
        "prompt": HEROINE + ", " + OUTFIT + ", " + MULTI_MALE + ", (thigh job:1.45), (handjob:1.35), lotion on thighs, kneeling between thighs, two men watching in background, " + LOCATION,
        "neg_extra": FEMALE_NEG + "," + MALE_NEG,
    },
    {
        "file": "scene04_cowgirl",
        "seed": 20260804,
        "w": 1344,
        "h": 1024,
        "prompt": HEROINE + ", " + OUTFIT + ", " + MALE + ", (cowgirl position:1.5), straddling, vaginal penetration, (creampie:1.35), (cum in pussy:1.3), faceless male lying on bed, girl on top, bouncing breasts, " + LOCATION,
        "neg_extra": FEMALE_NEG + "," + MALE_NEG,
    },
    {
        "file": "scene05_carrying",
        "seed": 20260805,
        "w": 1344,
        "h": 1024,
        "prompt": HEROINE + ", " + OUTFIT + ", " + MULTI_MALE + ", (carrying sex:1.45), standing sex, vaginal penetration, leg lock, hug, (groping:1.3), one man carrying girl, two men beside, " + LOCATION,
        "neg_extra": FEMALE_NEG + "," + MALE_NEG,
    },
    {
        "file": "scene06_gangbang",
        "seed": 20260806,
        "w": 1344,
        "h": 1024,
        "prompt": HEROINE + ", " + OUTFIT + ", " + MULTI_MALE + ", (gangbang:1.45), vaginal penetration, missionary position, fellatio, (cum in mouth:1.3), (cum in pussy:1.3), groping breasts, hand on clitoris, man at head of bed, man beside bed, " + LOCATION,
        "neg_extra": FEMALE_NEG + "," + MALE_NEG,
    },
    {
        "file": "scene07_after",
        "seed": 20260807,
        "w": 1344,
        "h": 1024,
        "prompt": HEROINE + ", " + OUTFIT + ", " + MULTI_MALE + ", (after sex:1.4), sitting on messy bed, legs spread, (cum dripping:1.35), semen on thighs, peace sign, (smug:1.35), looking at viewer, three faceless men sitting beside bed, " + LOCATION,
        "neg_extra": FEMALE_NEG + "," + MALE_NEG,
    },
    {
        "file": "scene08_ending",
        "seed": 20260908,
        "w": 1024,
        "h": 1344,
        "prompt": HEROINE + ", (solo:1.6), (only one girl:1.5), " + PRIVATE + ", standing, full body, (peace sign:1.25), waving hand, (gentle smile:1.3), looking at viewer, blush, indoors, studio",
        "neg_extra": FEMALE_NEG + SOLO_NEG + ", sitting, chair, sitting on chair",
    },
]


def payload(scene: dict) -> dict:
    return {
        "prompt": PREFIX + scene["prompt"] + ", flat color, cel shading, clean lineart",
        "negative_prompt": NEG_REQUIRED + "," + scene["neg_extra"],
        "steps": 28,
        "width": scene["w"],
        "height": scene["h"],
        "cfg_scale": 5.5,
        "sampler_name": "Euler a",
        "scheduler": "Automatic",
        "seed": scene["seed"],
        "batch_size": 1,
        "n_iter": 1,
        "enable_hr": True,
        "hr_scale": 1.5,
        "hr_upscaler": "R-ESRGAN 4x+ Anime6B",
        "hr_second_pass_steps": 15,
        "denoising_strength": 0.25,
        "hr_additional_modules": ["Use same choices"],
        "save_images": False,
        "send_images": True,
        "override_settings": {
            "sd_model_checkpoint": "waiIllustriousSDXL_v170.safetensors",
            "CLIP_stop_at_last_layers": 2,
        },
        "override_settings_restore_afterwards": False,
    }


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for scene in SCENES:
        dest = OUT / f"{scene['file']}.png"
        if dest.exists() and dest.stat().st_size > 10000:
            print("skip", dest.name, flush=True)
            continue
        body = payload(scene)
        req = urllib.request.Request(
            URL,
            data=json.dumps(body).encode("utf-8"),
            headers={"Content-Type": "application/json"},
        )
        print("start", dest.name, flush=True)
        with urllib.request.urlopen(req, timeout=900) as resp:
            data = json.loads(resp.read().decode("utf-8"))
        dest.write_bytes(base64.b64decode(data["images"][0]))
        dest.with_suffix(".json").write_text(
            json.dumps(
                {
                    "scene": scene["file"],
                    "seed": scene["seed"],
                    "prompt": body["prompt"],
                    "negative_prompt": body["negative_prompt"],
                },
                ensure_ascii=False,
                indent=2,
            ),
            encoding="utf-8",
        )
        print("done", dest.name, flush=True)
    print("all scenes complete", flush=True)


if __name__ == "__main__":
    main()
