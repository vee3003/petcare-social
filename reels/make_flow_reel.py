"""PetCare Flow reel maker: one AI clip from Google Flow, keeping its own sound.

Takes a clip Vee made in Google Flow (Veo), trims the frame edge where Flow puts its
small "Veo" mark (the AI label is switched on in Instagram/Facebook when posting,
so the disclosure stays), scales it to 1080x1920, adds timed subtitle-style captions
and the PetCare tag, and evens out the sound: Flow's voices come out hot (about
-15 LUFS with peaks touching 0 dB), so they are compressed gently and brought to a
calmer level with true-peak headroom.

Usage:
    python3 reels/make_flow_reel.py reels/specs/flow-ep01.json reels/out/2026-10-08-vaccine-card-interview.mp4 --clips DIR

Spec:
{
  "clip": "clip1.mp4",
  "crop": [0, 0, 680, 1208],          # x, y, w, h in the clip's pixels (optional; 9:16)
  "captions": [{"t0": 0.0, "t1": 2.65, "text": "Sir, where's your [[vaccine card]]?", "pos": "top"}],
  "tag": "Every vaccine, one place · petcareapp.org",
  "tag_secs": 1.5,
  "tag_pos": "top",                    # top | bottom (default bottom)
  "loudness": -20                      # integrated LUFS target (optional)
}
[[text]] = teal. Clips stay OUTSIDE the repo (--clips, $PETCARE_CLIPS or reels/clips/).
"""
import argparse, json, pathlib, shutil, subprocess, tempfile
from make_reel import find_clip, probe
from make_clip_reel import caption_page, tag_page, shoot_png


def duration(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(path)],
                         capture_output=True, text=True, check=True).stdout
    return float(out.strip())


def loudness_filter(src, target, work):
    """Two-pass loudnorm after a gentle compressor; returns the -af string for the second pass."""
    pre = "highpass=f=70,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=1"
    first = f"{pre},loudnorm=I={target}:TP=-3:LRA=7:print_format=json"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(src), "-af", first, "-f", "null", "-"],
                       capture_output=True, text=True)
    txt = r.stderr[r.stderr.rfind("{"):r.stderr.rfind("}") + 1]
    m = json.loads(txt)
    return (f"{pre},loudnorm=I={target}:TP=-3:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:"
            f"measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")


def render(spec_path, out_path, clips_dir=None):
    spec = json.loads(pathlib.Path(spec_path).read_text(encoding="utf-8"))
    clip = find_clip(spec["clip"], clips_dir)
    w, h = probe(clip)
    dur = duration(clip)
    work = pathlib.Path(tempfile.mkdtemp(prefix="flowreel-"))
    caps = spec.get("captions", [])
    pages = {f"cap{i}": caption_page(c["text"], c.get("pos", "top")) for i, c in enumerate(caps)}
    if spec.get("tag"):
        tag_html = tag_page(spec["tag"])
        if spec.get("tag_pos", "bottom") == "top":   # keeps the tag off the animal when it lies down at the end
            tag_html = tag_html.replace("bottom:430px", "top:330px")
        pages["tag"] = tag_html
    pngs = shoot_png(pages, work)

    x, y, cw, ch = spec.get("crop", [0, 0, w, h])
    fc = f"[0:v]crop={cw}:{ch}:{x}:{y},scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,setsar=1,format=yuv420p[v0];"
    inputs, cur, n = ["-i", str(clip)], "v0", 1
    for i, c in enumerate(caps):
        inputs += ["-loop", "1", "-t", f"{dur}", "-i", str(pngs[f"cap{i}"])]
        fc += f"[{n}:v]format=rgba[c{n}];[{cur}][c{n}]overlay=0:0:enable='between(t,{c['t0']},{c['t1']})'[v{n}];"
        cur, n = f"v{n}", n + 1
    if "tag" in pngs:
        t0 = max(0.0, dur - float(spec.get("tag_secs", 1.5)))
        inputs += ["-loop", "1", "-t", f"{dur}", "-i", str(pngs["tag"])]
        fc += f"[{n}:v]format=rgba[c{n}];[{cur}][c{n}]overlay=0:0:enable='gte(t,{t0:.2f})'[v{n}];"
        cur, n = f"v{n}", n + 1
    fc += f"[{cur}]format=yuv420p[vout];"
    af = loudness_filter(clip, spec.get("loudness", -19), work)
    fc += f"[0:a]{af},afade=t=out:st={dur - 0.25:.2f}:d=0.25,aresample=48000[aout]"

    out_path = pathlib.Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", fc,
                    "-map", "[vout]", "-map", "[aout]", "-t", f"{dur}",
                    "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(out_path)], check=True)
    for label, t in (("0", 0.05), ("a", dur * 0.4), ("b", dur * 0.7), ("c", dur - 0.3)):
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.3f}", "-i", str(out_path),
                        "-frames:v", "1", "-q:v", "3", str(out_path.with_suffix(f".check-{label}.jpg"))], check=True)
    shutil.rmtree(work)
    print(f"{spec_path} -> {out_path} ({dur:.1f}s)")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description="Finish a Google Flow clip as a PetCare reel.")
    ap.add_argument("spec")
    ap.add_argument("out")
    ap.add_argument("--clips", help="folder holding the clip (never inside the repo)")
    a = ap.parse_args()
    render(a.spec, a.out, a.clips)
