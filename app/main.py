from faster_whisper import WhisperModel
from transformers import pipeline

HF_TOKEN = ""


def main():
    model = WhisperModel(
        "openai/whisper-small",
        device="cuda",  # или "cpu"
        compute_type="float16",
    )

    segments, info = model.transcribe("audio.wav", beam_size=5)

    print("Language:", info.language)

    for segment in segments:
        print(f"[{segment.start:.2f} -> {segment.end:.2f}]")
        print(segment.text)


if __name__ == "__main__":
    main()
