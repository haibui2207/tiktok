#!/usr/bin/env python3
"""Generate Zephyr voiceover via local VoiceStudio (localhost:3900) for #008."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gen_voice_005_006 as vs

PROJ = Path("/Users/haibui/Desktop/tiktok-v2/products/#008_may_tia_long_mui_qingyu")

if __name__ == "__main__":
    ok = vs.process_project(PROJ)
    sys.exit(0 if ok else 1)
