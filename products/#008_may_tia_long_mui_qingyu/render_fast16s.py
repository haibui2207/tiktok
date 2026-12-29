#!/usr/bin/env python3
"""2-step deadlock-free FFmpeg merge for #008_may_tia_long_mui_qingyu (tiktok v2.5.0).

Step 1: Render output/_cover.mp4 (0.45s silent 48kHz mono AAC from THUMB_1080x1920.png)
Step 2: Render output/_body.mp4 (~15.85s xfade smoothright 0.15s + voice loudnorm -14 LUFS)
Step 3: Lossless concat (_cover.mp4 + _body.mp4) -> output/final_fast16s.mp4
"""
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CLIPS = ROOT / "clips"
VOICE = ROOT / "voice" / "qingyu_fast16s_zephyr.wav"
OUT = ROOT / "output"
THUMB = OUT / "THUMB_1080x1920.png"
FFMPEG = "/opt/homebrew/bin/ffmpeg"

CLIP1 = CLIPS / "1.mp4"
CLIP2 = CLIPS / "2.mp4"
COVER_MP4 = OUT / "_cover.mp4"
BODY_MP4 = OUT / "_body.mp4"
CONCAT_TXT = OUT / "_concat.txt"
FINAL_MP4 = OUT / "final_fast16s.mp4"


def run(cmd):
    print(">>", " ".join(str(c) for c in cmd))
    subprocess.run(cmd, check=True)


def main():
    for req in (CLIP1, CLIP2, VOICE, THUMB):
        if not req.exists():
            raise FileNotFoundError(f"Missing required input: {req}")

    run([
        FFMPEG, "-y",
        "-loop", "1", "-t", "0.45", "-i", str(THUMB),
        "-f", "lavfi", "-t", "0.45", "-i", "anullsrc=channel_layout=mono:sample_rate=48000",
        "-vf", "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-ar", "48000", "-ac", "1", "-b:a", "128k",
        "-shortest", str(COVER_MP4),
    ])

    # Trim clip 1 before the 6.75s-7.00s jump-cut back to wide shot,
    # then apply a gentle ~1.19x slow-down (6.70s -> 8.00s) to keep full 15.85s body.
    filter_complex = (
        "[0:v]trim=0:6.70,setpts=(8.00/6.70)*(PTS-STARTPTS),scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p,setsar=1[v0];"
        "[1:v]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p,setsar=1[v1];"
        "[v0][v1]xfade=transition=smoothright:duration=0.15:offset=7.85,format=yuv420p[vout];"
        "[2:a]loudnorm=I=-14:TP=-1.5:LRA=7,aresample=48000,apad=whole_dur=15.85[aout]"
    )
    run([
        FFMPEG, "-y",
        "-i", str(CLIP1),
        "-i", str(CLIP2),
        "-i", str(VOICE),
        "-filter_complex", filter_complex,
        "-map", "[vout]", "-map", "[aout]",
        "-t", "15.85",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-ar", "48000", "-ac", "1", "-b:a", "128k",
        str(BODY_MP4),
    ])

    CONCAT_TXT.write_text(f"file '{COVER_MP4.resolve()}'\nfile '{BODY_MP4.resolve()}'\n", encoding="utf-8")
    run([
        FFMPEG, "-y",
        "-f", "concat", "-safe", "0", "-i", str(CONCAT_TXT),
        "-c", "copy", "-movflags", "+faststart",
        str(FINAL_MP4),
    ])
    print(f"DONE -> {FINAL_MP4}")


if __name__ == "__main__":
    main()
