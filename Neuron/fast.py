""""
import re
import hands
from commands import _clean

NUMBERS = {1: r"first|1st|one|1|पहिला|पहला", 2: r"second|2nd|two|2|दुसरा|दूसरा",
           3: r"third|3rd|three|3|तिसरा|तीसरा", 4: r"fourth|4th|four|4|चौथा",
           5: r"fifth|5th|five|5|पाचवा|पांचवा"}

RULES = [
    (r"volume up|increase (the )?volume|आवाज वाढव|(वॉल्यूम|आवाज़?) बढ़ाओ", lambda m: hands.control_volume("up")),
    (r"volume down|decrease (the )?volume|आवाज कमी कर|(वॉल्यूम|आवाज़?) कम करो", lambda m: hands.control_volume("down")),
    (r"mute|unmute|म्यूट( कर| करो)?", lambda m: hands.control_volume("mute")),
    (r"pause( (the )?video)?|resume|play pause|पॉज( कर| करो)?|थांब", lambda m: hands.press_keys("playpause")),
    (r"scroll down|खाली स्क्रोल कर|नीचे स्क्रोल करो", lambda m: hands.scroll("down")),
    (r"scroll up|वर स्क्रोल कर|ऊपर स्क्रोल करो", lambda m: hands.scroll("up")),
    (r"full ?screen|फुल स्क्रीन( कर| करो)?", lambda m: hands.press_keys("f")),
    (r"go back|मागे जा|पीछे जाओ", lambda m: hands.press_keys("alt+left")),
    (r"close (the )?tab", lambda m: hands.press_keys("ctrl+w")),
    (r"(?:search|play) (.+) on youtube", lambda m: hands.youtube_search(m[1])),
    (r"(?:youtube|यूट्यूब) (?:var|वर|पर) (.+?) (?:लाव|शोध|चलाओ|सर्च कर|सर्च करो|lav|search kar)", lambda m: hands.youtube_search(m[1])),
    (r"click (?:on )?(?!.*video)(.+)", lambda m: hands.click_on_screen(m[1])),
    (r"open (notepad|calculator|chrome|vs ?code|file explorer|explorer|paint)", lambda m: hands.open_app(m[1])),
]
for n, words in NUMBERS.items():
    RULES.append((rf"(?:play |click (?:on )?)?(?:the )?(?:{words}) (?:video|व्हिडिओ|वीडियो)( लाव| चलाओ)?",
                  lambda m, n=n: hands.play_video(n)))


def try_fast(text: str) -> str | None:
    Returns the result if a rule matched the whole command, else None.
    command = _clean(text)
    for pattern, action in RULES:
        match = re.fullmatch(pattern, command)
        if match:
            return action(match)
    return None
"""




import re
import hands
from commands import _clean

NUMBERS = {
    1: r"first|1st|one|1",
    2: r"second|2nd|two|2",
    3: r"third|3rd|three|3",
    4: r"fourth|4th|four|4",
    5: r"fifth|5th|five|5",
}

RULES = [
    (r"volume up|increase (the )?volume", lambda m: hands.control_volume("up")),
    (r"volume down|decrease (the )?volume", lambda m: hands.control_volume("down")),
    (r"mute|unmute", lambda m: hands.control_volume("mute")),
    (r"pause( (the )?video)?|resume|play pause", lambda m: hands.press_keys("playpause")),
    (r"scroll down", lambda m: hands.scroll("down")),
    (r"scroll up", lambda m: hands.scroll("up")),
    (r"full ?screen", lambda m: hands.press_keys("f")),
    (r"go back", lambda m: hands.press_keys("alt+left")),
    (r"close (the )?tab", lambda m: hands.press_keys("ctrl+w")),
    (r"(?:search|play) (.+) on youtube", lambda m: hands.youtube_search(m[1])),
    (r"click (?:on )?(?!.*video)(.+)", lambda m: hands.click_on_screen(m[1])),
    (r"open (notepad|calculator|chrome|vs ?code|file explorer|explorer|paint)", lambda m: hands.open_app(m[1])),
]

for n, words in NUMBERS.items():
    RULES.append((
        rf"(?:play |click (?:on )?)?(?:the )?(?:{words}) video",
        lambda m, n=n: hands.play_video(n),
    ))


def try_fast(text: str) -> str | None:
    """Returns the result if a rule matched the whole command, else None."""
    command = _clean(text)
    for pattern, action in RULES:
        match = re.fullmatch(pattern, command)
        if match:
            return action(match)
    return None