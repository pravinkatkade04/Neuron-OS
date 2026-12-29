# Neuron Desktop Voice Assistant

A multilingual (Marathi, Hindi, English) voice assistant for Windows powered by Gemini function calling, SpeechRecognition, and Edge-TTS.

## Setup

1. Extract the `Neuron/` folder.
2. Copy `.env.example` to `.env` and add your `GEMINI_API_KEY`.
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Run Neuron:
   ```bash
   python main.py
   ```


## Using it
- Instant commands: "volume up", "pause", "scroll down", "full screen", "go back", "search lofi on youtube", "play second video", "click on subscribe".
- Neuron uses its own Chrome window (Google Chrome must be installed).
- Use headphones, or the video's sound may be heard as a command.
- Say "Neuron" to wake it. For 60 seconds after each reply you can speak without it.
- Say "Neuron stop" or "न्यूरॉन बंद कर" to quit.
- Before typing text or locking the screen, Neuron asks. Answer "yes" / "हो" / "हां".
