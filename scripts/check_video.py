"""Decode both tracks, verify duration and optionally sample twelve frames."""
import argparse
import re
import shutil
import subprocess
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("movie", type=Path)
parser.add_argument("--seconds", type=float)
parser.add_argument("--sheet", type=Path, help="New contact sheet path (jpg or png)")
parser.add_argument("--ffmpeg", default=shutil.which("ffmpeg"))
args = parser.parse_args()
if not args.ffmpeg:
    try:
        import imageio_ffmpeg
        args.ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
    except ImportError:
        parser.error("Supply --ffmpeg or install imageio-ffmpeg")
if not args.movie.is_file():
    parser.error("Missing movie")
base = [args.ffmpeg, "-nostdin", "-hide_banner", "-n", "-xerror", "-i", str(args.movie.resolve())]
result = subprocess.run(base + ["-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-"],
                        stderr=subprocess.PIPE, encoding="utf8", errors="replace")
if result.returncode:
    raise SystemExit(result.stderr[-1200:])
info = result.stderr.split("Stream mapping:")[0]
match = re.search(r"Duration: (\d+):(\d+):([\d.]+)", info)
if not match:
    raise SystemExit("No duration in container")
h, m, s = map(float, match.groups())
duration = h*3600 + m*60 + s
print(f"{duration:.2f}s")
for line in info.splitlines():
    if "Video:" in line or "Audio:" in line:
        print(line.strip())
if args.seconds is not None and abs(duration-args.seconds) > .1:
    raise SystemExit(f"Expected {args.seconds}s")
if args.sheet:
    if args.sheet.suffix.lower() not in (".jpg", ".png") or duration <= 0:
        parser.error("Need JPG/PNG destination and positive duration")
    vf = f"fps=12/{duration},scale=320:-2,tile=4x3"
    subprocess.run(base + ["-v", "error", "-vf", vf, "-frames:v", "1",
                           "-q:v", "2", str(args.sheet.resolve())], check=True)
    if not args.sheet.is_file() or not args.sheet.stat().st_size:
        raise SystemExit("No sheet created")
