# Runbook — Transcripción de sesiones grabadas con VoxType

Guía reproducible para transcribir audios largos (`.m4a`) a texto con VoxType en Omarchy.

## Objetivo

Transcribir `Dungeons and Dragons - sesión #2.m4a` (61 MB, 2:01:31) a un markdown ordenado.

## Contexto inicial

- **Herramienta:** VoxType (`/usr/bin/voxtype`), push-to-talk de voz-a-texto para Linux/Wayland
- **Config por defecto:** modelo `base.en` (solo inglés) con daemon activo (pid 2445) para dictado — ese daemon **no** afecta al modo `transcribe` si se pasa override de modelo
- **Hardware:** Ryzen 7 7840HS (16 hilos, AVX-512), 61 GB RAM, RTX 4050 (GPU no usable: el binario activo es solo-CPU)

## Paso a paso

### 1. Verificar qué soporta voxtype

```bash
voxtype --help        # comandos: daemon, transcribe, meeting, setup, config, info...
voxtype transcribe --help
voxtype info models   # catálogo de modelos instalados/descargables
```

⚠️ **Gotcha:** `transcribe` solo acepta **WAV PCM 16kHz mono**. Otros formatos (m4a/AAC) requieren conversión previa.

⚠️ **Gotcha:** los flags `--model`, `--language`, `--threads` son **globales** y van **antes** del subcomando:

```bash
# correcto
voxtype --model large-v3-turbo --language auto --threads 16 transcribe archivo.wav

# incorrecto (falla al parsear)
voxtype transcribe --model large-v3-turbo archivo.wav
```

### 2. Descargar el modelo

```bash
voxtype setup --download --model large-v3-turbo
# Guardado en ~/.local/share/voxtype/models/ggml-large-v3-turbo.bin (1.6 GB)
```

### 3. Convertir m4a → WAV 16kHz mono

```bash
# NOTA: no teclear el nombre del archivo a mano (ver gotcha NFD)
f=$(ls /home/seba/Documents/DnD/sesiones-grabadas/*.m4a)
ffmpeg -v error -y -i "$f" -ar 16000 -ac 1 -c:a pcm_s16le /tmp/opencode/sesion2.wav
# resultado: 223 MB de PCM s16le mono a 16kHz
```

⚠️ **Gotcha NFD:** el nombre del archivo usa caracteres Unicode combinados (á = `o` + acento combinante, forma NFD). Si se teclea `sesión` con acento precompilado (forma NFC), ffmpeg falla con "No such file or directory". Resolver con **glob** (`ls *.m4a`) y nunca tecleando el nombre.

### 4. Lanzar la transcripción (background)

```bash
nohup voxtype --model large-v3-turbo --language auto --threads 16 transcribe /tmp/opencode/sesion2.wav \
  > /tmp/opencode/transcripcion.log 2>&1 &
```

El log muestra: carga del modelo, buffers de cálculo, **auto-detección de idioma** (`es`, confianza 91%) y el texto por segmentos.

### 5. Monitorear

```bash
ps -p <PID> -o etime=,pcpu=    # tiempo transcurrido, %CPU (~1400% = 14 hilos activos)
tail -f /tmp/opencode/transcripcion.log
```

### 6. Extraer texto y armar markdown

Al terminar, el texto queda en `transcripcion.log`. Extraer los segmentos y pegarlos en:

```
/home/seba/Documents/DnD/sesiones-grabadas/dungeons and dragons - sesion #2.md
```

## Diagrama del pipeline (ASCII)

```
┌─────────────────────────────────┐
│ m4a original                    │
│ AAC 44.1kHz stereo · 61 MB      │
│ duración 2:01:31                │
└───────────────┬─────────────────┘
                │  ffmpeg  (-ar 16000 -ac 1 -c:a pcm_s16le)
                │  decodifica AAC y remuestrea
                ▼
┌─────────────────────────────────┐
│ WAV PCM s16le · 16 kHz mono     │
│ 223 MB                          │
└───────────────┬─────────────────┘
                │  voxtype transcribe
                │  flags globales antes del subcomando
                ▼
┌─────────────────────────────────────────────────────┐
│ whisper.cpp · Whisper large-v3-turbo                │
│ binario AVX-512 (solo-CPU) · 16 hilos               │
│                                                     │
│  pesos ggml q5_0 · 1.62 GB                          │
│                                                     │
│  ┌──────────┐   ┌────────────┐   ┌───────────────┐  │
│  │ conv     │──▶│ encoder    │──▶│ cross-attn    │  │
│  │ 36 MB    │   │ 212 MB     │   │               │  │
│  │ buffer   │   │ buffer     │   └──────┬────────┘  │
│  └──────────┘   └────────────┘          │           │
│                                         ▼           │
│  detección idioma: es (p=0.91)  ┌───────────────┐   │
│                                 │ decoder       │   │
│                                 │ 99 MB buffer  │   │
│                                 │ 4 capas (turbo│   │
│                                 │ vs 32 large-v3)│  │
│                                 └──────┬────────┘   │
└────────────────────────────────────────┼────────────┘
                                         ▼
                              ┌──────────────────────────────┐
                              │ texto por segmentos +        │
                              │ timestamps (stdout / log)    │
                              └──────────────┬───────────────┘
                                             │  curación manual
                                             ▼
                              ┌──────────────────────────────┐
                              │ markdown final               │
                              │ ...sesion #2.md              │
                              └──────────────────────────────┘
```

