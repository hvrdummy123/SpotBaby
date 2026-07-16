# from mcp.server.fastmcp import FastMCP
# from spotify_client import play_song as spotify_play_song

# print("Server starting...")

# mcp = FastMCP("spotify")

# @mcp.tool()
# def play_song(query: str) -> str:
#     print(f"Tool called with: {query}")
#     return spotify_play_song(query)

# if __name__ == "__main__":
#     print("Running MCP...")
#     mcp.run()

from mcp.server.fastmcp import FastMCP
from spotiBB.playback import (
    play_song,
    pause_playback,
    resume_playback,
    next_track,
    previous_track,
    set_volume,
    currently_playing,
)

mcp = FastMCP("spotify")


@mcp.tool()
def play_song_tool(query: str) -> str:
    return play_song(query)


@mcp.tool()
def pause_song() -> str:
    return pause_playback()


@mcp.tool()
def resume_song() -> str:
    return resume_playback()


@mcp.tool()
def next_song() -> str:
    return next_track()


@mcp.tool()
def previous_song() -> str:
    return previous_track()


@mcp.tool()
def set_song_volume(percent: int) -> str:
    return set_volume(percent)


@mcp.tool()
def current_song() -> str:
    return currently_playing()


if __name__ == "__main__":
    mcp.run()