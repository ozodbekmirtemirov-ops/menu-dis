"""Подготовка реплики Speko (18.12): WAV -> обрезка тишины по краям, паузы внутри ужаты до 0.2 с, atempo.
Usage: voice_prep.py in.wav out.wav [atempo=1.15]"""
import subprocess, sys
src, out = sys.argv[1], sys.argv[2]; tempo = sys.argv[3] if len(sys.argv) > 3 else "1.15"
af = ("silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05,"
      "silenceremove=stop_periods=-1:stop_duration=0.2:stop_threshold=-40dB:stop_silence=0.2,"
      f"areverse,silenceremove=start_periods=1:start_threshold=-40dB:start_silence=0.05,areverse,atempo={tempo}")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", src, "-af", af, "-ar", "44100", "-ac", "1", out], check=True)
