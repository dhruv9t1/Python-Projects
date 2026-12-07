import tkinter as tk
from tkinter import filedialog, messagebox
import yt_dlp
import threading

def download_video(url, save_path, status_label):
    def run():
        try:
            status_label.config(text="Downloading... Please wait")

            ydl_opts = {
                'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/bestvideo+bestaudio/best',
                'merge_output_format': 'mp4',
                'outtmpl': f'{save_path}/%(title)s.%(ext)s',
                'quiet': True,
                'no_warnings': True,
            }

            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                ydl.download([url])

            status_label.config(text="Video downloaded successfully!")
            messagebox.showinfo("Done", "Video downloaded successfully!")

        except Exception as e:
            status_label.config(text=f"Error: {e}")
            messagebox.showerror("Error", str(e))

    threading.Thread(target=run, daemon=True).start()

def open_file_dialog():
    folder = filedialog.askdirectory()
    if folder:
        save_entry.delete(0, tk.END)
        save_entry.insert(0, folder)
    return folder

def start_download():
    url = url_entry.get().strip()
    save_dir = save_entry.get().strip()

    if not url:
        messagebox.showwarning("Missing URL", "Please enter a YouTube URL")
        return
    if not save_dir:
        messagebox.showwarning("Missing Folder", "Please select a save folder")
        return

    download_video(url, save_dir, status_label)

# GUI
root = tk.Tk()
root.title("YouTube Video Downloader")
root.geometry("500x280")
root.resizable(False, False)

tk.Label(root, text="YouTube Video Downloader", font=("Arial", 16, "bold")).pack(pady=15)

tk.Label(root, text="YouTube URL:").pack(anchor="w", padx=20)
url_entry = tk.Entry(root, width=60)
url_entry.pack(padx=20, pady=5)

tk.Label(root, text="Save Folder:").pack(anchor="w", padx=20)
save_entry = tk.Entry(root, width=50)
save_entry.pack(padx=20, pady=5, side=tk.LEFT)
tk.Button(root, text="Browse", command=open_file_dialog).pack(side=tk.LEFT)

tk.Button(root, text="Download", font=("Arial", 12, "bold"), bg="#ff0000", fg="white", width=20, command=start_download).pack(pady=20)

status_label = tk.Label(root, text="", fg="green")
status_label.pack()

root.mainloop()