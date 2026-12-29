"""Wake word, stop command and yes/no matching (English-only, fuzzy)."""
import re

# Matches "neuron" plus common mishearings like "neur", "nuron", "newron", "neuran", "neiron"
WAKE = re.compile(
    r"\b(?:h+e+y+\s+)?(?:n[eiuo]+r[oaue]?n?|new\s*ron|neur)\b",
    re.IGNORECASE,
)

STOP = {"stop", "exit", "shutdown", "shut down", "quit"}
YES = {"yes", "yeah", "yep"}


def _clean(text: str) -> str:
    text = WAKE.sub(" ", text.lower())
    return " ".join(re.sub(r"[.,!?]", " ", text).split())


def has_wake_word(text: str) -> bool:
    return bool(WAKE.search(text))


def is_stop(text: str, active: bool = False) -> bool:
    return (active or has_wake_word(text)) and _clean(text) in STOP


def is_yes(text: str) -> bool:
    return _clean(text) in YES