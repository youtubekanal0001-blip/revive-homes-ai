
import os
import subprocess

os.makedirs("output", exist_ok=True)

images = [
    f"assets/images/{name}"
    for name in os.listdir("assets/images")
    if name.lower().endswith((".jpg", ".jpeg", ".png"))
]

if not images:
    print("ERROR: No house images found!")
    exit(1)

with open("output/images.txt", "w") as file:
    for image in images:
        file.write(f"file '{os.path.abspath(image)}'\n")

command = [
    "ffmpeg", "-y",
    "-f", "concat",
    "-safe", "0",
    "-i", "output/images.txt",
    "-vf", "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,format=yuv420p",
    "-r", "30",
    "-c:v", "libx264",
    "-pix_fmt", "yuv420p",
    "output/revive_homes.mp4"
]

subprocess.run(command, check=True)
print("VIDEO CREATED SUCCESSFULLY!")
