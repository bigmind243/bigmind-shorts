"""Generate a BIGMIND 'Réseau en 60 s' Short from a course video.
usage: python3 gen_short.py spec.json
spec: {"id":"24_UDP","badge":"ÉP. 24 · UDP","title":[["LE PROTOCOLE UDP,",0],["RAPIDE MAIS",0],["SANS GARANTIE",1]],
       "src":"...mp4","segments":[[s,e],...],"fix":{"wrong":"right"}}
"""
import json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1080, 1920
NAVY_TOP, NAVY_BOT = (7, 23, 52), (10, 32, 74)
YELLOW, WHITE, RED = (252, 203, 40), (255, 255, 255), (218, 36, 61)
FONTS = "/home/claude/fonts"
F_BLACK = f"{FONTS}/Poppins-ExtraBold.ttf"
F_SEMI = f"{FONTS}/Poppins-SemiBold.ttf"
F_BOLD = f"{FONTS}/Poppins-Bold.ttf"
LOGO = "/mnt/user-data/uploads/BIGMIND/LOGOS/Logo_Blank.png"
VID_Y, VID_H = 698, 609
SUB_Y = 1465
END_DUR = 2.5

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode:
        print(r.stderr[-2000:]); raise SystemExit(1)
    return r

def background():
    y = np.linspace(0, 1, H)[:, None]
    top, bot = np.array(NAVY_TOP), np.array(NAVY_BOT)
    grad = (top * (1 - y) + bot * y)[:, None, :].repeat(W, axis=1)
    # soft glow around subtitle zone
    yy, xx = np.mgrid[0:H, 0:W]
    glow = np.exp(-(((xx - W / 2) / 700) ** 2 + ((yy - 1450) / 420) ** 2))[..., None]
    img = grad + glow * np.array([5, 4, 3])
    return Image.fromarray(np.clip(img, 0, 255).astype(np.uint8), "RGB")

def logo(size):
    im = Image.open(LOGO).convert("RGBA")
    im.thumbnail((size, size), Image.LANCZOS)
    return im

def overlay_png(spec, path):
    im = background()
    d = ImageDraw.Draw(im)
    # badge
    f = ImageFont.truetype(F_BLACK, 36)
    t = spec["badge"]
    bw = d.textlength(t, font=f) + 36
    d.rounded_rectangle([54, 122, 54 + bw, 190], radius=12, fill=YELLOW)
    d.text((54 + 18, 156), t, font=f, fill=(15, 20, 40), anchor="lm")
    # title lines
    size = spec.get("title_size", 104)
    ft = ImageFont.truetype(F_BLACK, size)
    for t, _ in spec["title"]:
        while d.textlength(t, font=ft) > W - 108 and size > 70:
            size -= 4; ft = ImageFont.truetype(F_BLACK, size)
    y = 252
    for t, hl in spec["title"]:
        d.text((54, y), t, font=ft, fill=YELLOW if hl else WHITE)
        y += int(size * 1.13)
    # footer
    lg = logo(150)
    im.paste(lg, (54, 1660), lg)
    d.text((54 + lg.width + 22, 1718), "Formateur certifié CCIE", font=ImageFont.truetype(F_BLACK, 36), fill=WHITE)
    d.text((54 + lg.width + 22, 1762), "cours complet en description", font=ImageFont.truetype(F_SEMI, 32), fill=(215, 222, 235))
    im.save(path)

def endcard_png(path):
    im = background()
    d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F_BLACK, 116)
    t = "ABONNE-TOI"
    tw = d.textlength(t, font=f)
    d.rounded_rectangle([W / 2 - tw / 2 - 48, 560, W / 2 + tw / 2 + 48, 740], radius=26, fill=RED)
    d.text((W / 2, 652), t, font=f, fill=WHITE, anchor="mm")
    f2 = ImageFont.truetype(F_BLACK, 72)
    d.text((W / 2, 856), "UN CONCEPT RÉSEAU", font=f2, fill=WHITE, anchor="mm")
    d.text((W / 2, 948), "PAR JOUR", font=f2, fill=YELLOW, anchor="mm")
    d.text((W / 2, 1060), "par un formateur certifié CCIE", font=ImageFont.truetype(F_BLACK, 44), fill=WHITE, anchor="mm")
    lg = logo(380)
    im.paste(lg, (int(W / 2 - lg.width / 2), 1180), lg)
    d.text((W / 2, 1640), "+600 vidéos dans la Video Academy", font=ImageFont.truetype(F_BOLD, 40), fill=YELLOW, anchor="mm")
    d.text((W / 2, 1696), "bigmindacademy.com", font=ImageFont.truetype(F_SEMI, 38), fill=(215, 222, 235), anchor="mm")
    im.save(path)

