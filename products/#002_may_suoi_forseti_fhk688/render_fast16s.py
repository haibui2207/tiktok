#!/usr/bin/env python3
"""2-step deadlock-free merge: 0.45s THUMB cover + 15.85s body (clips/1.mp4 + 2.mp4 + Zephyr voice) -> output/final_fast16s.mp4."""
import subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

BASE = Path(__file__).resolve().parent
THUMB = BASE / "output" / "THUMB_1080x1920.png"
C1 = BASE / "clips" / "1.mp4"
C2 = BASE / "clips" / "2.mp4"
VO = BASE / "voice" / "fhk688_fast16s_zephyr.wav"
OUT = BASE / "output" / "final_fast16s.mp4"
OVERLAY = BASE / "output" / "_kt_overlay.png"
COVER_MP4 = BASE / "output" / "_cover.mp4"
BODY_MP4 = BASE / "output" / "_body.mp4"
LIST_TXT = BASE / "output" / "_concat.txt"
FFMPEG = "/opt/homebrew/bin/ffmpeg"

def make_kt_pill(text: str, out_path: Path) -> None:
    font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial Bold.ttf", 34)
    tmp = Image.new("RGBA", (10, 10), (0, 0, 0, 0))
    bbox = ImageDraw.Draw(tmp).textbbox((0, 0), text, font=font)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad_x, pad_y = 24, 15
    w, h = tw + pad_x * 2, th + pad_y * 2
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((0, 0, w - 1, h - 1), radius=18, fill=(15, 18, 22, 165), outline=(255, 255, 255, 95), width=2)
    d.text((pad_x - bbox[0], pad_y - bbox[1]), text, font=font, fill=(255, 255, 255, 245))
    img.save(out_path, "PNG")

def main():
    for p in (THUMB, C1, C2, VO):
        if not p.exists():
            raise FileNotFoundError(f"Missing required file: {p}")

    OUT.parent.mkdir(parents=True, exist_ok=True)
    make_kt_pill("KT: 90cm x 30cm x 12cm", OVERLAY)

    # Step 1: 0.45s opening cover with silent matching 48kHz mono AAC
    subprocess.run([
        FFMPEG, "-y",
        "-loop", "1", "-t", "0.45", "-i", str(THUMB),
        "-f", "lavfi", "-t", "0.45", "-i", "anullsrc=channel_layout=mono:sample_rate=48000",
        "-vf", "scale=1080:1920,fps=30,format=yuv420p,setsar=1",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
        "-shortest", str(COVER_MP4),
    ], check=True)

    # Step 2: 15.85s body (8.0s + 8.0s xfade smoothright 0.15s) + PNG pill + Zephyr voice (-14 LUFS)
    fc = (
        "[0:v]trim=0:8.0,setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p,setsar=1[v0];"
        "[1:v]trim=0:8.0,setpts=PTS-STARTPTS,scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p,setsar=1[v1];"
        "[v0][v1]xfade=transition=smoothright:duration=0.15:offset=7.85[vx];"
        "[vx][3:v]overlay=44:108:eof_action=pass[vout];"
        "[2:a]adelay=80|80,loudnorm=I=-14:TP=-1.5:LRA=7,apad=pad_dur=0.5[aout]"
    )
    subprocess.run([
        FFMPEG, "-y",
        "-i", str(C1), "-i", str(C2), "-i", str(VO),
        "-loop", "1", "-t", "15.85", "-i", str(OVERLAY),
        "-filter_complex", fc,
        "-map", "[vout]", "-map", "[aout]",
        "-t", "15.85",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
        str(BODY_MP4),
    ], check=True)

    # Step 3: Clean lossless concat
    LIST_TXT.write_text(f"file '{COVER_MP4.name}'\nfile '{BODY_MP4.name}'\n", encoding="utf-8")
    subprocess.run([
        FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", str(LIST_TXT),
        "-c", "copy", "-movflags", "+faststart", str(OUT),
    ], check=True)

    for tmp in (OVERLAY, COVER_MP4, BODY_MP4, LIST_TXT):
        if tmp.exists():
            tmp.unlink()
    print(f"Done: {OUT}")

if __name__ == "__main__":
    main()
