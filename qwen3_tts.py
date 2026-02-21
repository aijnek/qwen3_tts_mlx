from mlx_audio.tts.utils import load_model
from dotenv import load_dotenv

load_dotenv()


def voice_cloning(text, ref_audio, ref_text):
    model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-Base-bf16")
    results = list(model.generate(
        text=text,
        ref_audio=ref_audio,
        ref_text=ref_text,
    ))

    audio = results[0].audio  # mx.array
    return audio


def custom_voice(text, speaker, language, instruct):
    model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-CustomVoice-bf16")
    results = list(model.generate_custom_voice(
        text=text,
        speaker=speaker,
        language=language,
        instruct=instruct,
    ))

    audio = results[0].audio  # mx.array
    return audio


def voice_design(text, language, instruct):
    model = load_model("mlx-community/Qwen3-TTS-12Hz-1.7B-VoiceDesign-bf16")
    results = list(model.generate_voice_design(
        text=text,
        language=language,
        instruct=instruct,
    ))

    audio = results[0].audio  # mx.array
    return audio

if __name__ == "__main__":
    import numpy as np
    import sounddevice as sd

    SAMPLE_RATE = 24000

    audio = voice_cloning(
        text="おはよう．昨日はカーリングの試合を夜遅くまでみていたから，とても眠いよ...",
        ref_audio="recording.wav",
        ref_text="これは私の声のサンプルです．いい感じの音声を合成してくださいね．",
    )

    """
    audio = custom_voice(
        text="こんにちは．会えてうれしいです.",
        speaker="Vivian",
        language="Japanese",
        instruct="あまりうれしくなさそうな感じで",
    )
    """

    """
    audio = voice_design(
        text="あなたは変わった人ですね",
        language="Japanese",
        instruct="A cheerful young female voice with high pitch and energetic tone.",
    )
    """
    audio_np = np.array(audio)
    sd.play(audio_np, samplerate=SAMPLE_RATE)
    sd.wait()
