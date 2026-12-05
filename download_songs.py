import csv
import subprocess
import os

csv_file = "/home/aarav/Music/Songs/songs_info.csv"
output_dir = "/home/aarav/Music/LastWave"
failed_csv = "/home/aarav/Music/LastWave/failed_songs.csv"
os.makedirs(output_dir, exist_ok=True)

failed_songs = []

with open(csv_file, 'r', encoding='utf-8') as f:
    reader = csv.reader(f)
    header = next(reader)
    for row in reader:
        if len(row) < 2:
            continue
        yt_name = row[1].strip()
        print(f"Downloading: {yt_name}")
        
        # We use ytsearch1 to download highest quality, convert to flac, embed thumbnail, add metadata
        cmd = [
            "yt-dlp",
            "-x", "--audio-format", "flac",
            "--embed-thumbnail", "--embed-metadata",
            "--impersonate", "chrome",
            "-o", f"{output_dir}/%(title)s.%(ext)s",
            f"ytsearch1:{yt_name}"
        ]
        
        # We can also attempt to download syncedlyrics using python library!
        # First let's just do yt-dlp.
        result = subprocess.run(cmd)
        if result.returncode != 0:
            failed_songs.append(row)

with open(failed_csv, 'w', encoding='utf-8', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(header)
    for row in failed_songs:
        writer.writerow(row)
