#!/usr/bin/env python3
"""
Script para transcribir videos usando Faster Whisper
Funciona con videos grandes (5GB+) en tu PC local
"""

import os
import sys
import argparse
from pathlib import Path
from faster_whisper import WhisperModel

def transcribe_video(video_path, model_size="base", output_format="txt", language=None):
    """
    Transcribe un video usando Faster Whisper

    Args:
        video_path (str): Ruta al archivo de video
        model_size (str): Tamaño del modelo (tiny, base, small, medium, large)
        output_format (str): Formato de salida (txt, vtt, srt, json)
        language (str): Código del idioma (ej: es, en, fr) - auto-detecta si no se especifica
    """

    # Validar que el archivo existe
    if not os.path.exists(video_path):
        print(f"❌ Error: El archivo '{video_path}' no existe")
        sys.exit(1)

    # Obtener información del archivo
    file_size_gb = os.path.getsize(video_path) / (1024**3)
    print(f"\n📹 Video: {video_path}")
    print(f"📊 Tamaño: {file_size_gb:.2f} GB")
    print(f"🤖 Modelo: {model_size}")
    print(f"🌍 Idioma: {language if language else 'Auto-detectado'}")
    print("-" * 50)

    # Cargar el modelo
    print(f"\n⏳ Cargando modelo '{model_size}'...")
    model = WhisperModel(model_size, device="cpu", compute_type="int8")  # Usa CPU
    # Si tienes GPU NVIDIA compatible, cambia a: device="cuda", compute_type="float16"

    # Transcribir
    print("🎙️  Transcribiendo video...")
    segments, info = model.transcribe(video_path, language=language)

    # Procesar resultados
    full_text = ""
    transcription_data = []

    for segment in segments:
        full_text += segment.text + " "
        transcription_data.append({
            "start": segment.start,
            "end": segment.end,
            "text": segment.text
        })
        # Mostrar progreso
        print(f"[{segment.start:.2f}s - {segment.end:.2f}s] {segment.text}")

    # Guardar resultados
    output_path = Path(video_path).stem

    if output_format == "txt":
        output_file = f"{output_path}.txt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write(full_text)

    elif output_format == "vtt":
        output_file = f"{output_path}.vtt"
        with open(output_file, "w", encoding="utf-8") as f:
            f.write("WEBVTT\n\n")
            for segment in transcription_data:
                start = format_time(segment["start"])
                end = format_time(segment["end"])
                f.write(f"{start} --> {end}\n{segment['text']}\n\n")

    elif output_format == "srt":
        output_file = f"{output_path}.srt"
        with open(output_file, "w", encoding="utf-8") as f:
            for idx, segment in enumerate(transcription_data, 1):
                start = format_time_srt(segment["start"])
                end = format_time_srt(segment["end"])
                f.write(f"{idx}\n{start} --> {end}\n{segment['text']}\n\n")

    elif output_format == "json":
        import json
        output_file = f"{output_path}.json"
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump({
                "text": full_text,
                "segments": transcription_data,
                "language": info.language,
                "duration": info.duration
            }, f, indent=2, ensure_ascii=False)

    print("\n" + "=" * 50)
    print(f"✅ Transcripción completada!")
    print(f"💾 Guardado en: {output_file}")
    print(f"⏱️  Duración del video: {info.duration:.2f}s")
    print(f"🌐 Idioma detectado: {info.language}")
    print("=" * 50)

    return output_file

def format_time(seconds):
    """Convierte segundos a formato HH:MM:SS.mmm"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}"

def format_time_srt(seconds):
    """Convierte segundos a formato HH:MM:SS,mmm (para SRT)"""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:06.3f}".replace(".", ",")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Transcribir videos usando Faster Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Ejemplos de uso:
  python transcribe.py video.mp4
  python transcribe.py video.mp4 --model small --format srt --language es
  python transcribe.py video.mp4 --model tiny --format vtt
        """
    )

    parser.add_argument("video", help="Ruta al archivo de video")
    parser.add_argument(
        "--model", "-m",
        choices=["tiny", "base", "small", "medium", "large"],
        default="base",
        help="Tamaño del modelo (default: base)"
    )
    parser.add_argument(
        "--format", "-f",
        choices=["txt", "vtt", "srt", "json"],
        default="txt",
        help="Formato de salida (default: txt)"
    )
    parser.add_argument(
        "--language", "-l",
        help="Código de idioma (es, en, fr, etc.) - auto-detecta si no se especifica"
    )

    args = parser.parse_args()

    transcribe_video(
        args.video,
        model_size=args.model,
        output_format=args.format,
        language=args.language
    )
