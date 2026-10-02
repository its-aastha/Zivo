import webbrowser
from urllib.parse import quote


# ==========================================
# MEDIA PLATFORM URLS
# ==========================================

MEDIA_PLATFORMS = {
    "spotify": "https://open.spotify.com",
    "youtube": "https://www.youtube.com",
}


# ==========================================
# PLAY MEDIA
# ==========================================

def play_media(platform: str, query: str):
    """
    Open a media platform and search for the requested
    song/video/content.

    Examples:
        play_media("spotify", "Samajavaragamana")
        play_media("youtube", "Python tutorial")
    """

    platform = platform.strip().lower()
    query = query.strip()

    if not query:
        return "I need the name of the song or video."

    if platform == "spotify":
        # Try Spotify desktop first.
        try:
            spotify_uri = f"spotify:search:{quote(query)}"
            if webbrowser.open(spotify_uri):
                return f"Opening Spotify search for {query}."
        except Exception:
            pass

        # Web fallback.
        url = f"https://open.spotify.com/search/{quote(query)}"
        webbrowser.open(url)

        return f"Opening Spotify search for {query}."

    if platform == "youtube":
        # YouTube search page.
        url = (
            "https://www.youtube.com/results?search_query="
            f"{quote(query)}"
        )

        webbrowser.open(url)

        return f"Opening YouTube search for {query}."

    return (
        f"I don't know how to play media on {platform} yet."
    )
