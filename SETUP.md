# Pinterest MCP Server

Pinterest image search for Claude Code. Search pins by keyword, browse boards, get pin details.

## Tools

| Tool | What it does |
|------|-------------|
| `pinterest_search` | Search Pinterest by keyword, returns high-res image URLs |
| `pinterest_pin` | Get full details for a specific pin |
| `pinterest_board_pins` | List pins from a curated board |

## Setup

1. **Get a Pinterest access token:**
   - Go to https://developers.pinterest.com
   - Create an app
   - Generate an access token with `pins:read` and `boards:read` scopes

2. **Install dependencies:**
   ```bash
   python3.13 -m venv venv
   venv/bin/pip install -r requirements.txt
   ```

3. **Add to Claude Code** (`.mcp.json` in your project root):
   ```json
   {
     "mcpServers": {
       "pinterest": {
         "command": "/path/to/pinterest-mcp/venv/bin/python",
         "args": ["/path/to/pinterest-mcp/server.py"],
         "env": {
           "PINTEREST_ACCESS_TOKEN": "your_token_here"
         }
       }
     }
   }
   ```

## Usage

Once configured, Claude Code can call:

```
pinterest_search("morning routine aesthetic", limit=10)
pinterest_pin("123456789")
pinterest_board_pins("987654321", limit=50)
```
