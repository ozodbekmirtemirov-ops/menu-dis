"""Ч.4: склейка реплик v1..v8.wav -> voice.wav + cues.json (pre 0.3, пауза 0.35, вокруг рекламы 0.6, хвост 1.2). Usage: part4_voice.py dir"""
import sys, json, wave, numpy as np
D = sys.argv[1]; SR = 44100; AD = 4
def rd(p):
    with wave.open(p) as w: return np.frombuffer(w.readframes(w.getnframes()), np.int16)
parts, t, cues = [np.zeros(int(.3 * SR), np.int16)], .3, []
for i in range(8):
    a = rd(f"{D}/v{i+1}.wav"); cues.append([round(t, 3), round(t + len(a) / SR, 3)]); parts.append(a); t += len(a) / SR
    g = 1.2 if i == 7 else (.6 if i in (AD - 1, AD) else .35); parts.append(np.zeros(int(g * SR), np.int16)); t += g
v = np.concatenate(parts)
with wave.open(f"{D}/voice.wav", "w") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(v.tobytes())
json.dump({"cues": cues, "dur": round(len(v) / SR, 3)}, open(f"{D}/cues.json", "w")); print(cues, len(v) / SR)
