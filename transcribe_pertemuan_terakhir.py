#!/usr/bin/env python3
"""Transkrip lengkap tanpa sensor memakai faster-whisper lokal langsung ke Markdown.

Hanya menampilkan progress singkat dan status selesai ke stdout (tidak mencetak isi transkrip).
Menggunakan ffmpeg untuk decode audio ke PCM float32 16 kHz mono agar kompatibel dengan PyAV 19+.
"""

import argparse
import os
import subprocess
import sys
import time
from datetime import datetime
from pathlib import Path

import numpy as np
from faster_whisper import WhisperModel


DEFAULT_AUDIO = Path(r"C:\Users\LENOVO\Documents\Data Sains\Materi dari pak Surya\dsa_last_audio.mp3")
DEFAULT_OUTPUT = Path(r"C:\Users\LENOVO\Documents\Data Sains\transkrip_pertemuan_terakhir.md")
SAMPLE_RATE = 16000


def fmt_ts(seconds: float, include_hours: bool = False) -> str:
    total = max(0, int(round(seconds)))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    if include_hours or h > 0:
        return f"{h:02d}:{m:02d}:{s:02d}"
    return f"{m:02d}:{s:02d}"


def decode_audio_ffmpeg(audio_path: Path, sample_rate: int = SAMPLE_RATE) -> np.ndarray:
    cmd = [
        "ffmpeg",
        "-v",
        "error",
        "-i",
        str(audio_path),
        "-f",
        "f32le",
        "-acodec",
        "pcm_f32le",
        "-ac",
        "1",
        "-ar",
        str(sample_rate),
        "-",
    ]
    proc = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if proc.returncode != 0:
        err = proc.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(f"ffmpeg gagal mendecode audio (code {proc.returncode}): {err}")
    audio = np.frombuffer(proc.stdout, dtype=np.float32).copy()
    if audio.size == 0:
        raise RuntimeError("Audio hasil decode kosong.")
    return audio


