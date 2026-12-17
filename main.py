import os

os.umask(0o022)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, mode=0o755, exist_ok=True)
line = "Wi-Fi vanished the moment I unplugged the router to charge my toothbrush"
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(line)
os.chmod(path, 0o644)
