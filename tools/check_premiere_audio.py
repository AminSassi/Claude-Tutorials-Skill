"""Verify that word timestamps from the source MP3 map 1:1 onto Premiere's timeline (step 1).

ElevenLabs MP3s are often reported LONGER by Premiere than by ffprobe (Premiere pads silence at the end, e.g. 126.04 s
decoded vs 127.39 s in Premiere). That padding is harmless ONLY if the start is not offset. This script decodes the MP3
and cross-correlates it against Premiere's conformed cache file (*.cfa, float32 mono 44.1 kHz) at several points.
All lags must be 0.000 -> timeline time = clip start + transcript time.

usage: python check_premiere_audio.py VOICE.mp3 [CACHE.cfa]
       (cache defaults to %APPDATA%/Adobe/Common/Media Cache Files/<mp3 name> 44100.cfa)
"""
import os, pathlib, shutil, subprocess, sys
import numpy as np

FF = os.environ.get("FFMPEG", shutil.which("ffmpeg") or "ffmpeg")
mp3 = pathlib.Path(sys.argv[1])
cfa = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else pathlib.Path(os.environ["APPDATA"]) / "Adobe/Common/Media Cache Files" / f"{mp3.name} 44100.cfa"
ref = np.frombuffer(subprocess.run([FF, "-v", "error", "-i", str(mp3), "-ac", "1", "-ar", "44100", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
a = np.fromfile(cfa, np.float32)
print(f"decoded mp3: {len(ref) / 44100:.3f}s   premiere cache: {len(a) / 44100:.3f}s")
def lag(T):
    seg = ref[int(44100 * T):int(44100 * (T + 6))]; x = a[int(44100 * max(T - 3, 0)):int(44100 * (T + 9))]
    r = np.correlate(np.abs(x[::20]), np.abs(seg[::20]), "valid"); return round((r.argmax() * 20) / 44100 - min(T, 3), 3)
dur = len(ref) / 44100
pts = [5, dur * .35, dur * .7, dur - 9]
res = [(round(T, 1), lag(T)) for T in pts]; print("lag at", res)
print("OK: no offset" if all(l == 0 for _, l in res) else "!! OFFSET: shift word times by the lag before planning shots")
