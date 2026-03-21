import tkinter as tk
import subprocess
import os

def press_button():
    link = entry_link.get()
    download_folder = os.path.join(os.getcwd(), "Downloads")
    os.makedirs(download_folder, exist_ok=True)

    try:
        subprocess.run([
            "yt-dlp.exe",
            "-o", f"{download_folder}/%(title)s.%(ext)s",
            "-f", "mp4",
            link
        ])
        print("Download complet!")
    except Exception as e:
        print("Eroare:", e)

root = tk.Tk()
root.title("PlaylistManagerX")
root.geometry("300x150")

label = tk.Label(root, text="Introducere LINK:", font=("Helvetica", 14))
label.pack(pady=20)

entry_link = tk.Entry(root, width=40, font=("Helvetica", 12))
entry_link.pack(pady=5)

button = tk.Button(root, text="DOWNLOAD PLAYLIST", command=press_buton)
button.pack()

root.mainloop()
