# -*- coding: utf-8 -*-
"""
03_transcribe_whisper.py
Nhận dạng giọng nói từng file nhỏ (bỏ qua file dài denoised.wav)
"""

import os
import whisper
import pandas as pd

# ======================
# ⚙️ CẤU HÌNH
# ======================
SPEAKER = "speaker01"
INPUT_DIR = os.path.join("data", "speakers", SPEAKER, "processed")
OUTPUT_DIR = os.path.join("data", "transcripts")
os.makedirs(OUTPUT_DIR, exist_ok=True)

MODEL_NAME = "small"   # có thể đổi: tiny / base / small / medium / large
LANGUAGE = "vi"        # 'vi' cho tiếng Việt

# ======================
# 🎯 NẠP MÔ HÌNH WHISPER
# ======================
print(f"🎧 Đang tải mô hình Whisper ({MODEL_NAME}) ...")
model = whisper.load_model(MODEL_NAME)
print("✅ Tải mô hình thành công!")

# ======================
# 🔍 CHỌN FILE CẦN XỬ LÝ
# ======================
# ❌ Bỏ qua file 'denoised.wav' để tránh lỗi MemoryError
audio_files = [
    f for f in os.listdir(INPUT_DIR)
    if f.startswith(f"{SPEAKER}_") and f.endswith(".wav")
]
audio_files.sort()

if not audio_files:
    print("⚠️ Không tìm thấy file cắt nhỏ nào trong thư mục processed/.")
    print("💡 Hãy chạy 02_preprocess_audio.py trước.")
    exit()

print(f"🔊 Tìm thấy {len(audio_files)} file cần nhận dạng.\n")

# ======================
# 🧠 NHẬN DẠNG TỪNG FILE
# ======================
results = []

for idx, file in enumerate(audio_files, 1):
    path = os.path.join(INPUT_DIR, file)
    print(f"[{idx}/{len(audio_files)}] 🔍 Đang xử lý: {file}")

    try:
        result = model.transcribe(path, language=LANGUAGE, verbose=False)
        text = result["text"].strip()
    except Exception as e:
        text = f"[LỖI NHẬN DẠNG: {e}]"

    results.append({
        "file": file,
        "speaker": SPEAKER,
        "text": text
    })
    print(f"   🗒️ {text}\n")

# ======================
# 💾 LƯU KẾT QUẢ
# ======================
df = pd.DataFrame(results)
csv_path = os.path.join(OUTPUT_DIR, f"{SPEAKER}_transcripts.csv")
df.to_csv(csv_path, index=False, encoding="utf-8-sig")

print("\n✅ Hoàn tất nhận dạng giọng nói!")
print(f"📄 Kết quả được lưu tại: {csv_path}")
