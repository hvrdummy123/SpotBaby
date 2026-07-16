from mcp.server.fastmcp import FastMCP
from spotify_client import play_song as spotify_play_song

print("Server starting...")

mcp = FastMCP("spotify")

@mcp.tool()
def play_song(query: str) -> str:
    print(f"Tool called with: {query}")
    return spotify_play_song(query)

if __name__ == "__main__":
    print("Running MCP...")
    mcp.run()