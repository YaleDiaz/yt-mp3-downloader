# 🎵 YT → MP3 Downloader

Descargador de audio de YouTube con interfaz gráfica. Convierte cualquier video a MP3 en alta calidad directamente desde tu escritorio.

![Python](https://img.shields.io/badge/Python-3.8+-blue?style=flat-square&logo=python)
![Platform](https://img.shields.io/badge/Platform-Windows-lightgrey?style=flat-square&logo=windows)
![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)

---

## ✨ Características

- Interfaz gráfica moderna con tema oscuro
- Descarga audio en calidad **128 / 192 / 256 / 320 kbps**
- Barra de progreso en tiempo real (%, velocidad, ETA)
- Selección de carpeta de destino personalizada
- Compatible con cualquier URL de YouTube

---

## 📋 Requisitos

- Python 3.8 o superior
- FFmpeg instalado en el sistema

---

## 🚀 Instalación

### 1. Clona el repositorio

```bash
git clone https://github.com/TU_USUARIO/yt-mp3-downloader.git
cd yt-mp3-downloader
```

### 2. Instala las dependencias de Python

```bash
python -m pip install -r requirements.txt
```

### 3. Instala FFmpeg

**Windows:**
1. Descarga desde https://www.gyan.dev/ffmpeg/builds/ (`ffmpeg-release-essentials.zip`)
2. Extrae en `C:\ffmpeg`
3. Agrega `C:\ffmpeg\bin` a las variables de entorno (PATH)

**Mac:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

---

## ▶️ Uso

```bash
python yt_mp3_downloader.py
```

1. Pega la URL del video de YouTube
2. Selecciona la carpeta de destino
3. Elige la calidad de audio
4. Clic en **DESCARGAR MP3**

---

## 📁 Estructura del proyecto

```
yt-mp3-downloader/
├── yt_mp3_downloader.py   # Aplicación principal
├── requirements.txt        # Dependencias
├── README.md               # Este archivo
└── LICENSE                 # Licencia MIT
```

---

## ⚠️ Aviso legal

Este software es solo para uso personal. Descarga únicamente contenido de dominio público, con licencia Creative Commons o del que tengas los derechos correspondientes. El uso de esta herramienta para descargar contenido protegido por derechos de autor sin autorización puede violar los Términos de Servicio de YouTube.

---

## 📄 Licencia

Distribuido bajo la licencia MIT. Ver `LICENSE` para más información.
