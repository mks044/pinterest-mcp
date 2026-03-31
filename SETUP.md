# Pinterest MCP Server

Pinterest image search for Claude Code. No API key needed — uses pinterest-dl under the hood.

## Tools

| Tool | What it does |
|------|-------------|
| `pinterest_search` | Search by keyword, returns full-res image URLs with resolution info |
| `pinterest_download` | Search and download images directly to a folder |
| `pinterest_board` | Scrape pins from a board URL |

## Setup

1. **Install dependencies:**
   ```bash
   python3.13 -m venv venv
   venv/bin/pip install -r requirements.txt
   ```

2. **Add to Claude Code** (`.mcp.json` in your project root):
   ```json
   {
     "mcpServers": {
       "pinterest": {
         "command": "/path/to/pinterest-mcp/venv/bin/python",
         "args": ["/path/to/pinterest-mcp/server.py"]
       }
     }
   }
   ```

No API key, no developer account, no OAuth. Just install and go.

## Usage

```
pinterest_search("morning routine aesthetic", limit=10, min_width=1080, min_height=1080)
pinterest_download("cluttered desk frustration", output_dir="./images", limit=5)
pinterest_board("https://www.pinterest.com/username/board-name/", limit=25)
```
