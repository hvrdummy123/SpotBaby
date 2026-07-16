from dotenv import load_dotenv
import spotipy
from spotipy.oauth2 import SpotifyOAuth

load_dotenv()

scope = (
    "user-modify-playback-state "
    "user-read-playback-state"
)

sp = spotipy.Spotify(
    auth_manager=SpotifyOAuth(scope=scope)
)


def play_song(query: str):
    results = sp.search(
        q=query,
        type="track",
        limit=1
    )

    tracks = results["tracks"]["items"]

    if not tracks:
        return f"No tracks found for '{query}'."

    track = tracks[0]

    devices = sp.devices()["devices"]

    if not devices:
        return (
            "No Spotify devices found. "
            "Open Spotify and start playback once."
        )

    active_device = next(
        (d for d in devices if d["is_active"]),
        devices[0]
    )

    sp.start_playback(
        device_id=active_device["id"],
        uris=[track["uri"]]
    )

    return (
        f"Playing {track['name']} "
        f"by {', '.join(a['name'] for a in track['artists'])}"
    )