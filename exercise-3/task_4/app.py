import subprocess

def check_ffmpeg():
    result = subprocess.run(
        ["ffmpeg", "-version"],
        capture_output=True,
        text=True
    )
    print(result.stdout)

if __name__ == "__main__":
    check_ffmpeg()