import re
import time

from google import genai
from google.genai import types

import hands
from commands import has_wake_word, is_stop, is_yes
from ears import listen
from fast import try_fast
from neuron_config import APP_NAME, GEMINI_API_KEY, GEMINI_MODEL, SYSTEM_INSTRUCTION
from voice import speak

ACTIVE_SECONDS = 30  # after a reply, "Neuron" is not needed for this long
MAX_TURNS = 20  # start a fresh chat after this, so stored audio does not keep growing


def parse_language_tag(text: str) -> tuple[str, str]:
    """Extracts [mr], [hi], or [en] prefix from Neuron's response."""
    match = re.match(r"^\[(mr|hi|en)\]\s*(.*)$", text.strip(), re.DOTALL)
    if match:
        return match.group(1), match.group(2).strip()
    return "en", text.strip()


def ask_yes_no(question: str) -> bool:
    print(f"{APP_NAME}: {question}")
    speak(question)
    heard = listen()
    return bool(heard) and is_yes(heard[0])


def run_neuron() -> None:
    if not GEMINI_API_KEY or "your" in GEMINI_API_KEY.lower():
        print("Error: Please set your real GEMINI_API_KEY in the .env file.")
        return

    client = genai.Client(api_key=GEMINI_API_KEY)
    config = types.GenerateContentConfig(
        system_instruction=f"{SYSTEM_INSTRUCTION} Facts about the user: {hands.recall()}",
        tools=hands.ALL_TOOLS,
    )
    chat = client.chats.create(model=GEMINI_MODEL, config=config)
    turns = 0
    active_until = 0.0
    hands.confirm = ask_yes_no

    print(f"=== {APP_NAME} is Online ===")
    print("Start every command with 'Neuron'. Say 'Neuron stop' to quit.\n")
    speak("Neuron is online and ready.")

    while True:
        heard = listen()
        if not heard:
            continue
        text, wav = heard
        active = time.monotonic() < active_until
        if not active and not has_wake_word(text):
            print("(ignored: say 'Neuron' first)")
            continue
        if is_stop(text, active):
            speak("Neuron बंद होत आहे.", lang="mr")
            break

        try:
            done = try_fast(text)
        except Exception as e:
            print(f"[Fast command failed, asking Gemini]: {e}")
            done = None
        if done is not None:
            print(f"{APP_NAME}: {done}")
            ok = done.startswith(("Successfully", "Volume", "Scrolled", "Done", "Clicked", "Playing", "Results"))
            speak("Yes boss." if ok else done)
            active_until = time.monotonic() + ACTIVE_SECONDS
            continue

        if turns >= MAX_TURNS:
            chat = client.chats.create(model=GEMINI_MODEL, config=config)
            turns = 0
        print("Thinking...")
        try:
            response = chat.send_message(
                types.Part.from_bytes(data=wav, mime_type="audio/wav")
            )
            turns += 1
            lang, reply = parse_language_tag(
                response.text or "[en] I could not confirm that."
            )
            print(f"{APP_NAME} [{lang}]: {reply}")
            speak(reply, lang=lang)
        except Exception as e:
            print(f"[{APP_NAME} Error]: {e}")
            speak("Sorry, something went wrong.")
        active_until = time.monotonic() + ACTIVE_SECONDS


if __name__ == "__main__":
    run_neuron()
