import os, sys, time, json, threading, subprocess, urllib.request
from gtts import gTTS
from flask import Flask, request, jsonify, send_from_directory

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from toolbox_config import STORY_CATEGORIES, BGM_LIBRARY, VOICE_ARCHETYPES

app = Flask(__name__)
OUTPUT_DIR = "/sdcard/Download/Ashta_Stories"
TEMP_DIR = os.path.expanduser("~/ashta_temp")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

NARRATOR_CFG = {"tld": "co.in", "af": "asetrate=24000*0.90,aresample=24000,atempo=1.02"}
JOB_STATUS = {"running": False, "percent": 0, "message": "প্রস্তুত...", "audio_url": "", "audio_file": "", "video_url": "", "saved_path": ""}

@app.route("/config")
def get_config():
    return jsonify({"categories": STORY_CATEGORIES, "bgms": BGM_LIBRARY, "voices": VOICE_ARCHETYPES})

@app.route("/auto_write", methods=["POST"])
def auto_write():
    data = request.json or {}
    cat_name = data.get("cat_name", "ভৌতিক গল্প")
    chapters = int(data.get("chapters", 3))
    topic = data.get("topic", "").strip()
    api_key = data.get("api_key", "").strip()

    if api_key:
        prompt = (
            f"Write a Bengali audio drama script in category '{cat_name}' with {chapters} chapters. Topic: {topic}. "
            "Format strictly as 'CharacterName: Dialogue'. Narrator lines without colon. Chapter titles like 'অধ্যায় ১ - শিরোনাম' without colon. No markdown."
        )
        for mod in ["google/gemini-2.0-flash-exp:free", "meta-llama/llama-3.3-70b-instruct:free"]:
            try:
                req = urllib.request.Request(
                    "https://openrouter.ai/api/v1/chat/completions",
                    data=json.dumps({"model": mod, "messages": [{"role": "user", "content": prompt}]}).encode("utf-8"),
                    headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
                )
                with urllib.request.urlopen(req, timeout=25) as resp:
                    res = json.loads(resp.read().decode("utf-8"))
                    story = res["choices"][0]["message"]["content"].replace("*", "").strip()
                    seo = f"🔥 {cat_name} | বাংলা অডিও ড্রামা\n#BanglaAudioStory #AshtavakraStudio"
                    return jsonify({"status": "success", "source": "AI", "story": story, "seo": seo})
            except Exception:
                pass

    lines = [f"{cat_name} - নতুন গল্প।"]
    for c in range(1, chapters + 1):
        lines.append(f"অধ্যায় {c} - রহস্যের শুরু")
        lines.append("অমিত: চারপাশের পরিবেশটা হঠাৎ বদলে গেল রিনা!")
        lines.append("রিনা: আমার ভয় করছে অমিত, চলো সাবধানে এগোই।")
        lines.append("দাদু: ভয় পেলে চলবে না, সত্যের মুখোমুখি হতেই হবে।")
        lines.append("অজানা কণ্ঠ: তোমরা কেউ এখান থেকে পালাতে পারবে না!")
    return jsonify({"status": "success", "source": "Offline", "story": "\n".join(lines), "seo": f"🎧 {cat_name} #BanglaStory"})

def synth_part(text, cfg, out_mp3):
    raw_mp3 = out_mp3 + "_raw.mp3"
    gTTS(text=text, lang="bn", tld=cfg["tld"], slow=False).save(raw_mp3)
    res = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw_mp3, "-af", f"{cfg['af']},apad=pad_dur=0.35", "-ar", "24000", "-ac", "1", "-b:a", "64k", out_mp3])
    if res.returncode != 0:
        os.replace(raw_mp3, out_mp3)
    elif os.path.exists(raw_mp3):
        os.remove(raw_mp3)

def audio_worker(lines, char_roles, bgm_id, custom_bgm_path, out_path, filename):
    global JOB_STATUS
    valid_lines = [l.strip() for l in lines if l.strip()]
    total = len(valid_lines)
    part_files = []
    try:
        for i, line in enumerate(valid_lines):
            if ":" in line and not line.startswith(("পর্ব", "অধ্যায়", "দৃশ্য")):
                sp, dl = [x.strip() for x in line.split(":", 1)]
                cfg = VOICE_ARCHETYPES.get(char_roles.get(sp, "female_1"), VOICE_ARCHETYPES["female_1"])
            else:
                sp, dl, cfg = "কথক", line.replace(":", " -"), NARRATOR_CFG
            if not dl:
                continue
            JOB_STATUS.update({"percent": int(((i + 1) / total) * 85), "message": f"🎙️ ভয়েস ({i+1}/{total}): {sp}"})
            p_file = os.path.join(TEMP_DIR, f"seg_{i:05d}.mp3")
            synth_part(dl, cfg, p_file)
            if os.path.exists(p_file):
                part_files.append(p_file)

        JOB_STATUS.update({"percent": 90, "message": "🎵 মিউজিক মিক্স হচ্ছে..."})
        voice_all = os.path.join(TEMP_DIR, "voice_all.mp3")
        with open(voice_all, "wb") as out:
            for pf in part_files:
                with open(pf, "rb") as inf:
                    out.write(inf.read())
                os.remove(pf)

        if custom_bgm_path and os.path.exists(custom_bgm_path):
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice_all, "-stream_loop", "-1", "-i", custom_bgm_path, "-filter_complex", "[0:a]volume=1.15[v];[1:a]volume=0.22[b];[v][b]amix=inputs=2:duration=first[out]", "-map", "[out]", "-b:a", "96k", out_path])
        elif bgm_id == "none":
            os.replace(voice_all, out_path)
        else:
            bgm_cmd = next((b["cmd"] for b in BGM_LIBRARY if b["id"] == bgm_id), "")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", voice_all, "-f", "lavfi", "-i", bgm_cmd, "-filter_complex", "[0:a]volume=1.15[v];[1:a]lowpass=f=850,volume=0.35[b];[v][b]amix=inputs=2:duration=first[out]", "-map", "[out]", "-b:a", "96k", out_path])

        if os.path.exists(voice_all):
            os.remove(voice_all)
        JOB_STATUS.update({"percent": 100, "running": False, "audio_url": f"/media/{filename}", "audio_file": filename, "saved_path": f"Download/Ashta_Stories/{filename}", "message": "✅ অডিও সেভ হয়েছে!"})
    except Exception as e:
        JOB_STATUS.update({"running": False, "percent": 0, "message": f"❌ এরর: {str(e)}"})

