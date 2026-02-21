import threading
import sounddevice as sd
import soundfile as sf
import numpy as np

SAMPLE_RATE = 44100
CHANNELS = 1


def record(output_path: str = "recording.wav"):
    """Enterで録音開始、もう一度Enterで停止してWAVファイルに保存する"""
    input("Enterキーを押すと録音開始...")

    chunks = []
    stop_event = threading.Event()

    def callback(indata, frames, time, status):
        if not stop_event.is_set():
            chunks.append(indata.copy())

    print("録音中... Enterキーを押すと停止")
    with sd.InputStream(samplerate=SAMPLE_RATE, channels=CHANNELS, dtype="float32", callback=callback):
        input()
        stop_event.set()

    print("録音完了")

    audio = np.concatenate(chunks, axis=0)
    sf.write(output_path, audio, SAMPLE_RATE)
    print(f"保存しました: {output_path}")


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="マイクで録音してWAVファイルに保存（Enterで開始/停止）")
    parser.add_argument("-o", "--output", default="recording.wav", help="出力ファイル名（デフォルト: recording.wav）")
    args = parser.parse_args()

    record(args.output)
