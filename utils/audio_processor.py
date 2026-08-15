import os
import shutil
from pydub import AudioSegment
import yt_dlp

DOWNLOAD_DIRECTORY = "downloads"
os.makedirs(DOWNLOAD_DIRECTORY, exist_ok=True)

def _ensure_ffmpeg():
    """Ensure ffmpeg is in PATH or locate it from WinGet / common paths."""
    if shutil.which("ffmpeg"):
        return

    local_app_data = os.environ.get("LOCALAPPDATA", "")
    possible_dirs = [
        os.path.join(local_app_data, "Microsoft", "WinGet", "Links"),
        os.path.join(local_app_data, "Microsoft", "WindowsApps"),
        r"C:\Program Files\FFmpeg\bin",
        r"C:\ffmpeg\bin",
    ]

    winget_pkg_dir = os.path.join(local_app_data, "Microsoft", "WinGet", "Packages")
    if os.path.exists(winget_pkg_dir):
        for root, _, files in os.walk(winget_pkg_dir):
            if "ffmpeg.exe" in files:
                possible_dirs.insert(0, root)
                break

    for p in possible_dirs:
        ffmpeg_bin = os.path.join(p, "ffmpeg.exe")
        if os.path.exists(ffmpeg_bin):
            os.environ["PATH"] = p + os.pathsep + os.environ.get("PATH", "")
            AudioSegment.converter = ffmpeg_bin
            ffprobe_bin = os.path.join(p, "ffprobe.exe")
            if os.path.exists(ffprobe_bin):
                AudioSegment.ffprobe = ffprobe_bin
            break

_ensure_ffmpeg()

def downlaod_youtube_audio(url: str) -> str:
    output_path = os.path.join(DOWNLOAD_DIRECTORY, "%(title)s.%(ext)s")
    ydl_opts = {
        "format": "bestaudio/best",
        "outtmpl": output_path,
        "extractor_args": {
            "youtube": {
                "player_client": ["android", "ios", "web"]
            }
        },
        "http_headers": {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
        },
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "wav",
                "preferredquality": "192",
            }
        ],
        "quiet": True,
        "no_warnings": True,
    }
    ffmpeg_bin = shutil.which("ffmpeg")
    if ffmpeg_bin:
        ydl_opts["ffmpeg_location"] = os.path.dirname(ffmpeg_bin)

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        # First check metadata to see if file is already downloaded
        try:
            info = ydl.extract_info(url, download=False)
            target_wav = os.path.splitext(ydl.prepare_filename(info))[0] + ".wav"
            if os.path.exists(target_wav):
                print(f"📦 Found existing downloaded audio: {os.path.basename(target_wav)}")
                return target_wav
        except Exception:
            pass

        # If not cached, download it
        print("⬇️ Downloading audio from YouTube...")
        info = ydl.extract_info(url, download=True)
        filename = os.path.splitext(ydl.prepare_filename(info))[0] + ".wav"
        return filename

def convert_to_wav(input_path: str) -> str:
    """Convert any audio/video file to WAV format using pydub."""
    output_path = os.path.splitext(input_path)[0] + "_converted.wav"
    if os.path.exists(output_path):
        print(f"📦 Found existing converted WAV: {os.path.basename(output_path)}")
        return output_path

    audio = AudioSegment.from_file(input_path)
    audio = audio.set_channels(1).set_frame_rate(16000) # 16khz
    audio.export(output_path, format="wav")
    return output_path

def chunk_auido(wav_path: str, chunk_minutes: int = 10) -> list:
    audio = AudioSegment.from_wav(wav_path)
    chunk_ms = chunk_minutes * 60 * 1000

    chunks = []
    total_chunks = (len(audio) + chunk_ms - 1) // chunk_ms

    for i, start in enumerate(range(0, len(audio), chunk_ms)):
        chunk_path = f"{wav_path}_chunk_{i}.wav"
        if not os.path.exists(chunk_path):
            chunk = audio[start : start + chunk_ms]
            chunk.export(chunk_path, format="wav")

        chunks.append(chunk_path)
    return chunks

def process_start(source: str) -> list:
    if source.startswith("http://") or source.startswith("https://"):
        print("detected youtube url")
        wav_path = downlaod_youtube_audio(source)
    else:
        print("local video detected converting to wav")
        wav_path = convert_to_wav(source)
    
    print("chunking audio ..")
    chunks = chunk_auido(wav_path)
    print(f"audio ready {len(chunks)} chunk(s) created.")
    return chunks