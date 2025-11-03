# -*- coding: utf-8 -*-
"""
01_download_audio.py
Tải audio từ YouTube và chuyển sang WAV (16kHz mono)
"""

import os
import subprocess
import sys
import shutil

# ======================
# ⚙️ CẤU HÌNH
# ======================
OUTPUT_DIR = os.path.join("data", "speakers", "speaker01")
TEMP_DIR = os.path.join("temp")

# Tạo thư mục nếu chưa có
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)

# ======================
# 📥 NHẬP LINK YOUTUBE
# ======================
# Có thể nhập link trực tiếp hoặc đọc từ file youtube_links.txt
link_file = "youtube_links.txt"
if os.path.exists(link_file):
    with open(link_file, "r", encoding="utf-8") as f:
        links = [line.strip() for line in f if line.strip()]
else:
    links = []

if not links:
    link = input("🔗 Nhập link YouTube cần tải: ").strip()
    if not link:
        print("❌ Không có link nào được nhập.")
        sys.exit()
    links = [link]

# ======================
# 🧩 HÀM CHẠY LỆNH HỆ THỐNG
# ======================
def run_cmd(cmd):
    try:
        subprocess.run(cmd, check=True)
    except subprocess.CalledProcessError as e:
        print(f"⚠️ Lỗi khi chạy: {cmd}\n{e}")
        sys.exit(1)

# ======================
# 🎬 XỬ LÝ TỪNG LINK
# ======================
for link in links:
    print(f"\n🎧 Đang tải audio từ: {link}")

    # Bước 1: tải audio (best audio)
    cmd_download = [
        "yt-dlp",
        "-f", "bestaudio",
        "--extract-audio",
        "--audio-format", "wav",
        "--audio-quality", "0",
        "-o", os.path.join(TEMP_DIR, "%(title)s.%(ext)s"),
        link
    ]
    run_cmd(cmd_download)

    # Tìm file .wav trong thư mục temp
    wav_files = [f for f in os.listdir(TEMP_DIR) if f.endswith(".wav")]
    if not wav_files:
        print("❌ Không tìm thấy file .wav sau khi tải!")
        continue

    for wav in wav_files:
        src = os.path.join(TEMP_DIR, wav)
        dst = os.path.join(OUTPUT_DIR, "source_audio.wav")

        # Chuẩn hóa format 16kHz, mono
        cmd_ffmpeg = [
            "ffmpeg", "-y",
            "-i", src,
            "-ar", "16000",
            "-ac", "1",
            "-sample_fmt", "s16",
            dst
        ]
        run_cmd(cmd_ffmpeg)
        print(f"✅ Đã lưu: {dst}")

    # Xóa file tạm
    shutil.rmtree(TEMP_DIR)
    os.makedirs(TEMP_DIR, exist_ok=True)

print("\n🎉 Hoàn tất tải và chuyển định dạng audio.")
