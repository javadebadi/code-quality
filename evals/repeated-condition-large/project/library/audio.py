import subprocess


def write_mp3(source, target):
    command = ["ffmpeg", "-y", "-i", str(source), "-codec:a", "libmp3lame", "-b:a", "64k"]
    subprocess.run([*command, str(target)], check=True, timeout=600)


def mp3_seconds(path):
    """The length of a sample, from its size."""
    return path.stat().st_size * 8 / 64000
