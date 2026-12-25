#!/usr/bin/env python3
"""Grava a saída padrão + microfone padrão. Ctrl+C para parar.

Usa cancelamento de eco em qualquer dispositivo.
"""
import subprocess
from datetime import datetime


def pactl(*args):
    return subprocess.check_output(["pactl", *args], text=True).strip()


def gravar():
    arquivo = f"gravacao_{datetime.now():%Y%m%d_%H%M%S}.wav"
    cmd = [
        "ffmpeg", "-hide_banner", "-loglevel", "error",
        "-f", "pulse", "-i", "@DEFAULT_MONITOR@",  # saída padrão
        "-f", "pulse", "-i", "default",            # microfone padrão
        "-filter_complex", "amix=inputs=2:duration=longest:normalize=0",
        arquivo,
    ]

    print(f"Gravando em {arquivo}... (Ctrl+C para parar)")
    processo = subprocess.Popen(cmd)
    try:
        processo.wait()
    except KeyboardInterrupt:
        try:
            processo.wait(timeout=5)  # o ffmpeg também recebe o Ctrl+C
        except (subprocess.TimeoutExpired, KeyboardInterrupt):
            processo.kill()
            processo.wait()
    print(f"Arquivo: {arquivo}")


def main():
    saida = pactl("get-default-sink")
    microfone = pactl("get-default-source")
    modulo = pactl("load-module", "module-echo-cancel", "aec_method=webrtc",
                   "source_name=mic_sem_eco", "sink_name=saida_sem_eco")
    try:
        pactl("set-default-source", "mic_sem_eco")
        pactl("set-default-sink", "saida_sem_eco")
        gravar()
    finally:
        pactl("unload-module", modulo)
        pactl("set-default-sink", saida)
        pactl("set-default-source", microfone)


if __name__ == "__main__":
    main()