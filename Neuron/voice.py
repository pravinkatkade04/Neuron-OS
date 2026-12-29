import asyncio
import hashlib
import os
import threading
import edge_tts
import pygame
from neuron_config import VOICES

pygame.mixer.init()


async def _synthesize(text: str, voice: str, output_path: str) -> None:
    communicate = edge_tts.Communicate(text=text, voice=voice)
    await communicate.save(output_path)


CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tts_cache")


def speak(text: str, lang: str = "en") -> None:
    """Speaks text. Audio is cached, so repeated phrases play at once."""
    if not text.strip():
        return
    voice = VOICES.get(lang, VOICES["en"])
    os.makedirs(CACHE, exist_ok=True)
    path = os.path.join(CACHE, hashlib.md5(f"{voice}{text}".encode()).hexdigest() + ".mp3")
    try:
        if not os.path.exists(path):
            # own thread: the browser library already runs an event loop in the main one
            worker = threading.Thread(
                target=lambda: asyncio.run(_synthesize(text, voice, path + ".part")))
            worker.start()
            worker.join()
            os.replace(path + ".part", path)
        pygame.mixer.music.load(path)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pygame.time.Clock().tick(10)
        pygame.mixer.music.unload()
    except Exception as e:
        print(f"[Voice Error]: {e}")
