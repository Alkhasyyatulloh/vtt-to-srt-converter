import argparse, re, sys
TS = re.compile(r"((?:\d{2}:)?\d{2}:\d{2})\.(\d{3})\s*-->\s*((?:\d{2}:)?\d{2}:\d{2})\.(\d{3})")
TAG = re.compile(r"<[^>]+>")
def _norm(ts):
    parts = ts.split(":")
    if len(parts) == 2: parts = ["00"] + parts
    return ":".join(p.zfill(2) for p in parts)
def vtt_to_srt(text):
    text = text.replace("\r\n", "\n").lstrip("\ufeff")
    cues = []
    for block in re.split(r"\n\s*\n", text):
        lines = [l.rstrip() for l in block.strip().splitlines() if l.strip()]
        if not lines or lines[0].startswith("WEBVTT") or lines[0].startswith("NOTE"):
            continue
        idx = next((i for i, l in enumerate(lines) if "-->" in l), None)
        if idx is None: continue
        m = TS.search(lines[idx])
        if not m: continue
        body = TAG.sub("", "\n".join(lines[idx+1:])).strip()
        if not body: continue
        cues.append((_norm(m.group(1)) + "," + m.group(2), _norm(m.group(3)) + "," + m.group(4), body))
    return "\n\n".join(f"{i}\n{s} --> {e}\n{b}" for i, (s, e, b) in enumerate(cues, 1)) + ("\n" if cues else "")
def main(argv=None):
    p = argparse.ArgumentParser(description="Convert WebVTT to SRT")
    p.add_argument("input"); p.add_argument("-o", "--output")
    a = p.parse_args(argv)
    result = vtt_to_srt(open(a.input, encoding="utf-8-sig").read())
    if a.output: open(a.output, "w", encoding="utf-8").write(result)
    else: sys.stdout.write(result)
    return 0
if __name__ == "__main__": raise SystemExit(main())
