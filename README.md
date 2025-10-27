# 🎬 Transcriptor de Videos - Whisper Local

Transcribe videos de cualquier tamaño (incluso 5GB+) **completamente en tu PC local** sin pagar servicios online.

## 🚀 Requisitos Previos

### 1. Python 3.8+
```bash
python3 --version
```

### 2. FFmpeg (necesario para procesar videos)

**En Ubuntu/Debian:**
```bash
sudo apt-get install ffmpeg
```

**En macOS (con Homebrew):**
```bash
brew install ffmpeg
```

**En Windows:**
Descarga desde https://ffmpeg.org/download.html o usa:
```bash
choco install ffmpeg
```

### 3. (Opcional pero recomendado) GPU NVIDIA
Si tienes una GPU NVIDIA, el proceso será **10-20x más rápido**. Necesitas:
- CUDA Toolkit
- cuDNN

Sin GPU, usará CPU (será más lento pero funciona)

## 📦 Instalación

1. **Clonar o crear el proyecto** (ya está hecho):
```bash
cd /home/fmarcosdev/transcriptor-video
```

2. **Crear entorno virtual** (recomendado):
```bash
python3 -m venv venv
source venv/bin/activate  # En Windows: venv\Scripts\activate
```

3. **Instalar dependencias**:
```bash
pip install -r requirements.txt
```

## 🎯 Uso

### Uso básico:
```bash
python transcribe.py tu_video.mp4
```

### Con opciones avanzadas:
```bash
# Especificar modelo (pequeño = rápido, grande = preciso)
python transcribe.py video.mp4 --model small

# Especificar formato de salida
python transcribe.py video.mp4 --format srt  # Para subtítulos

# Especificar idioma (acelera el proceso)
python transcribe.py video.mp4 --language es  # Español
python transcribe.py video.mp4 --language en  # Inglés

# Combinado
python transcribe.py video.mp4 --model small --format vtt --language es
```

## 📊 Tamaños de Modelo

| Modelo | Tamaño | Velocidad | Precisión | RAM necesaria |
|--------|--------|-----------|-----------|---------------|
| tiny   | 39 MB  | ⚡⚡⚡      | ⭐       | 1 GB          |
| base   | 140 MB | ⚡⚡       | ⭐⭐⭐    | 2 GB          |
| small  | 466 MB | ⚡        | ⭐⭐⭐    | 3 GB          |
| medium | 1.5 GB | 🐢        | ⭐⭐⭐⭐   | 5 GB          |
| large  | 2.9 GB | 🐢🐢      | ⭐⭐⭐⭐⭐ | 10 GB         |

**Recomendación para 5GB de video:**
- Con GPU: usa `small` o `medium`
- Sin GPU: usa `tiny` o `base`

## 📝 Formatos de Salida

- **txt**: Texto plano (default)
- **srt**: Para subtítulos en reproductores
- **vtt**: Para subtítulos en navegadores web
- **json**: Datos estructurados con timestamps

## ⚙️ Configuración Avanzada

### Usar CPU en lugar de GPU

Abre `transcribe.py` y cambia:
```python
# Línea 35 - Cambiar de:
model = WhisperModel(model_size, device="cuda", compute_type="float16")

# A:
model = WhisperModel(model_size, device="cpu", compute_type="int8")
```

## 🔥 Ejemplos Prácticos

```bash
# Transcribir video en español, modelo rápido
python transcribe.py mivideo.mp4 --model tiny --language es

# Transcribir y generar subtítulos SRT
python transcribe.py clase.mp4 --format srt --language es

# Máxima precisión (lento pero muy preciso)
python transcribe.py importante.mp4 --model large --language es

# Guardar en formato JSON para procesamiento posterior
python transcribe.py datos.mp4 --format json
```

## 📈 Tiempo Estimado

Para un video de **5GB** con modelo `base`:
- **Con GPU NVIDIA**: ~30-45 minutos
- **Sin GPU (CPU)**: ~3-5 horas

## 🆘 Solución de Problemas

### Error: "ffmpeg not found"
Instala FFmpeg siguiendo las instrucciones arriba

### Error: "CUDA out of memory"
Cambia a un modelo más pequeño o usa CPU:
```python
device="cpu", compute_type="int8"
```

### El proceso es muy lento
- Usa modelo más pequeño: `--model tiny`
- Instala CUDA si tienes GPU NVIDIA
- Especifica el idioma: `--language es` (acelera detección)

## 📚 Más Información

- Faster Whisper: https://github.com/guillaumekln/faster-whisper
- OpenAI Whisper: https://github.com/openai/whisper

---

**¡Listo para transcribir!** 🎉
# transcriptor-video
