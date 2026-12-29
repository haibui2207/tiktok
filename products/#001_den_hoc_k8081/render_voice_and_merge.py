import http.client
import json
import os
import re
import subprocess
import time
import uuid

PROJECT_DIR = "/Users/haibui/Desktop/tiktok-v2/products/#001_den_hoc_k8081"
MANIFEST_PATH = os.path.join(PROJECT_DIR, "voice_manifest.json")
VOICE_DIR = os.path.join(PROJECT_DIR, "voice")
CLIPS_DIR = os.path.join(PROJECT_DIR, "clips")
OUT_DIR = os.path.join(PROJECT_DIR, "output")

FFMPEG = "/opt/homebrew/bin/ffmpeg"
FFPROBE = "/opt/homebrew/bin/ffprobe"

HOST = "localhost"
PORT = 3900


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


def get_duration(path):
    res = subprocess.run(
        [FFPROBE, "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", path],
        capture_output=True, text=True, check=True,
    )
    return float(res.stdout.strip())


def norm_words(s):
    s = re.sub(r"[^\w\sÀ-ỹ]", " ", s.lower())
    return [w for w in s.split() if w]


def word_coverage(expected, actual):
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


def post_generate(text, profile_id, engine, language, speed, out_wav, retries=2):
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
                with open(out_wav, "wb") as f:
                    f.write(raw)
                return True
            print(f"[WARN] /generate HTTP {resp.status} attempt {attempt}: {raw[:120]}")
        except Exception as e:
            print(f"[ERR] /generate attempt {attempt}: {e}")
        time.sleep(1.5)
    return False


def post_transcribe(wav_path):
    try:
        body, ct = multipart_encode(
            [("language", "vi")],
            file_field=("audio", wav_path, "audio/wav"),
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


def main():
    os.makedirs(VOICE_DIR, exist_ok=True)
    os.makedirs(OUT_DIR, exist_ok=True)

    with open(MANIFEST_PATH, "r", encoding="utf-8") as f:
        items = json.load(f)

    muxed_clips = []
    for idx, item in enumerate(items, 1):
        did = item["dialogue_id"]
        text = item["text"]
        clip_path = os.path.join(CLIPS_DIR, f"{idx}.mp4")
        raw_wav = os.path.join(VOICE_DIR, f"{did}_scene{idx}.raw.wav")
        final_wav = os.path.join(VOICE_DIR, f"{did}_scene{idx}.wav")

        print(f"\n=== {did} ({item['scene']}) | profile={item['profile_id']} ===")
        ok = post_generate(
            text=text,
            profile_id=item["profile_id"],
            engine=item["engine"],
            language=item["language"],
            speed=item["speed"],
            out_wav=raw_wav,
        )
        if not ok:
            raise RuntimeError(f"VoiceStudio generation failed for {did}")

        stt = post_transcribe(raw_wav)
        if stt:
            cov = word_coverage(text, stt)
            print(f"  STT ({cov:.0%}): {stt}")
        else:
            print("  STT: unavailable")

        # Post-process audio cleanly
        raw_dur = get_duration(raw_wav)
        clip_dur = get_duration(clip_path)
        target_max = max(1.0, clip_dur - 0.35)
        tempo = 1.0
        if raw_dur > target_max:
            tempo = min(1.18, raw_dur / target_max)
        est_dur = raw_dur / tempo
        fout = max(0.05, est_dur - 0.04)

        filters = ["highpass=f=60"]
        if abs(tempo - 1.0) >= 0.02:
            filters.append(f"atempo={tempo:.4f}")
        filters.extend([
            "loudnorm=I=-16:TP=-1.5:LRA=7",
            "afade=t=in:st=0:d=0.02",
            f"afade=t=out:st={fout:.4f}:d=0.04",
        ])
        subprocess.run(
            [FFMPEG, "-y", "-i", raw_wav, "-af", ",".join(filters),
             "-ar", "48000", "-ac", "1", "-c:a", "pcm_s16le", final_wav],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        os.remove(raw_wav)

        fin_dur = get_duration(final_wav)
        print(f"  WAV ready: {final_wav} (raw={raw_dur:.2f}s -> fin={fin_dur:.2f}s, atempo={tempo:.2f}x, clip={clip_dur:.2f}s)")

        # Align WAV start smoothly (0.2s head pad so speech breathes inside 8s clip)
        pad_ms = 200
        mux_path = os.path.join(OUT_DIR, f"mux_{idx}.mp4")
        subprocess.run(
            [
                FFMPEG, "-y",
                "-i", clip_path,
                "-i", final_wav,
                "-filter_complex",
                f"[1:a]adelay={pad_ms}|{pad_ms},apad=pad_dur={clip_dur:.2f}[aout]",
                "-map", "0:v:0",
                "-map", "[aout]",
                "-t", f"{clip_dur:.2f}",
                "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "1",
                mux_path,
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        muxed_clips.append(mux_path)

    # Concat all 3 muxed clips into final_video.mp4
    concat_txt = os.path.join(OUT_DIR, "concat.txt")
    with open(concat_txt, "w", encoding="utf-8") as f:
        for p in muxed_clips:
            f.write(f"file '{p}'\n")
    final_mp4 = os.path.join(OUT_DIR, "final_video.mp4")
    subprocess.run(
        [FFMPEG, "-y", "-f", "concat", "-safe", "0", "-i", concat_txt, "-c", "copy", final_mp4],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    print(f"\nDONE -> {final_mp4} ({get_duration(final_mp4):.2f}s)")


if __name__ == "__main__":
    main()
