"""
Instagram Profile Picture Downloader
Author: Your Name
Description: Tkinter app to download Instagram profile pictures
"""

from tkinter import *
from tkinter import ttk
from utils import valid_instagram_username, download_profile_pic, SAVE_FOLDER
import os

# -------------------- Configuration --------------------
BG_COLOR = "#f0f0f5"
TITLE_FONT = ("Helvetica", 20, "bold")
ENTRY_FONT = ("Helvetica", 12)
BUTTON_FONT = ("Helvetica", 12, "bold")
MESSAGE_FONT = ("Helvetica", 10)
BUTTON_COLOR = "#4caf50"
BUTTON_ACTIVE = "#45a049"
PROGRESS_COLOR = "#4caf50"

# -------------------- GUI Functions --------------------
def on_focus_in(event):
    if entry.get() == "Enter the username":
        entry.delete(0, END)
        entry.config(fg="black")

def on_focus_out(event):
    if entry.get().strip() == "":
        entry.insert(0, "Enter the username")
        entry.config(fg="grey")

def reset_ui():
    progress["value"] = 0
    progress.pack_forget()
    button.config(text="Download", state="normal", bg=BUTTON_COLOR)

def update_progress(value=0):
    if value <= 100:
        progress["value"] = value
        window.after(20, lambda: update_progress(value + 2))
    else:
        message_label.config(text="Download complete ✔", fg=PROGRESS_COLOR)
        window.after(1500, reset_ui)

def search(event=None):
    username = entry.get().strip()
    if not username or username == "Enter the username":
        message_label.config(text="No username was entered", fg="red")
        return
    if not valid_instagram_username(username):
        message_label.config(text="Invalid Instagram username", fg="red")
        return

    message_label.config(text="Downloading profile picture...", fg="#333333")
    button.config(state="disabled", bg="#388e3c")
    progress.pack(pady=10)
    progress["value"] = 0
    window.update()

    success = download_profile_pic(username)
    if success:
        update_progress()
    else:
        message_label.config(text="Failed to download 😕", fg="red")
        reset_ui()

# -------------------- GUI Setup --------------------
window = Tk()
window.title("Instagram Profile Downloader")
window.geometry("500x550")
window.minsize(400, 500)
window.configure(bg=BG_COLOR)

# Title
label = Label(window, text="Instagram Profile Downloader",
              font=TITLE_FONT, fg="#333333", bg=BG_COLOR)
label.pack(pady=40)

# Entry
entry_frame = Frame(window, bg=BG_COLOR)
entry_frame.pack(pady=10)
entry = Entry(entry_frame, width=30, fg="grey", bg="white",
              insertbackground="black", relief="flat", font=ENTRY_FONT)
entry.insert(0, "Enter the username")
entry.pack(ipady=8, padx=10)
entry.bind("<FocusIn>", on_focus_in)
entry.bind("<FocusOut>", on_focus_out)

# Message
message_label = Label(window, text="", font=MESSAGE_FONT, fg="red", bg=BG_COLOR)
message_label.pack(pady=5)

# Progress Bar
progress_style = ttk.Style()
progress_style.theme_use('default')
progress_style.configure("green.Horizontal.TProgressbar", troughcolor='#e0e0e0',
                         bordercolor='#e0e0e0', background=PROGRESS_COLOR, thickness=15)
progress = ttk.Progressbar(window, orient="horizontal", length=300,
                           mode="determinate", style="green.Horizontal.TProgressbar")
progress.pack_forget()

# Button
button = Button(window, text="Download", width=20, height=2, bg=BUTTON_COLOR,
                fg="white", font=BUTTON_FONT, relief="flat",
                activebackground=BUTTON_ACTIVE, activeforeground="white",
                cursor="hand2", command=search)
button.pack(pady=20)

# Bind Enter key
window.bind("<Return>", search)

window.mainloop()
