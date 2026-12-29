#!/usr/bin/env python3
"""Generate Zephyr voiceovers via local VoiceStudio (localhost:3900) for #005 and #006.

Usage on macOS Terminal:
    python3 /Users/haibui/Desktop/tiktok-v2/gen_voice_005_006.py
    # Optional overrides:
    python3 /Users/haibui/Desktop/tiktok-v2/gen_voice_005_006.py --profile Zephyr --only 005
"""
import argparse
import http.client
import json
import os
import re
import subprocess
import sys
import time
import uuid
from pathlib import Path

ROOT = Path("/Users/haibui/Desktop/tiktok-v2/products")
TARGETS = [
    ROOT / "#005_tai_nghe_day_halfsun",
    ROOT / "#006_coudash_b37",
]

HOST = "localhost"
PORT = 3900
FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"
TARGET_BODY_SEC = 15.85
TARGET_MAX_SEC = 15.65


def multipart_encode(fields, file_field=None):
    boundary = "----VSBoundary" + uuid.uuid4().hex
    parts = []
    for name, value in fields:
        parts.append(f"--{boundary}\r\n".encode("utf-8"))
        parts.append(f'Content-Disposition: form-data; name="{name}"\r\n\r\n'.encode("utf-8"))
        parts.append(str(value).encode("utf-8"))
        parts.append(b"\r\n")
    if file_field:
        fname, fpath, fmime = file_field
        parts.append(f"--{boundary}\r\n".encode("utf-8"))
        parts.append(
            f'Content-Disposition: form-data; name="{fname}"; filename="{os.path.basename(fpath)}"\r\n'
            f"Content-Type: {fmime}\r\n\r\n".encode("utf-8")
        )
        with open(fpath, "rb") as f:
            parts.append(f.read())
        parts.append(b"\r\n")
    parts.append(f"--{boundary}--\r\n".encode("utf-8"))
    return b"".join(parts), f"multipart/form-data; boundary={boundary}"


def get_duration(path: Path) -> float:
    res = subprocess.run(
        [
            FFPROBE, "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", str(path),
        ],
        capture_output=True, text=True, check=True,
    )
    return float(res.stdout.strip())


def norm_words(s: str):
    s = re.sub(r"[^\w\sÀ-ỹ]", " ", s.lower())
    return [w for w in s.split() if w]


def word_coverage(expected: str, actual: str) -> float:
    ew = norm_words(expected)
    aw = norm_words(actual)
    if not ew:
        return 1.0
    i = 0
    matched = 0
    for w in ew:
        for j in range(i, min(len(aw), i + 4)):
            if aw[j] == w:
                matched += 1
                i = j + 1
                break
    return matched / len(ew)


def list_profiles():
    try:
        conn = http.client.HTTPConnection(HOST, PORT, timeout=5)
        conn.request("GET", "/profiles")
        resp = conn.getresponse()
        raw = resp.read()
        conn.close()
        if resp.status == 200:
            data = json.loads(raw.decode("utf-8", errors="ignore"))
            if isinstance(data, list):
                return data
            if isinstance(data, dict):
                return data.get("profiles", [])
    except Exception:
        pass
    return []


def post_generate(text, profile_id, engine, language, speed, out_wav: Path, retries=2) -> bool:
    fields = [
        ("text", text),
        ("language", language),
        ("profile_id", profile_id),
        ("engine", engine),
        ("speed", str(speed)),
    ]
    body, ct = multipart_encode(fields)
    for attempt in range(1, retries + 2):
        try:
            conn = http.client.HTTPConnection(HOST, PORT, timeout=180)
            conn.request("POST", "/generate", body=body, headers={"Content-Type": ct})
            resp = conn.getresponse()
            raw = resp.read()
            ctype = resp.getheader("Content-Type", "")
            conn.close()
            if resp.status == 200 and ("audio" in ctype or raw[:4] == b"RIFF"):
                out_wav.write_bytes(raw)
                return True
            print(f"[WARN] /generate HTTP {resp.status} attempt {attempt}: {raw[:180]}")
        except Exception as e:
            print(f"[ERR] /generate attempt {attempt}: {e}")
        time.sleep(1.5)
    return False


