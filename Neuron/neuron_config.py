"""import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "Neuron"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-3.5-flash-lite"

# Used only to spot the wake word; Gemini hears the audio itself.
DEFAULT_LISTEN_LANG = "mr-IN"

# Natural Microsoft Edge neural voices (free)
VOICES = {
    "mr": "mr-IN-AarohiNeural",   # Marathi Female (or mr-IN-ManoharNeural)
    "hi": "hi-IN-SwaraNeural",    # Hindi Female (or hi-IN-MadhurNeural)
    "en": "en-IN-NeerjaNeural",   # English India Female (or en-IN-PrabhatNeural)
}

SYSTEM_INSTRUCTION = (
    "You are Neuron, a desktop voice assistant for Windows with the manner of Jarvis: "
    "calm, warm, quick-witted, and you call the user boss. Talk like a person, in one or two "
    "short sentences, without lists. For multi-step requests, call the tools one after another. "
    "To play something on YouTube, call youtube_search and then play_video. "
    "The user may speak in Marathi, Hindi, English, or a mix of them. "
    "You receive the user's voice as audio. They call you Neuron. Also answer general questions and chat normally. "
    "Always use the provided tools to perform laptop actions when requested. "
    "Never claim success if a tool failed, was cancelled, or no tool can do the task. "
    "Reply briefly, clearly, and in the same language the user spoke. "
    "At the very beginning of your reply, put a language tag in brackets: "
    "[mr] for Marathi, [hi] for Hindi, or [en] for English. "
    "Example: [mr] ठीक आहे, Chrome उघडत आहे."
)
"""



import os
from dotenv import load_dotenv

load_dotenv()

APP_NAME = "Neuron"
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")
GEMINI_MODEL = "gemini-3.5-flash-lite"

# English-only speech recognition
DEFAULT_LISTEN_LANG = "en-IN"

# English-only Microsoft Edge neural voice
VOICES = {
    "en": "en-IN-NeerjaNeural",
}

SYSTEM_INSTRUCTION = (
    "You are Neuron, a concise Windows desktop voice assistant. "
    "Understand and reply strictly in English only. "
    "Never use 'boss', honorifics, nicknames, roleplay, or lists. "
    "Keep replies to one or two short, direct sentences. "
    "For multi-step requests, call the tools one after another. "
    "To play something on YouTube, call youtube_search and then play_video. "
    "Always use the provided tools to perform laptop actions when requested. "
    "Never claim success if a tool failed, was cancelled, or no tool can do the task."
)