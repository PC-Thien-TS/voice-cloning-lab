# -*- coding: utf-8 -*-
"""
02_preprocess_audio.py
Tiền xử lý audio: khử nhiễu, cắt theo khoảng lặng, chuẩn hóa âm lượng.
"""

import os
import librosa
import noisereduce as nr
import soundfile as sf
from pydub import AudioSegment, silence

# ======================
# ⚙️ CẤU HÌNH
# ======================
INPUT_FILE = os.path.join("data", "speakers", "speaker01", "source_audio.wav")
OUTPUT_DIR = os.path.join("data", "speakers", "speaker01", "processed")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# ======================
# 🔉 KHỬ NHIỄU (NOISE REDUCTION)
# ======================
print(f"🔍 Đang xử lý file: {INPUT_FILE}")
y, sr = librosa.load(INPUT_FILE, sr=16000)
noise_part = y[0:int(sr * 0.5)]  # dùng 0.5s đầu làm noise sample
reduced = nr.reduce_noise(y=y, sr=sr, y_noise=noise_part, prop_decrease=1.0)

denoised_path = os.path.join(OUTPUT_DIR, "denoised.wav")
sf.write(denoised_path, reduced, sr)
print(f"✅ Đã khử nhiễu và lưu: {denoised_path}")

# ======================
# ✂️ CHIA THEO KHOẢNG LẶNG
# ======================
audio = AudioSegment.from_wav(denoised_path)

chunks = silence.split_on_silence(
    audio,
    min_silence_len=600,    # im lặng ≥ 0.6s
    silence_thresh=-40,     # dBFS: càng âm thì tách càng nhạy
    keep_silence=200        # giữ lại 0.2s trước & sau
)

print(f"🔊 Phát hiện {len(chunks)} đoạn thoại")

for i, chunk in enumerate(chunks, 1):
    chunk = chunk.normalize()
    chunk_path = os.path.join(OUTPUT_DIR, f"speaker01_{i:04d}.wav")
    chunk.export(chunk_path, format="wav")
    print(f"  🎵 {chunk_path}")

print("\n🎉 Hoàn tất tiền xử lý audio. File đã sẵn sàng cho huấn luyện.")