def post_transcribe(wav_path: Path):
    try:
        body, ct = multipart_encode(
            [("language", "vi")],
            file_field=("audio", str(wav_path), "audio/wav"),
        )
        conn = http.client.HTTPConnection(HOST, PORT, timeout=60)
        conn.request("POST", "/transcribe", body=body, headers={"Content-Type": ct})
        resp = conn.getresponse()
        raw = resp.read()
        conn.close()
        if resp.status == 200:
            data = json.loads(raw.decode("utf-8", errors="ignore"))
            return data.get("text") or data.get("transcript") or None
    except Exception as e:
        print(f"[WARN] /transcribe failed: {e}")
    return None


def postprocess_wav(raw_wav: Path, out_wav: Path, max_dur: float):
    raw_dur = get_duration(raw_wav)
    tempo = 1.0
    if raw_dur > max_dur:
        tempo = min(1.18, raw_dur / max_dur)
    est_dur = raw_dur / tempo
    fout = max(0.05, est_dur - 0.04)

    filters = ["highpass=f=60"]
    if abs(tempo - 1.0) >= 0.02:
        filters.append(f"atempo={tempo:.4f}")
    filters.extend([
        "loudnorm=I=-14:TP=-1.5:LRA=7",
        "afade=t=in:st=0:d=0.02",
        f"afade=t=out:st={fout:.4f}:d=0.04",
    ])
    subprocess.run(
        [
            FFMPEG, "-y", "-i", str(raw_wav),
            "-af", ",".join(filters),
            "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le",
            str(out_wav),
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    return raw_dur, get_duration(out_wav), tempo


def process_project(project_dir: Path, profile_override=None, engine_override=None):
    manifest_path = project_dir / "voice_manifest.json"
    if not manifest_path.exists():
        print(f"[SKIP] Missing manifest: {manifest_path}")
        return False

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    voice_dir = project_dir / "voice"
    voice_dir.mkdir(parents=True, exist_ok=True)

    out_wav = project_dir / manifest["audio_file"]
    raw_wav = voice_dir / (out_wav.stem + ".raw.wav")
    text = manifest["script"].strip()
    profile_id = profile_override or manifest.get("profile_id", "Zephyr")
    engine = engine_override or "omnivoice"
    language = "Vietnamese"
    speed = 1.0

    print(f"\n=== {project_dir.name} | profile={profile_id} | engine={engine} ===")
    print(f"Script ({len(text.split())} words): {text}")

    try:
        ok = post_generate(text, profile_id, engine, language, speed, raw_wav)
        if not ok:
            print(f"[FAIL] Could not generate voice for {project_dir.name}")
            return False

        stt = post_transcribe(raw_wav)
        if stt:
            cov = word_coverage(text, stt)
            print(f"  STT ({cov:.0%}): {stt}")
        else:
            print("  STT: unavailable (check audio manually)")

        raw_dur, fin_dur, tempo = postprocess_wav(raw_wav, out_wav, TARGET_MAX_SEC)
        print(f"  OK -> {out_wav} (raw={raw_dur:.2f}s -> fin={fin_dur:.2f}s, atempo={tempo:.2f}x, target<={TARGET_BODY_SEC:.2f}s)")
        return True
    finally:
        # Always clean up temporary raw WAV
        if raw_wav.exists():
            raw_wav.unlink()


def main():
    parser = argparse.ArgumentParser(description="Generate VoiceStudio voiceovers for #005 and #006")
    parser.add_argument("--profile", default=None, help="Override VoiceStudio profile_id (default: from manifest = Zephyr)")
    parser.add_argument("--engine", default=None, help="Override VoiceStudio engine (default: omnivoice)")
    parser.add_argument("--only", default=None, choices=["005", "006"], help="Only generate for one product")
    parser.add_argument("--list-profiles", action="store_true", help="List VoiceStudio profiles and exit")
    args = parser.parse_args()

    if args.list_profiles:
        profs = list_profiles()
        print(json.dumps(profs, ensure_ascii=False, indent=2) if profs else "No profiles returned (check VoiceStudio at localhost:3900).")
        return

    targets = TARGETS
    if args.only:
        targets = [p for p in TARGETS if p.name.startswith(f"#{args.only}")]

    results = {}
    for proj in targets:
        results[proj.name] = process_project(proj, args.profile, args.engine)

    print("\n=== SUMMARY ===")
    for name, ok in results.items():
        print(f"  {name}: {'PASS' if ok else 'FAIL'}")

    if not all(results.values()):
        sys.exit(1)


if __name__ == "__main__":
    main()
