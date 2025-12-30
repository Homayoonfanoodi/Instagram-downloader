"""
Utility functions for Instagram Profile Downloader
"""

import os
import re
import requests
import instaloader

# Folder to save profile pictures
SAVE_FOLDER = "Profile Pictures"

def valid_instagram_username(username):
    """Validate Instagram username format."""
    pattern = r"^(?!.*\.\.)(?!.*\.$)[a-zA-Z0-9._]{1,30}$"
    return re.match(pattern, username)

def ensure_save_folder():
    """Create save folder if it does not exist."""
    os.makedirs(SAVE_FOLDER, exist_ok=True)

def download_profile_pic(username):
    """Download Instagram profile picture for a given username."""
    try:
        ensure_save_folder()
        L = instaloader.Instaloader(
            download_videos=False,
            download_video_thumbnails=False,
            download_comments=False,
            save_metadata=False,
            compress_json=False,
            post_metadata_txt_pattern=""
        )
        profile = instaloader.Profile.from_username(L.context, username)
        pic_url = profile.profile_pic_url
        response = requests.get(pic_url)
        if response.status_code == 200:
            filepath = os.path.join(SAVE_FOLDER, f"{username}.jpg")
            with open(filepath, "wb") as f:
                f.write(response.content)
            return True
        else:
            return False
    except Exception as e:
        print(f"[ERROR] Download failed for {username}: {e}")
        return False