def cut_clip(spec, out):
    parts = []
    for i, (s, e) in enumerate(spec["segments"]):
        p = f"{out}.part{i}.mp4"
        run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(s), "-to", str(e), "-i", spec["src"],
             "-vf", "scale=1080:-2,fps=30", "-af", "aresample=48000", "-c:v", "libx264", "-preset", "veryfast",
             "-crf", "18", "-c:a", "aac", "-b:a", "192k", p])
        parts.append(p)
    lst = out + ".txt"
    with open(lst, "w") as fh:
        for p in parts: fh.write(f"file '{p}'\n")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
    for p in parts: os.remove(p)

_model = None
def words_of(clip, fixes):
    global _model
    from faster_whisper import WhisperModel
    if _model is None:
        _model = WhisperModel(os.environ.get("WMODEL", "small"), device="cpu", compute_type="int8", cpu_threads=2)
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", clip, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"], capture_output=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768.0
    segs, _ = _model.transcribe(audio, language="fr", word_timestamps=True, beam_size=5,
                                initial_prompt=fixes.get("_prompt", "Cours réseau Cisco : routeur, switch, adresse IP, protocole, paquet."))
    words = []
    for s in segs:
        for w in s.words:
            words.append([w.start, w.end, w.word.strip()])
    text = re.sub(r" (?=['’-]\w)", "", " ".join(w[2] for w in words))
    for k, v in fixes.items():
        if k.startswith("_"): continue
        text = re.sub(k, v, text)
    return words, text

def ass_time(t):
    h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"

def build_ass(words, fixes, path):
    # apply word-level fixes
    out = []
    for s, e, w in words:
        for k, v in fixes.items():
            if k.startswith("_"): continue
            w = re.sub(k, v, w)
        if not w: continue
        if out and (w[0] in "'’" or (w[0] == "-" and len(w) > 1) or out[-1][2][-1:] in "'’"):
            out[-1][1] = e; out[-1][2] += w
        else:
            out.append([s, e, w])
    groups, cur = [], []
    for wd in out:
        cur.append(wd)
        if len(cur) == 3 or re.search(r"[.,?!:;]$", wd[2]):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    hdr = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: S,Poppins ExtraBold,64,&H00FFFFFF,&H00FFFFFF,&H00301707,&H80000000,0,0,0,0,100,100,0,0,1,3,4,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
    lines = []
    for gi, g in enumerate(groups):
        g_end = groups[gi + 1][0][0] if gi + 1 < len(groups) else g[-1][1] + 0.3
        for wi, (s, e, w) in enumerate(g):
            st = s if wi else g[0][0]
            en = g[wi + 1][0] if wi + 1 < len(g) else g_end
            if en <= st: en = st + 0.05
            txt = " ".join(("{\\c&H28CBFC&}" + x[2].upper() + "{\\c&HFFFFFF&}") if j == wi else x[2].upper() for j, x in enumerate(g))
            lines.append(f"Dialogue: 0,{ass_time(st)},{ass_time(en)},S,,0,0,0,,{{\\pos({W//2},{SUB_Y})}}{txt}")
    with open(path, "w") as fh:
        fh.write(hdr + "\n".join(lines) + "\n")

def main():
    spec = json.load(open(sys.argv[1]))
    wd = f"/home/claude/prod/work/{spec['id']}"; os.makedirs(wd, exist_ok=True)
    out = f"/home/claude/prod/out/{spec['id']}.mp4"; os.makedirs(os.path.dirname(out), exist_ok=True)
    clip = f"{wd}/clip.mp4"
    cut_clip(spec, clip)
    words, text = words_of(clip, spec.get("fix", {}))
    open(f"{wd}/text.txt", "w").write(text)
    build_ass(words, spec.get("fix", {}), f"{wd}/subs.ass")
    overlay_png(spec, f"{wd}/bg.png")
    endcard_png(f"{wd}/end.png")
    dur = float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", clip]).stdout)
    y = VID_Y + (VID_H - 566) // 2
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(dur), "-i", f"{wd}/bg.png", "-i", clip,
         "-filter_complex", f"[1:v]scale=1080:-2[v];[0:v][v]overlay=0:{y}:shortest=1,ass={wd}/subs.ass:fontsdir={FONTS},format=yuv420p[o];[1:a]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]",
         "-map", "[o]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", f"{wd}/main.mp4"])
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-t", str(END_DUR), "-i", f"{wd}/end.png", "-f", "lavfi", "-t", str(END_DUR), "-i", "anullsrc=r=48000:cl=stereo",
         "-vf", "format=yuv420p", "-r", "30", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-b:a", "160k", f"{wd}/end.mp4"])
    with open(f"{wd}/cat.txt", "w") as fh:
        fh.write(f"file '{wd}/main.mp4'\nfile '{wd}/end.mp4'\n")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{wd}/cat.txt", "-c", "copy", "-movflags", "+faststart", out])
    print("OK", out, round(dur + END_DUR, 1))
    print(text)

main()
