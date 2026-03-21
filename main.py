import tkinter as tk
import yt_dlp
import os

def press_buton():
    link = entry_link.get()

    download_folder = r"D:\1.BimmerGarage\PlaylistManagerX\Downloads"
    os.makedirs(download_folder, exist_ok=True)

    ydl_opts = {
        'outtmpl': download_folder + '/%(title)s.%(ext)s',
        'format': 'mp4/bestvideo+bestaudio/best',
        'merge_output_format': 'mp4',
        'ignoreerrors': True,
        'noplaylist': False
    }

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([link])

        print("Download complet!")
    except Exception as e:
        print("Eroare:", e)

# UI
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
