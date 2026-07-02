import sys
from cx_Freeze import setup, Executable

# Dependencies are automatically detected, but it might need fine tuning.
build_exe_options = {
    "packages": [],
    "include_files": [
        ("index.html", "index.html"),
        ("styles.css", "styles.css"),
        ("app.js", "app.js"),
        (r"c:\users\naniv\appdata\local\programs\python\python310\lib\site-packages\yt_dlp", "lib/yt_dlp"),
        (r"c:\users\naniv\appdata\local\programs\python\python310\lib\site-packages\imageio_ffmpeg", "lib/imageio_ffmpeg")
    ],
    "excludes": ["tkinter", "yt_dlp", "imageio_ffmpeg"]
}

base = None
if sys.platform == "win32":
    base = "Win32GUI"  # Tells the build to hide the console window

setup(
    name="VideoDownloader",
    version="1.0",
    description="Video Downloader Application",
    options={"build_exe": build_exe_options},
    executables=[Executable("server.py", base=base, target_name="VideoDownloader.exe")]
)