def video_worker(audio_file, fmt, cover_path):
    global JOB_STATUS
    a_path = os.path.join(OUTPUT_DIR, audio_file)
    v_file = audio_file.replace(".mp3", f"_{fmt}.mp4")
    v_out = os.path.join(OUTPUT_DIR, v_file)
    w, h, wh, wy = (540, 960, 120, 720) if fmt == "reels" else (854, 480, 100, 340)
    try:
        JOB_STATUS.update({"percent": 45, "message": f"🎬 {fmt.upper()} ভিডিও তৈরি হচ্ছে..."})
        if cover_path and os.path.exists(cover_path):
            fc = f"[0:v]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}[bg];[1:a]showwaves=s={w}x{wh}:mode=cline:colors=0x38bdf8|0x22c55e:rate=10[w];[bg][w]overlay=0:{wy}[v]"
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-framerate", "10", "-loop", "1", "-i", cover_path, "-i", a_path, "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "28", "-c:a", "aac", "-b:a", "96k", "-pix_fmt", "yuv420p", "-shortest", v_out]
        else:
            fc = f"color=c=0x090d16:s={w}x{h}:r=10[bg];[0:a]showwaves=s={w}x{wh}:mode=p2p:colors=0x38bdf8|0xfacc15:rate=10[w];[bg][w]overlay=0:{wy}[v]"
            cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", a_path, "-filter_complex", fc, "-map", "[v]", "-map", "0:a", "-c:v", "libx264", "-preset", "ultrafast", "-crf", "28", "-c:a", "aac", "-b:a", "96k", "-pix_fmt", "yuv420p", "-shortest", v_out]
        subprocess.run(cmd)
        JOB_STATUS.update({"percent": 100, "running": False, "video_url": f"/media/{v_file}", "saved_path": f"Download/Ashta_Stories/{v_file}", "message": "✅ ভিডিও সেভ হয়েছে!"})
    except Exception as e:
        JOB_STATUS.update({"running": False, "percent": 0, "message": f"❌ ভিডিও এরর: {str(e)}"})

@app.route("/")
def index():
    return send_from_directory(".", "index.html")

@app.route("/media/<filename>")
def media(filename):
    return send_from_directory(OUTPUT_DIR, filename)

@app.route("/status")
def status():
    return jsonify(JOB_STATUS)

@app.route("/start_job", methods=["POST"])
def start_job():
    global JOB_STATUS
    if JOB_STATUS["running"]:
        return jsonify({"status": "busy"})
    story = request.form.get("story", "")
    roles = json.loads(request.form.get("roles", "{}"))
    bgm_id = request.form.get("bgm", "horror_drone")
    custom_bgm = request.files.get("custom_bgm")
    c_bgm_path = ""
    if custom_bgm and custom_bgm.filename:
        c_bgm_path = os.path.join(TEMP_DIR, "user_bgm.mp3")
        custom_bgm.save(c_bgm_path)
    fname = f"Ashta_{time.strftime('%Y%m%d_%H%M%S')}.mp3"
    out_path = os.path.join(OUTPUT_DIR, fname)
    JOB_STATUS.update({"running": True, "percent": 2, "audio_url": "", "video_url": "", "message": "⚡ শুরু হচ্ছে..."})
    threading.Thread(target=audio_worker, args=(story.split("\n"), roles, bgm_id, c_bgm_path, out_path, fname)).start()
    return jsonify({"status": "started"})

@app.route("/make_video", methods=["POST"])
def make_video():
    global JOB_STATUS
    if JOB_STATUS["running"]:
        return jsonify({"status": "busy"})
    a_file = request.form.get("audio_file", "")
    fmt = request.form.get("format_type", "youtube")
    cover = request.files.get("cover")
    c_path = ""
    if cover and cover.filename:
        c_path = os.path.join(TEMP_DIR, "cover.jpg")
        cover.save(c_path)
    JOB_STATUS.update({"running": True, "percent": 10, "video_url": "", "message": "🎬 ভিডিও শুরু..."})
    threading.Thread(target=video_worker, args=(a_file, fmt, c_path)).start()
    return jsonify({"status": "started"})

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8095)
