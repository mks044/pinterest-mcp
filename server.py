"""Pinterest MCP Server — image search for the reel pipeline."""

import os
import json
from mcp.server.fastmcp import FastMCP
import httpx

PINTEREST_API = "https://api.pinterest.com/v5"

mcp = FastMCP("pinterest")


def _get_token() -> str:
    token = os.environ.get("PINTEREST_ACCESS_TOKEN", "")
    if not token:
        raise RuntimeError(
            "PINTEREST_ACCESS_TOKEN not set. "
            "Get one at https://developers.pinterest.com/apps/"
        )
    return token


def _headers() -> dict:
    return {"Authorization": f"Bearer {_get_token()}"}


@mcp.tool()
async def pinterest_search(query: str, limit: int = 25) -> str:
    """Search Pinterest for images by keyword. Returns image URLs at multiple sizes.

    Args:
        query: Search term (e.g. "morning routine aesthetic", "cluttered desk frustration")
        limit: Number of results (1-50, default 25)
    """
    limit = max(1, min(50, limit))
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            f"{PINTEREST_API}/search/partner/pins",
            headers=_headers(),
            params={
                "term": query,
                "country_code": "US",
                "limit": limit,
            },
        )
        if resp.status_code == 403:
            # partner endpoint may not be available, fall back to user search
            resp = await client.get(
                f"{PINTEREST_API}/search/pins",
                headers=_headers(),
                params={"query": query, "bookmark": ""},
            )
        resp.raise_for_status()
        data = resp.json()

    results = []
    for pin in data.get("items", []):
        images = pin.get("media", {}).get("images", {})
        # grab the largest available image
        best_url = None
        for size_key in ["1200x", "600x", "400x300", "150x150"]:
            if size_key in images:
                best_url = images[size_key].get("url")
                break

        results.append({
            "id": pin.get("id"),
            "title": pin.get("title"),
            "description": pin.get("description", "")[:200],
            "image_url": best_url,
            "all_sizes": {k: v.get("url") for k, v in images.items()},
        })

    return json.dumps(results, indent=2)


@mcp.tool()
async def pinterest_pin(pin_id: str) -> str:
    """Get full details for a specific Pinterest pin.

    Args:
        pin_id: The numeric Pinterest pin ID.
    """
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            f"{PINTEREST_API}/pins/{pin_id}",
            headers=_headers(),
        )
        resp.raise_for_status()
        data = resp.json()

    images = data.get("media", {}).get("images", {})
    return json.dumps({
        "id": data.get("id"),
        "title": data.get("title"),
        "description": data.get("description"),
        "link": data.get("link"),
        "image_url": images.get("1200x", images.get("600x", {})).get("url"),
        "all_sizes": {k: v.get("url") for k, v in images.items()},
        "board_id": data.get("board_id"),
        "created_at": data.get("created_at"),
    }, indent=2)


@mcp.tool()
async def pinterest_board_pins(board_id: str, limit: int = 25) -> str:
    """List pins from a specific Pinterest board. Useful for pulling from curated mood boards.

    Args:
        board_id: The Pinterest board ID (numeric).
        limit: Number of pins to return (1-250, default 25).
    """
    limit = max(1, min(250, limit))
    async with httpx.AsyncClient(timeout=30) as client:
        resp = await client.get(
            f"{PINTEREST_API}/boards/{board_id}/pins",
            headers=_headers(),
            params={"page_size": limit},
        )
        resp.raise_for_status()
        data = resp.json()

    results = []
    for pin in data.get("items", []):
        images = pin.get("media", {}).get("images", {})
        best_url = None
        for size_key in ["1200x", "600x", "400x300", "150x150"]:
            if size_key in images:
                best_url = images[size_key].get("url")
                break
        results.append({
            "id": pin.get("id"),
            "title": pin.get("title"),
            "image_url": best_url,
        })

    return json.dumps(results, indent=2)


if __name__ == "__main__":
    mcp.run()
