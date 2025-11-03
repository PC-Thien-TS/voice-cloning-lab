# -*- coding: utf-8 -*-
"""
04_train_voice_model.py
Clone giọng nói bằng mô hình Real-Time-Voice-Cloning (RTVC pre-trained)
"""

import os
import torch
import numpy as np
from pathlib import Path
import sys
import librosa
import soundfile as sf

# ==========================
# ⚙️ CẤU HÌNH
# ==========================
SPEAKER = "speaker01"
INPUT_DIR = os.path.join("data", "speakers", SPEAKER, "processed")
OUTPUT_DIR = os.path.join("outputs", "dubbed_audio")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Thêm đường dẫn của submodule RTVC vào sys.path
RTVC_PATH = Path(__file__).parent.parent / "vendor/Real-Time-Voice-Cloning"
if not RTVC_PATH.exists():
    raise SystemExit(
        "❌ Thư mục Real-Time-Voice-Cloning không tồn tại.\n"
        "Vui lòng chạy lệnh: git submodule update --init --recursive"
    )
sys.path.append(str(RTVC_PATH))

# Sau đó đảm bảo bạn import được 3 module:
try:
    from encoder import inference as encoder
    from synthesizer.inference import Synthesizer
    from vocoder import inference as vocoder
except (ModuleNotFoundError, ImportError):
    raise SystemExit(
        "❌ Không tìm thấy module RTVC. "
        "Hãy clone https://github.com/CorentinJ/Real-Time-Voice-Cloning "
        "và thêm đường dẫn vào PYTHONPATH."
    )

# ==========================
# 🧠 TẢI CÁC MÔ HÌNH CÓ SẴN
# ==========================
MODEL_ROOT = os.path.join("models", "voice_clone")

encoder_weights = Path(MODEL_ROOT) / "encoder.pt"
synthesizer_weights = Path(MODEL_ROOT) / "synthesizer.pt"
vocoder_weights = Path(MODEL_ROOT) / "vocoder.pt"

if not all(p.exists() for p in [encoder_weights, synthesizer_weights, vocoder_weights]):
    print("⚠️ Thiếu checkpoint RTVC. Tự động tải...")
    encoder.download_model(encoder_weights)
    Synthesizer.download_model(synthesizer_weights)
    vocoder.download_model(vocoder_weights)

print("✅ Đã sẵn sàng mô hình RTVC.")

# ==========================
# 🎯 TẠO EMBEDDING TỪ CÁC FILE GIỌNG
# ==========================
wav_files = [os.path.join(INPUT_DIR, f) for f in os.listdir(INPUT_DIR) if f.endswith(".wav")]
if not wav_files:
    raise SystemExit("❌ Không tìm thấy file audio nào trong processed/")

print(f"🔊 Tạo voice embedding từ {len(wav_files)} đoạn audio...")

embeddings = []
for wav_path in wav_files[:20]:  # chỉ lấy tối đa 20 file đầu
    wav, sr = librosa.load(wav_path, sr=None)
    wav = encoder.preprocess_wav(wav, sr)
    embed = encoder.embed_utterance(wav)
    embeddings.append(embed)

voice_embedding = np.mean(embeddings, axis=0)
print("✅ Voice embedding shape:", voice_embedding.shape)

# ==========================
# 🗣️ NHẬP VĂN BẢN MUỐN ĐỌC
# ==========================
text = input("\n📝 Nhập câu cần tạo bằng giọng clone: ").strip()
if not text:
    text = "Xin chào, tôi là giọng nói nhân tạo được tạo bởi hệ thống lồng tiếng AI."

# ==========================
# 🗜️ TẠO AUDIO MỚI
# ==========================
synthesizer = Synthesizer(synthesizer_weights)
spec = synthesizer.synthesize_spectrograms([text], [voice_embedding])[0]
generated_wav = vocoder.infer_waveform(spec)

# Chuẩn hóa độ dài và lưu
generated_wav = np.pad(generated_wav, (0, 0), mode="constant")
sf.write(os.path.join(OUTPUT_DIR, f"{SPEAKER}_clone.wav"), generated_wav, 22050)
print(f"\n🎉 Đã tạo file giọng clone: outputs/dubbed_audio/{SPEAKER}_clone.wav")
