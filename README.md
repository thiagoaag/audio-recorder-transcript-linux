# audio-recorder-transcript-linux

Scripts simples para gravar e transcrever áudio no Linux: o `record_audio.py` grava a saída de áudio padrão junto com o microfone (com cancelamento de eco via `ffmpeg`/`pactl`) em um arquivo `gravacao_AAAAMMDD_HHMMSS.wav`, e o `trascripter.py` transcreve esse áudio em português com o `faster-whisper`, gerando um `.txt` com marcações de tempo — sem argumento ele usa a gravação mais recente da pasta.

## Instalação e uso

```bash
*Observação: é necessario ter instalado no sistema operacional estas ferramentas
"ffmpeg" "pulseaudio-utils" "python3-venv"

# Criar ambiente virtual Python
python3 -m venv .venv
source .venv/bin/activate
pip install faster-whisper

python3 record_audio.py   # Ctrl+C para parar
python3 trascripter.py    # ou: python3 trascripter.py gravacao_20260101_120000.wav
```
