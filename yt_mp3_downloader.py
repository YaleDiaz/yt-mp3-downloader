"""
YouTube → MP3 Downloader
Requiere: pip install yt-dlp
FFmpeg debe estar instalado en el sistema.
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading
import os
import sys
import subprocess

# ── Intentar importar yt_dlp ──────────────────────────────────────────────────
try:
    import yt_dlp
    YT_DLP_OK = True
except ImportError:
    YT_DLP_OK = False


# ── Paleta de colores ─────────────────────────────────────────────────────────
BG       = "#0f0f0f"
CARD     = "#1a1a1a"
BORDER   = "#2a2a2a"
RED      = "#ff0000"
RED_DIM  = "#cc0000"
WHITE    = "#ffffff"
GRAY     = "#aaaaaa"
GRAY_DIM = "#555555"
GREEN    = "#1db954"


class App(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("YT → MP3")
        self.geometry("620x560")
        self.resizable(False, False)
        self.configure(bg=BG)
        self._center()

        self.download_path = tk.StringVar(value=os.path.expanduser("~/Downloads"))
        self.quality       = tk.StringVar(value="320")
        self.status_text   = tk.StringVar(value="Listo para descargar")
        self.progress_val  = tk.DoubleVar(value=0)
        self.is_running    = False

        self._build_ui()

        if not YT_DLP_OK:
            self._show_install_warning()

    # ── Centrar ventana ───────────────────────────────────────────────────────
    def _center(self):
        self.update_idletasks()
        sw, sh = self.winfo_screenwidth(), self.winfo_screenheight()
        x = (sw - 620) // 2
        y = (sh - 560) // 2
        self.geometry(f"620x560+{x}+{y}")

    # ── UI ────────────────────────────────────────────────────────────────────
    def _build_ui(self):
        # Header
        hdr = tk.Frame(self, bg=BG, pady=24)
        hdr.pack(fill="x")
        tk.Label(hdr, text="▶  YT → MP3", font=("Helvetica", 22, "bold"),
                 bg=BG, fg=WHITE).pack()
        tk.Label(hdr, text="Descarga audio de YouTube en alta calidad",
                 font=("Helvetica", 10), bg=BG, fg=GRAY).pack(pady=(4, 0))

        # Separador
        tk.Frame(self, bg=BORDER, height=1).pack(fill="x")

        # Card principal
        card = tk.Frame(self, bg=CARD, padx=30, pady=28)
        card.pack(fill="both", expand=True, padx=20, pady=20)

        # URL
        tk.Label(card, text="URL de YouTube", font=("Helvetica", 10, "bold"),
                 bg=CARD, fg=GRAY).grid(row=0, column=0, sticky="w")
        url_frame = tk.Frame(card, bg=BORDER, pady=1, padx=1)
        url_frame.grid(row=1, column=0, columnspan=2, sticky="ew", pady=(4, 16))
        self.url_entry = tk.Entry(url_frame, font=("Courier", 11),
                                  bg="#111111", fg=WHITE, insertbackground=WHITE,
                                  relief="flat", bd=6)
        self.url_entry.pack(fill="x")
        self.url_entry.insert(0, "https://www.youtube.com/watch?v=...")
        self.url_entry.bind("<FocusIn>",  self._clear_placeholder)
        self.url_entry.bind("<FocusOut>", self._restore_placeholder)

        # Carpeta de destino
        tk.Label(card, text="Carpeta de destino", font=("Helvetica", 10, "bold"),
                 bg=CARD, fg=GRAY).grid(row=2, column=0, sticky="w")
        dest_row = tk.Frame(card, bg=CARD)
        dest_row.grid(row=3, column=0, columnspan=2, sticky="ew", pady=(4, 16))
        dest_row.columnconfigure(0, weight=1)
        dest_frame = tk.Frame(dest_row, bg=BORDER, pady=1, padx=1)
        dest_frame.grid(row=0, column=0, sticky="ew")
        tk.Entry(dest_frame, textvariable=self.download_path,
                 font=("Courier", 10), bg="#111111", fg=WHITE,
                 insertbackground=WHITE, relief="flat", bd=5,
                 state="readonly").pack(fill="x")
        tk.Button(dest_row, text="  Cambiar  ", font=("Helvetica", 9, "bold"),
                  bg=BORDER, fg=WHITE, activebackground=GRAY_DIM,
                  activeforeground=WHITE, relief="flat", cursor="hand2",
                  command=self._browse, padx=8).grid(row=0, column=1, padx=(8,0))

        # Calidad
        tk.Label(card, text="Calidad de audio (kbps)",
                 font=("Helvetica", 10, "bold"), bg=CARD, fg=GRAY
                 ).grid(row=4, column=0, sticky="w")
        q_frame = tk.Frame(card, bg=CARD)
        q_frame.grid(row=5, column=0, sticky="w", pady=(4, 20))
        for q in ("128", "192", "256", "320"):
            tk.Radiobutton(q_frame, text=q, variable=self.quality, value=q,
                           font=("Helvetica", 10), bg=CARD, fg=WHITE,
                           selectcolor=BG, activebackground=CARD,
                           activeforeground=WHITE).pack(side="left", padx=(0,12))

        card.columnconfigure(0, weight=1)

        # Botón descargar
        self.btn = tk.Button(card, text="⬇  DESCARGAR MP3",
                             font=("Helvetica", 12, "bold"),
                             bg=RED, fg=WHITE, activebackground=RED_DIM,
                             activeforeground=WHITE, relief="flat",
                             cursor="hand2", padx=20, pady=12,
                             command=self._start_download)
        self.btn.grid(row=6, column=0, columnspan=2, sticky="ew")

        # Progreso
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("Red.Horizontal.TProgressbar",
                        troughcolor=BORDER, background=RED,
                        lightcolor=RED, darkcolor=RED, bordercolor=BORDER)
        self.pb = ttk.Progressbar(card, variable=self.progress_val,
                                  style="Red.Horizontal.TProgressbar",
                                  maximum=100)
        self.pb.grid(row=7, column=0, columnspan=2, sticky="ew", pady=(14, 6))

        # Status
        tk.Label(card, textvariable=self.status_text, font=("Helvetica", 9),
                 bg=CARD, fg=GRAY, wraplength=520, justify="left"
                 ).grid(row=8, column=0, columnspan=2, sticky="w")

        # Footer
        tk.Label(self, text="Usa yt-dlp + FFmpeg  •  Solo descarga contenido con licencia libre",
                 font=("Helvetica", 8), bg=BG, fg=GRAY_DIM).pack(pady=(0,10))

    # ── Helpers URL entry ─────────────────────────────────────────────────────
    _placeholder = "https://www.youtube.com/watch?v=..."

    def _clear_placeholder(self, _):
        if self.url_entry.get() == self._placeholder:
            self.url_entry.delete(0, "end")
            self.url_entry.config(fg=WHITE)

    def _restore_placeholder(self, _):
        if not self.url_entry.get():
            self.url_entry.insert(0, self._placeholder)
            self.url_entry.config(fg=GRAY_DIM)

    # ── Carpeta ───────────────────────────────────────────────────────────────
    def _browse(self):
        path = filedialog.askdirectory(initialdir=self.download_path.get())
        if path:
            self.download_path.set(path)

    # ── Descarga ──────────────────────────────────────────────────────────────
    def _start_download(self):
        if not YT_DLP_OK:
            self._show_install_warning()
            return

        url = self.url_entry.get().strip()
        if not url or url == self._placeholder:
            messagebox.showwarning("URL vacía", "Pega la URL de YouTube primero.")
            return

        if self.is_running:
            return

        self.is_running = True
        self.btn.config(state="disabled", text="Descargando…", bg=GRAY_DIM)
        self.progress_val.set(0)
        self.status_text.set("Iniciando descarga…")
        threading.Thread(target=self._download_thread,
                         args=(url,), daemon=True).start()

    def _download_thread(self, url):
        out_dir = self.download_path.get()
        quality = self.quality.get()

        def progress_hook(d):
            if d["status"] == "downloading":
                pct = d.get("_percent_str", "0%").strip().replace("%", "")
                try:
                    self.progress_val.set(float(pct))
                except ValueError:
                    pass
                speed = d.get("_speed_str", "")
                eta   = d.get("_eta_str", "")
                self.status_text.set(f"Descargando… {pct}%  |  {speed}  |  ETA {eta}")
            elif d["status"] == "finished":
                self.progress_val.set(95)
                self.status_text.set("Convirtiendo a MP3…")

        ydl_opts = {
            "format": "bestaudio/best",
            "outtmpl": os.path.join(out_dir, "%(title)s.%(ext)s"),
            "postprocessors": [{
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            }],
            "progress_hooks": [progress_hook],
            "quiet": True,
            "no_warnings": True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(url, download=True)
                title = info.get("title", "archivo")
            self.progress_val.set(100)
            self.status_text.set(f'✅  Listo: "{title}.mp3"  →  {out_dir}')
            messagebox.showinfo("¡Descarga completa!",
                                f"'{title}.mp3' guardado en:\n{out_dir}")
        except Exception as e:
            self.status_text.set(f"❌  Error: {e}")
            messagebox.showerror("Error en descarga", str(e))
        finally:
            self.is_running = False
            self.btn.config(state="normal", text="⬇  DESCARGAR MP3", bg=RED)

    # ── Aviso instalación ─────────────────────────────────────────────────────
    def _show_install_warning(self):
        msg = (
            "yt-dlp no está instalado.\n\n"
            "Abre una terminal y ejecuta:\n\n"
            "    pip install yt-dlp\n\n"
            "También necesitas FFmpeg instalado en tu sistema:\n"
            "  • Windows: https://ffmpeg.org/download.html\n"
            "  • Mac:     brew install ffmpeg\n"
            "  • Linux:   sudo apt install ffmpeg"
        )
        messagebox.showwarning("Dependencias faltantes", msg)


# ── Entry point ───────────────────────────────────────────────────────────────
if __name__ == "__main__":
    app = App()
    app.mainloop()
