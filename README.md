# qwen3-tts

Apple Silicon (MLX) 上で Qwen3-TTS モデルを使った音声合成を行うスクリプト集。

## 機能

3 種類の音声合成モードを提供します。

| モード | 関数 | 概要 |
|--------|------|------|
| Voice Cloning | `voice_cloning` | 参照音声ファイルの話者をクローンして合成 |
| Custom Voice | `custom_voice` | 定義済みスピーカーと言語・スタイル指定で合成 |
| Voice Design | `voice_design` | テキストで声質を記述して合成 |

## 必要環境

- macOS (Apple Silicon)
- Python 3.13+
- [uv](https://docs.astral.sh/uv/)

## セットアップ

```bash
# 依存ライブラリのインストール
uv sync

# Hugging Face トークンの設定（モデルダウンロードに必要）
cp .env.sample .env
# .env を開いて HF_TOKEN を設定
```

## 使い方

### 音声クローニング

参照音声（WAV）と対応するテキストを用意してクローンします。

```bash
uv run qwen3_tts.py
```

`qwen3_tts.py` の `__main__` ブロックを編集して `text` / `ref_audio` / `ref_text` を変更してください。

### 録音（参照音声の作成）

```bash
uv run record.py -o recording.wav
```

Enter キーで録音開始・停止します。

### コードからの利用

```python
from qwen3_tts import voice_cloning, custom_voice, voice_design
import numpy as np
import sounddevice as sd

# Voice Cloning
audio = voice_cloning(
    text="合成したいテキスト",
    ref_audio="recording.wav",
    ref_text="参照音声の書き起こし",
)

# Custom Voice
audio = custom_voice(
    text="合成したいテキスト",
    speaker="Vivian",
    language="Japanese",
    instruct="落ち着いたトーンで",
)

# Voice Design
audio = voice_design(
    text="合成したいテキスト",
    language="Japanese",
    instruct="A cheerful young female voice with high pitch.",
)

sd.play(np.array(audio), samplerate=24000)
sd.wait()
```

## 使用モデル

| モード | モデル |
|--------|--------|
| Voice Cloning | `mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16` |
| Custom Voice | `mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16` |
| Voice Design | `mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16` |
