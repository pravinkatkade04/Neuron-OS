import speech_recognition as sr
from neuron_config import DEFAULT_LISTEN_LANG

recognizer = sr.Recognizer()
# Keep recording through short breaths/pauses
recognizer.pause_threshold = 0.9
recognizer.non_speaking_duration = 0.4
recognizer.dynamic_energy_threshold = True
_calibrated = False


def listen() -> tuple[str, bytes] | None:
    """Returns (rough transcript, WAV audio), or None if nothing was understood."""
    global _calibrated
    with sr.Microphone() as source:
        print("\n[Neuron Listening...]")
        if not _calibrated:
            recognizer.adjust_for_ambient_noise(source, duration=1)
            _calibrated = True
        try:
            # Waits up to 8s for you to start, lets you speak up to 25s
            audio = recognizer.listen(source, timeout=8, phrase_time_limit=25)
        except sr.WaitTimeoutError:
            return None

    try:
        text = recognizer.recognize_google(audio, language=DEFAULT_LISTEN_LANG)
    except sr.UnknownValueError:
        return None
    except sr.RequestError as e:
        print(f"[Speech Recognition Error]: {e}")
        return None
    print(f"You: {text}")
    return text, audio.get_wav_data(convert_rate=16000)