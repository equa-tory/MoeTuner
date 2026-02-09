
import os
import subprocess
from difflib import SequenceMatcher

PLAYLIST_URL = "https://www.youtube.com/playlist?list=PL4d3ASKA-XRUBJ9trFXOPfJv9SqcdXiLq"
MUSIC_FOLDER = r"/Users/equa/Music/Music"
SIMILARITY_THRESHOLD = 0.4  # 40% similarity


# input
url = input("Playlist URL: ")
path = input("Music folder: ")
if url != "": PLAYLIST_URL = url
if path != "": MUSIC_FOLDER = path


def playlist_titles(url):
    r = subprocess.run(
        ["yt-dlp", "--flat-playlist", "--print", "%(title)s", url],
        capture_output=True,
        text=True
    )
    return [t.strip() for t in r.stdout.splitlines() if t.strip()]

def local_titles(folder):
    tracks = []
    for root, _, files in os.walk(folder):
        for f in files:
            if f.lower().endswith((".mp3", ".flac", ".wav", ".m4a")):
                tracks.append(os.path.splitext(f)[0].strip())
    return tracks

def similar(a, b):
    return SequenceMatcher(None, a.lower(), b.lower()).ratio() >= SIMILARITY_THRESHOLD

playlist = playlist_titles(PLAYLIST_URL)
local = local_titles(MUSIC_FOLDER)

installed = []
missing = []

for p in playlist:
    if any(similar(p, l) for l in local):
        installed.append(p)
    else:
        missing.append(p)

# Записываем в файлы
with open("installed.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(installed))

with open("missing.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(missing))

print(f"Done! {len(installed)} tracks installed, {len(missing)} not found.")