"""Pinterest MCP Server — image search for the reel pipeline.

Uses pinterest-dl (no API key needed) to search Pinterest and get
full-resolution image URLs.
"""

import json
from mcp.server.fastmcp import FastMCP
from pinterest_dl import PinterestDL

mcp = FastMCP("pinterest")


@mcp.tool()
def pinterest_search(
    query: str, limit: int = 10, min_width: int = 1080, min_height: int = 1080
) -> str:
    """Search Pinterest for images by keyword. Returns original full-res image URLs.

    Args:
        query: Search term (e.g. "morning routine aesthetic", "cluttered desk frustration")
        limit: Number of results (default 10)
        min_width: Minimum image width in pixels (default 1080)
        min_height: Minimum image height in pixels (default 1080)
    """
    api = PinterestDL.with_api()
    results = api.search(query, num=limit, min_resolution=(min_width, min_height))

    pins = []
    for r in results:
        pins.append({
            "id": r.id,
            "image_url": r.src,
            "pin_url": r.origin,
            "alt_text": r.alt or "",
            "resolution": list(r.resolution) if r.resolution else None,
        })

    return json.dumps(pins, indent=2)


@mcp.tool()
def pinterest_download(
    query: str, output_dir: str, limit: int = 10, min_width: int = 1080, min_height: int = 1080
) -> str:
    """Search Pinterest and download images directly to a folder.

    Args:
        query: Search term
        output_dir: Directory to save images to (e.g. "~/Documents/reels/2026-03-31_my-reel/images/")
        limit: Number of images to download (default 10)
        min_width: Minimum image width in pixels (default 1080)
        min_height: Minimum image height in pixels (default 1080)
    """
    import os
    output_dir = os.path.expanduser(output_dir)
    os.makedirs(output_dir, exist_ok=True)

    api = PinterestDL.with_api()
    results = api.search_and_download(
        query=query,
        output_dir=output_dir,
        num=limit,
        min_resolution=(min_width, min_height),
    )

    downloaded = []
    for r in results:
        downloaded.append({
            "id": r.id,
            "image_url": r.src,
            "local_path": str(r.local_path) if r.local_path else None,
            "resolution": list(r.resolution) if r.resolution else None,
        })

    return json.dumps(downloaded, indent=2)


@mcp.tool()
def pinterest_board(url: str, limit: int = 25) -> str:
    """Scrape pins from a Pinterest board URL. Useful for pulling from curated mood boards.

    Args:
        url: Full Pinterest board URL (e.g. "https://www.pinterest.com/username/board-name/")
        limit: Number of pins to return (default 25)
    """
    api = PinterestDL.with_api()
    results = api.scrape(url, num=limit, min_resolution=(0, 0))

    pins = []
    for r in results:
        pins.append({
            "id": r.id,
            "image_url": r.src,
            "pin_url": r.origin,
            "resolution": list(r.resolution) if r.resolution else None,
        })

    return json.dumps(pins, indent=2)


if __name__ == "__main__":
    mcp.run()
