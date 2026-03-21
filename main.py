import customtkinter as ctk
import subprocess
import threading
import os

ctk.set_default_color_theme("blue") 
ctk.set_appearance_mode("dark")

ctk.ThemeManager.theme["CTkButton"]["fg_color"] = "#cc0000"      
ctk.ThemeManager.theme["CTkButton"]["hover_color"] = "#ff1a1a"   
ctk.ThemeManager.theme["CTkRadioButton"]["fg_color"] = "#cc0000"
ctk.ThemeManager.theme["CTkProgressBar"]["progress_color"] = "#cc0000"


def download_thread():
    link = entry_link.get()
    mode = mode_var.get()
    format_choice = format_var.get()

    download_folder = os.path.join(os.getcwd(), "Downloads")
    os.makedirs(download_folder, exist_ok=True)

    if format_choice == "mp3":
        ydl_format = "bestaudio"
        extra_args = ["--extract-audio", "--audio-format", "mp3"]
    else:
        ydl_format = "bestvideo+bestaudio/best"
        extra_args = []

    if mode == "single":
        playlist_flag = ["--no-playlist"]
    else:
        playlist_flag = []

    command = [
        "yt-dlp.exe",
        "-o", f"{download_folder}/%(title)s.%(ext)s",
        "-f", ydl_format,
        *extra_args,
        *playlist_flag,
        link
    ]

    process = subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
        encoding="utf-8"
    )

    for line in process.stdout:
        if "%" in line:
            try:
                percent = int(line.split("%")[0].split()[-1])
                progress_bar.set(percent / 100)
                progress_label.configure(text=f"{percent}%")
            except:
                pass

    progress_bar.set(1)
    progress_label.configure(text="100%")


def start_download():
    progress_bar.set(0)
    progress_label.configure(text="0%")
    threading.Thread(target=download_thread, daemon=True).start()


# UI
root = ctk.CTk()
root.title("PlaylistManagerX")
root.iconbitmap("icon.ico")
root.geometry("420x550")

title_label = ctk.CTkLabel(root, text="PlaylistManagerX", font=("Helvetica", 22))
title_label.pack(pady=20)

entry_link = ctk.CTkEntry(root, width=350, placeholder_text="Introdu link-ul aici")
entry_link.pack(pady=15)

# Mod: single / playlist
mode_var = ctk.StringVar(value="single")

mode_label = ctk.CTkLabel(root, text="Ce vrei să descarci:")
mode_label.pack(pady=10)

ctk.CTkRadioButton(root, text="Doar melodia", variable=mode_var, value="single").pack(pady=5)
ctk.CTkRadioButton(root, text="Tot playlist-ul", variable=mode_var, value="playlist").pack(pady=5)

# Format: mp3 / mp4
format_var = ctk.StringVar(value="mp4")

format_label = ctk.CTkLabel(root, text="Format fișier:")
format_label.pack(pady=15)

ctk.CTkRadioButton(root, text="MP4 (cea mai bună calitate)", variable=format_var, value="mp4").pack(pady=5)
ctk.CTkRadioButton(root, text="MP3 (doar audio)", variable=format_var, value="mp3").pack(pady=5)

# Buton DOWNLOAD
download_button = ctk.CTkButton(root, text="DOWNLOAD", command=start_download, width=200, height=40, corner_radius=12)
download_button.pack(pady=25)

# Progress bar + procent
progress_bar = ctk.CTkProgressBar(root, width=380)
progress_bar.pack(pady=10)
progress_bar.set(0)

progress_label = ctk.CTkLabel(root, text="0%", font=("Helvetica", 14))
progress_label.pack(pady=5)

root.mainloop()
