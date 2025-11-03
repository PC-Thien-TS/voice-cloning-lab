import os

# ==============================
# ⚙️ CẤU HÌNH CƠ BẢN
# ==============================
ROOT = "ai_dubbing_project"

FOLDERS = [
    "data/speakers/speaker01",
    "data/speakers/speaker02",
    "data/transcripts",
    "data/diarization",
    "models/voice_clone",
    "models/whisper",
    "models/diarization",
    "models/vocoder",
    "pipeline",
    "outputs/dubbed_audio",
    "outputs/dubbed_video",
    "outputs/logs",
    "outputs/eval",
]

FILES = {
    "README.md": "# 🎙️ AI Dubbing Project\n\nHệ thống lồng tiếng phim tự động bằng AI.",
    "requirements.txt": "yt-dlp\nffmpeg-python\nlibrosa\nsoundfile\npydub\nnoisereduce\nopenai-whisper\ncoqui-tts\ntorch\ntorchaudio\npyannote.audio\ngradiovtts\nstreamlit",
    "config.yaml": """# =============================
# ⚙️ CẤU HÌNH DỰ ÁN LỒNG TIẾNG AI
# =============================
project:
  name: ai_dubbing_project
  sample_rate: 16000
  mono: true

paths:
  data_dir: data
  model_dir: models
  output_dir: outputs

models:
  stt: whisper
  tts: coqui_tts
  voice_clone: rtvc
  vocoder: hifi_gan

settings:
  language_target: vi
  remove_temp_files: true
""",
    ".gitignore": """# Ignore models and outputs
models/
outputs/
*.webm
*.mp4
*.wav
*.log
__pycache__/
.ipynb_checkpoints/
temp/
""",
}

PIPELINE_SCRIPTS = [
    "01_download_audio.py",
    "02_preprocess_audio.py",
    "03_transcribe_whisper.py",
    "04_train_voice_model.py",
    "05_generate_dub.py",
    "06_mix_and_sync.py",
    "utils_audio.py",
]

# ==============================
# 🚀 TẠO THƯ MỤC & FILE MẪU
# ==============================
def create_structure():
    print(f"📁 Đang tạo cấu trúc dự án tại: {ROOT}")
    for folder in FOLDERS:
        path = os.path.join(ROOT, folder)
        os.makedirs(path, exist_ok=True)
        print(f"  ✅ {path}")

    for file, content in FILES.items():
        path = os.path.join(ROOT, file)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
        print(f"  📝 {path}")

    # tạo các script trống trong pipeline
    pipeline_dir = os.path.join(ROOT, "pipeline")
    for script in PIPELINE_SCRIPTS:
        path = os.path.join(pipeline_dir, script)
        with open(path, "w", encoding="utf-8") as f:
            f.write(f"# {script}\n# TODO: Implement this step.\n")
        print(f"  ⚙️ {path}")

    print("\n🎉 Hoàn tất! Cấu trúc dự án đã được khởi tạo thành công.")

# ==============================
# 🏁 MAIN
# ==============================
if __name__ == "__main__":
    create_structure()
