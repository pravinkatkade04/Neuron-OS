"""One Chrome window that Neuron controls (own profile folder, kept between runs)."""
import os
from urllib.parse import quote_plus
from playwright.sync_api import sync_playwright

_PROFILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "chrome_profile")
_pw = _ctx = _page = None
_videos: list[tuple[str, str]] = []  # (title, url) from the last YouTube search


def page():
    global _pw, _ctx, _page
    if _page and not _page.is_closed():
        return _page
    _pw = _pw or sync_playwright().start()
    try:
        _page = _ctx.new_page()
    except Exception:  # first use, or the window was closed
        _ctx = _pw.chromium.launch_persistent_context(
            _PROFILE, channel="chrome", headless=False, no_viewport=True,
            args=["--start-maximized"])
        _page = _ctx.pages[0] if _ctx.pages else _ctx.new_page()
    return _page


def goto(url: str) -> None:
    p = page()
    p.goto(url, wait_until="domcontentloaded")
    p.bring_to_front()


def youtube_search(query: str) -> list[str]:
    global _videos
    goto(f"https://www.youtube.com/results?search_query={quote_plus(query)}")
    links = page().locator("ytd-video-renderer a#video-title")
    links.first.wait_for(timeout=10000)
    _videos = [(a.get_attribute("title") or a.inner_text(),
                "https://www.youtube.com" + a.get_attribute("href"))
               for a in links.all()[:8]]
    return [t for t, _ in _videos]


def play(number: int) -> str:
    if not 1 <= number <= len(_videos):
        return "There is no video with that number. Search first."
    title, url = _videos[number - 1]
    goto(url)
    return f"Playing {title}"
