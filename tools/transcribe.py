import sys, json, os, subprocess, numpy as np
from faster_whisper import WhisperModel

model_name = sys.argv[1]
out_dir = sys.argv[2]
files = sys.argv[3:]
model = WhisperModel(model_name, device="cpu", compute_type="int8", cpu_threads=2)
os.makedirs(out_dir, exist_ok=True)
for f in files:
    base = os.path.splitext(os.path.basename(f))[0]
    out = os.path.join(out_dir, base + ".json")
    if os.path.exists(out):
        continue
    pcm = subprocess.run(["ffmpeg","-loglevel","error","-i",f,"-ac","1","-ar","16000","-f","s16le","-"],capture_output=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32)/32768.0
    segs, info = model.transcribe(audio, language="fr", word_timestamps=True, vad_filter=True, beam_size=1)
    data = []
    for s in segs:
        data.append({"start": s.start, "end": s.end, "text": s.text.strip(),
                     "words": [{"s": w.start, "e": w.end, "w": w.word} for w in (s.words or [])]})
    with open(out, "w") as fh:
        json.dump(data, fh, ensure_ascii=False)
    print("done", base, info.duration, flush=True)
