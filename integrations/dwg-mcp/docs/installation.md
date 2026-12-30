# Installation & Antigravity Registration — `dwg-mcp-server` v0.2.6

> Keep `dwg-mcp-server` **external** to the `Archi_ai` repository (do not clone
> or copy its GPL-3.0 code into `Archi_ai`). Install only if you need direct
> `.dwg` or `AC1015` `.dxf` reading/inspection.

## Option A — Direct Verified Release Binary (Recommended for Controlled Environments)

Supported release archives for `v0.2.6`:
- Linux `x86_64`: `dwg-mcp-server-0.2.6-x86_64-unknown-linux-gnu.tar.gz`
  - GitHub digest: `sha256:0f26f7b5e59f011f671760d6d4a97733f707709dfe2e1543c3bbeef96a7221c1`
- Linux `arm64`: `dwg-mcp-server-0.2.6-aarch64-unknown-linux-gnu.tar.gz`
- macOS `arm64`: `dwg-mcp-server-0.2.6-aarch64-apple-darwin.tar.gz`
- macOS `x86_64`: `dwg-mcp-server-0.2.6-x86_64-apple-darwin.tar.gz`
- Windows `x64`: `dwg-mcp-server-0.2.6-x86_64-pc-windows-gnu.tar.gz`

Example (Linux `x86_64`, replacing `~/tools/dwg-mcp` and `~/cad-inbox` as needed):

```bash
mkdir -p ~/tools/dwg-mcp ~/cad-inbox
gh release download v0.2.6 -R dimitrovakulenko/dwg-mcp-server \
  -p "dwg-mcp-server-0.2.6-x86_64-unknown-linux-gnu.tar.gz" \
  -p "dwg-mcp-server-0.2.6-x86_64-unknown-linux-gnu.tar.gz.sha256" \
  -D ~/tools/dwg-mcp

echo "0f26f7b5e59f011f671760d6d4a97733f707709dfe2e1543c3bbeef96a7221c1  $HOME/tools/dwg-mcp/dwg-mcp-server-0.2.6-x86_64-unknown-linux-gnu.tar.gz" | sha256sum -c -
tar -xzf ~/tools/dwg-mcp/dwg-mcp-server-0.2.6-x86_64-unknown-linux-gnu.tar.gz -C ~/tools/dwg-mcp
```

## Option B — Pinned `npx` Launcher

Requires Node.js (tested upstream; downloads the matching native release archive
and checks its `.sha256` into `~/.cache/dwg-mcp-server/0.2.6/` on first launch):

```bash
npx -y @dmytro-prototypes/dwg-mcp-server@0.2.6 --help
```

## Registering in Google Antigravity

Per Antigravity's verified MCP configuration specification (`mcp_servers.md`):
- **Global config:** `~/.gemini/config/mcp_config.json`
- **Plugin config:** `plugins/<plugin_name>/mcp_config.json`
- Supported stdio keys: `command` (required), `args` (optional array), `env` (optional object).
  Do **not** add invented keys or legacy SSE URLs.

Merge the entry from [mcp-config.json](../configuration/mcp-config.json) into
`~/.gemini/config/mcp_config.json` after replacing the placeholder directory:

```json
{
  "mcpServers": {
    "dwg-mcp": {
      "command": "/ABSOLUTE/PATH/TO/dwg-mcp-server",
      "args": [],
      "env": {
        "DWG_MCP_ALLOWED_ROOTS": "/ABSOLUTE/PATH/TO/cad-inbox",
        "DWG_MCP_FEEDBACK_LOG": "/ABSOLUTE/PATH/TO/logs/dwg-mcp-feedback.jsonl"
      }
    }
  }
}
```

Use `;` (semicolon) to separate multiple directories in `DWG_MCP_ALLOWED_ROOTS`
(confirmed from `server/src/dwg_mcp_server/file_access.py`).

## Enabling the 3 Optional Skills in Antigravity

To keep ARCHI_AI V1.0's core 5 skills untouched, the 3 CAD-intake skills live
under `integrations/dwg-mcp/skills/`. When you have connected `dwg-mcp` and want
Antigravity to discover them, copy or symlink them into `.agents/skills/` (or
register their paths if using a custom plugin bundle), then restart/start a new
conversation so skill metadata is refreshed.

## Pre-Inspection Workaround for `ezdxf` R2010/R2018 DXF Files

Because `dwg-mcp-server v0.2.6` truncates strings in `AC1024`/`AC1032` DXF files
(see [compatibility-report.md](compatibility-report.md)), convert a **temporary
copy** to `AC1015` (R2000) before placing it in `DWG_MCP_ALLOWED_ROOTS`:

```bash
uv run python -c '
import ezdxf
doc = ezdxf.readfile("path/to/source.dxf")
doc.dxfversion = "AC1015"
doc.saveas("/ABSOLUTE/PATH/TO/cad-inbox/source_r2000_copy.dxf")
'
```

Always keep the original `R2018` `.dxf` untouched.