## El modelo usado: Whisper large-v3-turbo

| Característica | Valor |
|---|---|
| Familia | Whisper (OpenAI), portado a `whisper.cpp` (GGML) |
| Parámetros | ~809M |
| Arquitectura | encoder-decoder Transformer; decoder **distilado a 4 capas** (vs 32 de large-v3) |
| Peso en disco | **1.62 GB** (cuantización q5_0; fp16 original ~3 GB) |
| RAM en inferencia | ~2.4 GB (pesos + buffers ~400 MB) |
| Idiomas | ~90, con **auto-detección** de idioma |
| Traducción | puede traducir no-inglés → inglés (`--translate`) |
| Formato de entrada | PCM 16kHz mono (ventanas de ~30s) |

## Diferencias vs los otros motores/modelos de VoxType

Tabla comparativa de los 8 motores compilados en el binario (y sus modelos por defecto en el catálogo):

| Motor | Fabricante | Modelo por defecto | Idiomas | Notas clave |
|---|---|---|---|---|
| **whisper** | OpenAI | large-v3 / large-v3-turbo (port ggml) | ~90 | auto-detección de idioma, timestamps, `--translate`; el más completo para casos generales |
| parakeet | NVIDIA | parakeet-tdt-0.6b-v3 | v2: en · v3: ~25 idiomas europeos | FastConformer 600M; **muy rápido** (hasta 1000x realtime en GPU); streaming nativo; sin traducción |
| moonshine | Useful Sensors | base | en (variantes ja/zh/ko/ar experimentales) | Súper liviano (27M/61M); optimizado para frases cortas (<15s), 5x whisper-tiny en cortos |
| sensevoice | Alibaba | small (234M) | zh, en, yue, ja, ko | no-autoregresivo; etiqueta **emociones y eventos** (risas, aplausos) |
| paraformer | Alibaba | paraformer-zh | zh + en | no-autoregresivo; foco chino; streaming |
| dolphin | DataoceanAI | dolphin-base | en + zh (adicional según variante) | liviano, pensado para edge devices |
| omnilingual | Meta | omnilingual-300m | **1600+** (500+ nunca antes cubiertos) | LLM-ASR (wav2vec2 + decoder tipo LLM); **zero-shot** para lenguas long-tail; ~1x realtime en variante LLM |
| cohere | Cohere | cohere-transcribe-q4f16 | multilingüe comercial | calidad comercial (API portada a ONNX), cuantizaciones q4/q4f16/int8/fp16; sin traducción |

### ¿Por qué whisper large-v3-turbo para esta sesión?

- Sesión en **español con mezcla de inglés** → whisper maneja multilingüe + auto-detección
- **2 horas de audio** → turbo balancea calidad (distilado de large-v3) con velocidad (4 capas decoder)
- 61 GB RAM disponibles → el peso de 1.62 GB no es problema
- GPU sin soporte en el binario activo → turbo es viable en CPU puro

## Gotchas resumidos

1. `transcribe` = solo WAV 16kHz mono → convertir con ffmpeg primero
2. Flags globales (`--model`, `--language`, `--threads`) **antes** del subcomando
3. Nombres de archivo con acentos en forma NFD → resolver con `ls *.m4a`, no teclear
4. El binario activo es CPU-only (AVX-512); hay variantes Vulkan/CUDA recomendadas por `voxtype info variants` para acelerar
5. `language auto` detectó `es` con 91% de confianza
6. Whisper no identifica hablantes → atribución de participantes se aplica a mano más adelante
7. La salida termina con "..." — posible corte del último segmento de audio o truncamiento del buffer final (revisar contra el audio si importa)

## Timing (finales)

| Métrica | Valor |
|---|---|
| Duración del audio | 2:01:31 |
| Conversión ffmpeg | ~2 min |
| Transcripción (CPU 16 hilos) | 3935.70 s (~66 min) |
| Factor realtime | 1.85x (el audio corre 1.85 veces más rápido que el reloj) |
| Salida | 101k caracteres, ~2800 oraciones, 699 párrafos |
