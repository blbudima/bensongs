#!/usr/bin/env python3
"""Runs ON BENSON'S MAC side (the device shell, which has ffprobe): lists every audio file with its length,
codec, bitrate and tags. Skips the folder's own scripts and anything that is not audio.
Usage: python3 scan.py "<songs folder>" "<out scan.json>"
Long files (over 20 minutes) are reported so they can be moved to the review folder; they stay in the scan.
"""
import os, json, subprocess, sys
root = sys.argv[1]; out = []
AUDIO = ('m4a', 'wav', 'mp3', 'flac', 'aiff', 'aif')
for dp, dn, fn in os.walk(root):
    for f in fn:
        if f.lower().rsplit('.', 1)[-1] not in AUDIO:
            continue
        p = os.path.join(dp, f)
        try:
            j = json.loads(subprocess.run(['ffprobe', '-v', 'quiet', '-print_format', 'json', '-show_format', '-show_streams', p],
                                          capture_output=True, text=True, timeout=30).stdout or '{}')
        except Exception:
            j = {}
        fmt = j.get('format', {}); tags = {k.lower(): v for k, v in fmt.get('tags', {}).items()}
        a = [s for s in j.get('streams', []) if s.get('codec_type') == 'audio']
        a = a[0] if a else {}
        out.append(dict(path=os.path.relpath(p, root), size=os.path.getsize(p), mtime=os.path.getmtime(p),
                        dur=float(fmt.get('duration') or 0), codec=a.get('codec_name'), br=int(fmt.get('bit_rate') or 0),
                        sr=a.get('sample_rate'), bits=a.get('bits_per_raw_sample') or a.get('bits_per_sample'),
                        title=tags.get('title'), artist=tags.get('artist'), album=tags.get('album'), genre=tags.get('genre'),
                        date=tags.get('date')))
json.dump(out, open(sys.argv[2], 'w'))
print(len(out), "audio files")
for x in out:
    if x['dur'] > 1200:
        print("LONG (probably a DJ set):", round(x['dur'] / 60), "min", x['path'])
    if os.sep in x['path']:
        print("IN A SUBFOLDER:", x['path'])