def main() -> int:
    parser = argparse.ArgumentParser(description="Transkripsi audio lokal dengan faster-whisper ke Markdown.")
    parser.add_argument("--input", type=Path, default=DEFAULT_AUDIO, help="Path file audio sumber.")
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT, help="Path file Markdown output.")
    parser.add_argument("--model", type=str, default="large-v3-turbo", help="Nama model faster-whisper lokal.")
    parser.add_argument("--language", type=str, default="id", help="Kode bahasa (default: id).")
    parser.add_argument("--compute-type", type=str, default="int8", help="Tipe komputasi CTranslate2 (default: int8).")
    parser.add_argument("--threads", type=int, default=8, help="Jumlah CPU threads (default: 8).")
    parser.add_argument("--beam-size", type=int, default=1, help="Beam size (default: 1 untuk kecepatan CPU).")
    parser.add_argument("--no-local-only", action="store_true", help="Izinkan unduh model jika belum ada di cache.")
    parser.add_argument("--progress-interval", type=float, default=30.0, help="Interval cetak progress (detik).")
    args = parser.parse_args()

    audio_path: Path = args.input
    output_path: Path = args.output

    if not audio_path.exists():
        print(f"[ERROR] File audio tidak ditemukan: {audio_path}", flush=True)
        return 1

    output_path.parent.mkdir(parents=True, exist_ok=True)
    file_size_mb = audio_path.stat().st_size / (1024 * 1024)

    print(f"[START] Audio   : {audio_path.name} ({file_size_mb:.2f} MB)", flush=True)
    print(f"[START] Output  : {output_path}", flush=True)
    print(
        f"[START] Model   : {args.model} | device=cpu | compute={args.compute_type} | "
        f"threads={args.threads} | beam={args.beam_size} | lang={args.language}",
        flush=True,
    )

    t_global = time.time()

    # 1. Decode audio menggunakan ffmpeg
    t0 = time.time()
    print("[PROGRESS] Mendecode audio dengan ffmpeg...", flush=True)
    audio = decode_audio_ffmpeg(audio_path, SAMPLE_RATE)
    total_duration = audio.size / SAMPLE_RATE
    include_hours = total_duration >= 3600
    print(
        f"[PROGRESS] Decode selesai dalam {time.time() - t0:.2f}s "
        f"(durasi audio: {fmt_ts(total_duration, include_hours)}, {audio.size:,} sampel)",
        flush=True,
    )

    # 2. Muat model faster-whisper lokal
    t0 = time.time()
    print(f"[PROGRESS] Memuat model {args.model}...", flush=True)
    model = WhisperModel(
        args.model,
        device="cpu",
        compute_type=args.compute_type,
        cpu_threads=args.threads,
        local_files_only=not args.no_local_only,
    )
    print(f"[PROGRESS] Model dimuat dalam {time.time() - t0:.2f}s", flush=True)

    # 3. Mulai transkripsi streaming langsung ke file
    print("[PROGRESS] Memulai transkripsi (tanpa sensor, output teks tidak dicetak ke stdout)...", flush=True)
    segments, info = model.transcribe(
        audio,
        language=args.language,
        task="transcribe",
        beam_size=args.beam_size,
        vad_filter=True,
        vad_parameters={"threshold": 0.4, "min_silence_duration_ms": 500},
        condition_on_previous_text=False,
        no_speech_threshold=0.6,
        initial_prompt=(
            "Transkrip perkuliahan Data Sains dalam Bahasa Indonesia dengan istilah teknis Bahasa Inggris."
        ),
    )

    started_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    t_transcribe = time.time()
    last_print = t_transcribe
    last_pct_milestone = -1
    segment_count = 0
    total_words = 0

    with output_path.open("w", encoding="utf-8", newline="\n") as f:
        f.write("# Transkrip Lengkap Tanpa Sensor — Pertemuan Terakhir Data Sains\n\n")
        f.write("> **Catatan:** Transkrip verbatim otomatis (*uncensored*) yang dihasilkan secara lokal menggunakan `faster-whisper`.\n\n")
        f.write("## Metadata Rekaman\n\n")
        f.write("| Atribut | Keterangan |\n")
        f.write("| :--- | :--- |\n")
        f.write(f"| **File Sumber** | `{audio_path}` |\n")
        f.write(f"| **Ukuran File** | `{file_size_mb:.2f} MB` (`{audio_path.stat().st_size:,} byte`) |\n")
        f.write(f"| **Durasi Audio** | `{fmt_ts(total_duration, include_hours)}` (`{total_duration:.2f} detik`) |\n")
        f.write(f"| **Model** | `{args.model}` (`cpu`, `{args.compute_type}`, `beam_size={args.beam_size}`, `vad_filter=True`) |\n")
        f.write(f"| **Bahasa** | `{info.language}` (probabilitas `{info.language_probability:.3f}`) |\n")
        f.write(f"| **Waktu Mulai Transkripsi** | `{started_at}` |\n\n")
        f.write("---\n\n")
        f.write("## Transkrip Lengkap\n\n")
        f.flush()

        for seg in segments:
            text = seg.text.strip()
            if not text:
                continue

            ts_start = fmt_ts(seg.start, include_hours)
            ts_end = fmt_ts(seg.end, include_hours)
            f.write(f"**[{ts_start} – {ts_end}]** {text}\n\n")
            f.flush()

            segment_count += 1
            total_words += len(text.split())

            now = time.time()
            pct = min(100.0, (seg.end / total_duration) * 100.0) if total_duration > 0 else 0.0
            milestone = int(pct // 5) * 5

            if (now - last_print >= args.progress_interval) or (milestone > last_pct_milestone and milestone > 0):
                elapsed = now - t_transcribe
                if seg.end > 0:
                    rtf = elapsed / seg.end
                    eta = max(0.0, (total_duration - seg.end) * rtf)
                    eta_str = fmt_ts(eta, include_hours=True)
                else:
                    rtf = 0.0
                    eta_str = "--:--:--"
                print(
                    f"[PROGRESS] {pct:5.1f}% | {fmt_ts(seg.end, include_hours)} / "
                    f"{fmt_ts(total_duration, include_hours)} | segmen={segment_count} | "
                    f"kata={total_words} | elapsed={fmt_ts(elapsed, True)} | ETA={eta_str} | RTF={rtf:.2f}x",
                    flush=True,
                )
                last_print = now
                last_pct_milestone = milestone

        elapsed_total = time.time() - t_global
        elapsed_transcribe = time.time() - t_transcribe
        f.write("---\n\n")
        f.write(
            f"*Status: Selesai — {segment_count} segmen, {total_words:,} kata, "
            f"waktu transkripsi {fmt_ts(elapsed_transcribe, True)} "
            f"(total {fmt_ts(elapsed_total, True)}).*\n"
        )
        f.flush()

    out_size_kb = output_path.stat().st_size / 1024.0
    print(
        f"[DONE] Selesai! File tersimpan di: {output_path} "
        f"({out_size_kb:.1f} KB | {segment_count} segmen | {total_words:,} kata | "
        f"transkripsi={fmt_ts(elapsed_transcribe, True)} | total={fmt_ts(elapsed_total, True)})",
        flush=True,
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
