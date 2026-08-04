#!/usr/bin/env python3
"""Inspect a talking-head video without changing the source.

Outputs:
  <work-dir>/analysis.json
  <work-dir>/audio.wav
  <work-dir>/frames/frame_XX.jpg

The script requires ffmpeg and ffprobe. Transcription is optional:
`--transcribe auto` uses OpenAI Whisper only when the requested model is already
cached locally; `force` allows Whisper to resolve the model normally.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
from typing import Any


def run(args: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        args,
        check=True,
        capture_output=capture,
        text=True,
    )


def require_binary(name: str) -> str:
    path = shutil.which(name)
    if not path:
        raise SystemExit(f"Required executable not found: {name}")
    return path


def probe_video(path: Path, ffprobe: str) -> dict[str, Any]:
    proc = run(
        [
            ffprobe,
            "-v",
            "error",
            "-show_entries",
            "format=duration:stream=index,codec_type,codec_name,width,height,r_frame_rate,sample_rate,channels",
            "-of",
            "json",
            str(path),
        ],
        capture=True,
    )
    raw = json.loads(proc.stdout)
    streams = raw.get("streams", [])
    video = next((s for s in streams if s.get("codec_type") == "video"), {})
    audio = next((s for s in streams if s.get("codec_type") == "audio"), {})
    duration = float(raw.get("format", {}).get("duration") or 0.0)
    width = int(video.get("width") or 0)
    height = int(video.get("height") or 0)
    return {
        "duration_seconds": round(duration, 3),
        "width": width,
        "height": height,
        "aspect_ratio": nearest_aspect(width, height),
        "frame_rate": video.get("r_frame_rate"),
        "video_codec": video.get("codec_name"),
        "has_audio": bool(audio),
        "audio_codec": audio.get("codec_name"),
        "audio_sample_rate": audio.get("sample_rate"),
        "audio_channels": audio.get("channels"),
    }


def nearest_aspect(width: int, height: int) -> str | None:
    if not width or not height:
        return None
    candidates = {
        "16:9": 16 / 9,
        "9:16": 9 / 16,
        "1:1": 1.0,
        "4:3": 4 / 3,
        "3:4": 3 / 4,
    }
    ratio = width / height
    return min(candidates, key=lambda key: abs(candidates[key] - ratio))


def sample_times(duration: float, count: int) -> list[float]:
    if duration <= 0 or count <= 0:
        return []
    if duration < 0.5:
        return [duration / 2]
    margin = min(0.25, duration * 0.05)
    usable = max(duration - 2 * margin, 0.01)
    return [round(margin + usable * ((i + 0.5) / count), 3) for i in range(count)]


def extract_frames(
    source: Path,
    frames_dir: Path,
    times: list[float],
    ffmpeg: str,
) -> list[dict[str, Any]]:
    frames_dir.mkdir(parents=True, exist_ok=True)
    records: list[dict[str, Any]] = []
    for index, timestamp in enumerate(times, start=1):
        dest = frames_dir / f"frame_{index:02d}.jpg"
        run(
            [
                ffmpeg,
                "-hide_banner",
                "-loglevel",
                "error",
                "-ss",
                f"{timestamp:.3f}",
                "-i",
                str(source),
                "-frames:v",
                "1",
                "-q:v",
                "2",
                "-y",
                str(dest),
            ]
        )
        records.append({"time_seconds": timestamp, "path": str(dest)})
    return records


def extract_audio(source: Path, dest: Path, ffmpeg: str) -> bool:
    try:
        run(
            [
                ffmpeg,
                "-hide_banner",
                "-loglevel",
                "error",
                "-i",
                str(source),
                "-vn",
                "-ac",
                "1",
                "-ar",
                "16000",
                "-c:a",
                "pcm_s16le",
                "-y",
                str(dest),
            ]
        )
        return True
    except subprocess.CalledProcessError:
        return False


def cached_whisper_model(model: str) -> Path:
    return Path.home() / ".cache" / "whisper" / f"{model}.pt"


def python_candidates() -> list[str]:
    candidates = [
        sys.executable,
        shutil.which("python3"),
        shutil.which("python"),
        "/Library/Frameworks/Python.framework/Versions/3.13/bin/python3",
    ]
    seen: set[str] = set()
    result: list[str] = []
    for candidate in candidates:
        if not candidate:
            continue
        resolved = str(Path(candidate).expanduser())
        if resolved in seen or not Path(resolved).is_file():
            continue
        seen.add(resolved)
        result.append(resolved)
    return result


def find_whisper_python() -> str | None:
    env = {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}
    for candidate in python_candidates():
        proc = subprocess.run(
            [candidate, "-c", "import whisper"],
            capture_output=True,
            text=True,
            env=env,
        )
        if proc.returncode == 0:
            return candidate
    return None


def transcribe_with_external_python(
    python: str,
    audio_path: Path,
    model_name: str,
    language: str | None,
) -> dict[str, Any]:
    worker = r'''
import json
import sys
import whisper

audio_path, model_name, language = sys.argv[1:4]
model = whisper.load_model(model_name)
result = model.transcribe(
    audio_path,
    language=None if language == "__AUTO__" else language,
    word_timestamps=True,
    fp16=False,
)
segments = []
for segment in result.get("segments", []):
    segments.append({
        "start": float(segment.get("start") or 0.0),
        "end": float(segment.get("end") or 0.0),
        "text": str(segment.get("text") or ""),
        "words": [
            {
                "start": float(word.get("start") or 0.0),
                "end": float(word.get("end") or 0.0),
                "word": str(word.get("word") or ""),
            }
            for word in (segment.get("words") or [])
        ],
    })
print(json.dumps({
    "language": result.get("language"),
    "text": str(result.get("text") or ""),
    "segments": segments,
}, ensure_ascii=False))
'''
    proc = subprocess.run(
        [python, "-c", worker, str(audio_path), model_name, language or "__AUTO__"],
        check=True,
        capture_output=True,
        text=True,
        env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
    )
    return json.loads(proc.stdout)


def flatten_words(result: dict[str, Any]) -> list[dict[str, Any]]:
    words: list[dict[str, Any]] = []
    for segment in result.get("segments", []):
        for word in segment.get("words", []) or []:
            text = str(word.get("word") or word.get("text") or "").strip()
            if not text:
                continue
            words.append(
                {
                    "start": round(float(word.get("start") or 0.0), 3),
                    "end": round(float(word.get("end") or 0.0), 3),
                    "text": text,
                }
            )
    return words


def compact_segments(result: dict[str, Any]) -> list[dict[str, Any]]:
    return [
        {
            "start": round(float(segment.get("start") or 0.0), 3),
            "end": round(float(segment.get("end") or 0.0), 3),
            "text": str(segment.get("text") or "").strip(),
        }
        for segment in result.get("segments", [])
        if str(segment.get("text") or "").strip()
    ]


def transcribe_audio(
    audio_path: Path,
    mode: str,
    model_name: str,
    language: str | None,
) -> dict[str, Any]:
    status: dict[str, Any] = {
        "requested": mode,
        "model": model_name,
        "status": "not_requested",
        "text": "",
        "segments": [],
        "words": [],
    }
    if mode == "never":
        return status

    if mode == "auto" and not cached_whisper_model(model_name).exists():
        status["status"] = "skipped_model_not_cached"
        return status

    try:
        try:
            import whisper  # type: ignore

            model = whisper.load_model(model_name)
            result = model.transcribe(
                str(audio_path),
                language=language,
                word_timestamps=True,
                fp16=False,
            )
            interpreter = sys.executable
        except ImportError:
            whisper_python = find_whisper_python()
            if not whisper_python:
                status["status"] = "skipped_whisper_not_installed"
                return status
            result = transcribe_with_external_python(
                whisper_python, audio_path, model_name, language
            )
            interpreter = whisper_python
    except Exception as exc:  # Preserve media inspection even if ASR fails.
        status["status"] = "failed"
        status["error"] = f"{type(exc).__name__}: {exc}"
        return status

    status.update(
        {
            "status": "complete",
            "python": interpreter,
            "language": result.get("language"),
            "text": str(result.get("text") or "").strip(),
            "segments": compact_segments(result),
            "words": flatten_words(result),
        }
    )
    return status


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Extract metadata, audio, representative frames, and optional ASR from a video."
    )
    parser.add_argument("source", type=Path, help="Input video path")
    parser.add_argument("--work-dir", type=Path, required=True, help="Directory for analysis artifacts")
    parser.add_argument("--frame-count", type=int, default=8, help="Representative frames to extract")
    parser.add_argument("--transcribe", choices=("auto", "never", "force"), default="auto")
    parser.add_argument("--whisper-model", default="tiny", help="Whisper model name")
    parser.add_argument("--language", default=None, help="Optional Whisper language code")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = args.source.expanduser().resolve()
    if not source.is_file():
        raise SystemExit(f"Video not found: {source}")
    if args.frame_count < 1 or args.frame_count > 30:
        raise SystemExit("--frame-count must be between 1 and 30")

    ffmpeg = require_binary("ffmpeg")
    ffprobe = require_binary("ffprobe")
    work_dir = args.work_dir.expanduser().resolve()
    work_dir.mkdir(parents=True, exist_ok=True)

    media = probe_video(source, ffprobe)
    frames = extract_frames(
        source,
        work_dir / "frames",
        sample_times(media["duration_seconds"], args.frame_count),
        ffmpeg,
    )

    audio_path = work_dir / "audio.wav"
    audio_ok = bool(media["has_audio"]) and extract_audio(source, audio_path, ffmpeg)
    transcription = (
        transcribe_audio(audio_path, args.transcribe, args.whisper_model, args.language)
        if audio_ok
        else {
            "requested": args.transcribe,
            "model": args.whisper_model,
            "status": "skipped_no_audio",
            "text": "",
            "segments": [],
            "words": [],
        }
    )

    report = {
        "source": str(source),
        "media": media,
        "audio_path": str(audio_path) if audio_ok else None,
        "frames": frames,
        "transcription": transcription,
        "agent_notes": [
            "Inspect every extracted frame; this JSON does not perform visual understanding.",
            "Use transcript timestamps as evidence, then refine boundaries by semantic meaning.",
        ],
    }
    output = work_dir / "analysis.json"
    output.write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    print(output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
