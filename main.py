import customtkinter as ctk
import subprocess
import threading
import os
import sys

ctk.set_default_color_theme("blue")
ctk.set_appearance_mode("dark")

# 🎨 stil
ctk.ThemeManager.theme["CTkButton"]["fg_color"] = "#cc0000"
ctk.ThemeManager.theme["CTkButton"]["hover_color"] = "#ff1a1a"
ctk.ThemeManager.theme["CTkRadioButton"]["fg_color"] = "#cc0000"
ctk.ThemeManager.theme["CTkProgressBar"]["progress_color"] = "#cc0000"

# 🔥 PATH CORECT (EXE + PY)
if getattr(sys, 'frozen', False):
    base_path = os.path.dirname(sys.executable)
else:
    base_path = os.path.dirname(__file__)

yt_dlp_path = os.path.join(base_path, "yt-dlp.exe")
ffmpeg_path = os.path.join(base_path, "ffmpeg.exe")


def download_thread():
    link = entry_link.get().strip()
    mode = mode_var.get()
    format_choice = format_var.get()

    if not link:
        progress_label.configure(text="Link invalid ❌")
        return

    # 🔴 verificare fișiere
    if not os.path.exists(yt_dlp_path):
        progress_label.configure(text="Lipsește yt-dlp ❌")
        print("yt-dlp nu există:", yt_dlp_path)
        return

    if not os.path.exists(ffmpeg_path):
        progress_label.configure(text="Lipsește ffmpeg ❌")
        print("ffmpeg nu există:", ffmpeg_path)
        return

    download_folder = os.path.join(base_path, "Downloads")
    os.makedirs(download_folder, exist_ok=True)

    # 🔥 FORMAT LOGIC CORECT
    if format_choice == "mp3":
        ydl_format = "bestaudio"
        extra_args = ["--extract-audio", "--audio-format", "mp3"]

    else:  # MP4
        # 1️⃣ încearcă MP4 direct
        # 2️⃣ dacă nu există, convertește automat în MP4
        ydl_format = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best"
        extra_args = ["--merge-output-format", "mp4"]

    if mode == "single":
        playlist_flag = ["--no-playlist"]
    else:
        playlist_flag = []

    command = [
        yt_dlp_path,
        "--ffmpeg-location", base_path,
        "-o", os.path.join(download_folder, "%(title)s.%(ext)s"),
        "-f", ydl_format,
        *extra_args,
        *playlist_flag,
        link
    ]

    print("COMMAND:", command)

    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8"
        )

        while True:
            line = process.stdout.readline()
            if not line:
                break

            print(line.strip())

            if "%" in line:
                try:
                    percent = int(line.split("%")[0].split()[-1])
                    progress_bar.set(percent / 100)
                    progress_label.configure(text=f"{percent}%")
                except:
                    pass

        stderr = process.stderr.read()
        if stderr:
            print("ERROR:", stderr)

        process.wait()

        if process.returncode == 0:
            progress_bar.set(1)
            progress_label.configure(text="Download complet ✔")
        else:
            progress_label.configure(text="Eroare download ❌")

    except Exception as e:
        print("EXCEPTION:", e)
        progress_label.configure(text="Eroare ❌")


def start_download():
    progress_bar.set(0)
    progress_label.configure(text="0%")
    threading.Thread(target=download_thread, daemon=True).start()


# UI
root = ctk.CTk()
root.title("PlaylistManagerX")
root.geometry("420x550")

icon_path = os.path.join(base_path, "icon.ico")
if os.path.exists(icon_path):
    root.iconbitmap(icon_path)

title_label = ctk.CTkLabel(root, text="PlaylistManagerX", font=("Helvetica", 22))
title_label.pack(pady=20)

entry_link = ctk.CTkEntry(root, width=350, placeholder_text="Introdu link-ul aici")
entry_link.pack(pady=15)

mode_var = ctk.StringVar(value="single")

ctk.CTkLabel(root, text="Ce vrei să descarci:").pack(pady=10)
ctk.CTkRadioButton(root, text="Doar melodia", variable=mode_var, value="single").pack(pady=5)
ctk.CTkRadioButton(root, text="Tot playlist-ul", variable=mode_var, value="playlist").pack(pady=5)

format_var = ctk.StringVar(value="mp4")

ctk.CTkLabel(root, text="Format fișier:").pack(pady=15)
ctk.CTkRadioButton(root, text="MP4 (cea mai bună calitate)", variable=format_var, value="mp4").pack(pady=5)
ctk.CTkRadioButton(root, text="MP3 (doar audio)", variable=format_var, value="mp3").pack(pady=5)

ctk.CTkButton(root, text="DOWNLOAD", command=start_download, width=200, height=40).pack(pady=25)

progress_bar = ctk.CTkProgressBar(root, width=380)
progress_bar.pack(pady=10)
progress_bar.set(0)

progress_label = ctk.CTkLabel(root, text="0%")
progress_label.pack(pady=5)

root.mainloop()
