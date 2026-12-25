#!/usr/bin/env python3
"""Transcreve áudio em pt-BR.

python3 transcrever.py              -> gravação mais recente da pasta atual
python3 transcrever.py arquivo.wav  -> arquivo específico
"""
import sys
from pathlib import Path

from faster_whisper import WhisperModel

if len(sys.argv) > 1:
    audio = Path(sys.argv[1])
else:
    gravacoes = sorted(Path.cwd().glob("gravacao_*.wav"))
    if not gravacoes:
        sys.exit("Nenhuma gravação encontrada.")
    audio = gravacoes[-1]

print(f"Transcrevendo {audio}...")
modelo = WhisperModel("small", device="cpu", compute_type="int8")
segmentos, _ = modelo.transcribe(str(audio), language="pt", vad_filter=True)

saida = audio.with_suffix(".txt")
with saida.open("w", encoding="utf-8") as f:
    for s in segmentos:
        minutos, segundos = divmod(int(s.start), 60)
        linha = f"[{minutos:02d}:{segundos:02d}] {s.text.strip()}"
        print(linha)
        f.write(linha + "\n")

print(f"Salvo: {saida}")