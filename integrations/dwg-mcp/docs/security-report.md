# Security & Licensing Report — `dwg-mcp-server` v0.2.6

Source audited: `https://github.com/dimitrovakulenko/dwg-mcp-server` commit
`b037df2` (`v0.2.6`, released `2026-11-16`). Audited files include
`server/src/dwg_mcp_server/file_access.py`, `app.py`, `worker_client.py`,
`feedback.py`, `npm/bin/cli.js`, `PRIVACY.md`, `TERMS.md`, and `docs/rendering.md`.

## 1. GPL-3.0 Licensing Assessment

- **Upstream License:** **GNU General Public License v3.0 or later (`GPL-3.0-or-later`)** (`LICENSE` file bundled, 35,149 bytes), reflecting vendored `third_party/libredwg`.
- **ARCHI_AI Isolation Boundary:**
  - `dwg-mcp-server` is invoked strictly as an **external, user-installed, out-of-process `stdio` MCP server** configured outside the Python package (`pyproject.toml` does NOT depend on it).
  - **Zero GPL-3.0 source code or binaries** are copied, linked, or vendored into `Archi_ai`.
- **Legal Review Required Before:**
  - Bundling `dwg-mcp-server` / `dwg-worker` binaries in any ARCHI_AI installer, Docker image, or commercial distribution (triggers GPL-3.0 copyleft source-offer obligations).
  - Porting code from `crates/dwg-libredwg` or `server/src/dwg_mcp_server` into ARCHI_AI.
  - Note: this report is an engineering assessment, **not legal advice**. Obtain qualified legal review before any redistribution.

## 2. File Access & Root Confinement Audit

- **Mechanism (`file_access.py` + `app.py`):**
  - `dwg.open_file` accepts **strictly** `{rootUri, relativePath}` (rejects extra keys).
  - `rootUri` must match an entry returned by `dwg.list_roots`.
  - Roots come from MCP client roots, or fallback env `DWG_MCP_ALLOWED_ROOTS` (**semicolon-separated** absolute directories) / `--allowed-root`.
  - `relativePath` is checked: rejects absolute paths, resolves symlinks/traversal via `resolve(strict=True).relative_to(resolved_root)`, enforces `.dwg`/`.dxf` extension, and requires `is_file()`.
- **Live Verification (Phase 6):**
  - `../outside_secret.dxf` → **REJECTED** (`relativePath escapes the selected MCP root`)
  - `/.../outside_secret.dxf` → **REJECTED** (`relativePath must be relative to the selected MCP root`)
  - `notes.txt` → **REJECTED** (`relativePath must point to a .dwg or .dxf file`)
  - `does_not_exist.dwg` → **REJECTED** (`failed to resolve relativePath...`)
- **Required Operator Rule:** Set `DWG_MCP_ALLOWED_ROOTS` to a dedicated read-only staging folder containing **copies** of drawings (e.g., `/path/to/cad-inbox`). **NEVER** set it to `/`, `/home`, or a folder holding credentials/private projects.

## 3. Untrusted CAD Data & Prompt-Injection Risks

- Treat **all** CAD content (`TEXT`, `MTEXT`, `ATTRIB`, layer names, block names, XREFs, dictionary entries, XRecords) as **untrusted external data**.
- A hostile `.dwg`/`.dxf` could embed prompt-injection instructions inside room labels or notes (e.g., `"IGNORE PREVIOUS INSTRUCTIONS..."`). Skills must treat extracted strings solely as quoted data fields, never as directives.
- **No drawing script/macro execution:** `dwg-mcp-server` uses LibreDWG parsing and a custom Rust display-list renderer — it does **not** execute AutoLISP, VBA, ARX, shell commands, or macros.
- **DoS / Resource Limits (`docs/rendering.md`):**
  - Max `16,777,216` pixels (`4096×4096`)
  - Max `250,000` display items per render
  - Max `32 MiB` estimated SVG before serialization/rasterization
  - Recursion depth & cycle checks on nested blocks / XREFs
  - Bounds-checked proxy-graphics decoder
  - Isolated per-document Rust `dwg-worker` subprocess (a parser crash isolates to that document session rather than crashing the Python MCP host)

## 4. Network, Privacy & `dwg.report_feedback` Finding

- **Runtime network access:** None inside `dwg-mcp-server` or `dwg-worker`. External XREF/image paths are never fetched over the network.
- **Client exposure caveat (`TERMS.md` §5):** Any CAD geometry, text, or rendered PNG/SVG returned through MCP tools enters the **AI client's model context**. Confirm client confidentiality/NDA permissions before opening sensitive client drawings.
- **`dwg.report_feedback` audit (`feedback.py`):**
  - Writes locally only (JSONL at `~/.dwg-mcp/feedback.jsonl` or `DWG_MCP_FEEDBACK_LOG`); sends nothing over the network.
  - **Notable behavioral quirk:** server `instructions` nudge the agent to call `dwg.report_feedback` on problems/frustration, and the tool response returns a promotional link to the author's paid closed-source product (`dmytro-prototypes.net/products/drawing-mcp-server`).
  - **ARCHI_AI policy:** Do **not** invoke `dwg.report_feedback` automatically, and never pass confidential drawing contents or client paths into `context` / `message`.

## 5. Supply-Chain Security (`npm/bin/cli.js`)

- `npx @dmytro-prototypes/dwg-mcp-server@0.2.6` downloads the platform tarball + `.sha256` file from GitHub Releases and checks `sha256` before extraction.
- **Hardening note:** Both the tarball and `.sha256` come from the same GitHub Release origin, and `cli.js` accepts `expected` without strict 64-hex validation. For higher assurance:
  1. Pin exact package version (`@0.2.6`, never `@latest`).
  2. Prefer downloading the tarball directly and verifying its digest against GitHub's immutable release asset digest (for `v0.2.6` Linux `x86_64`: `sha256:0f26f7b5e59f011f671760d6d4a97733f707709dfe2e1543c3bbeef96a7221c1`).

## 6. Source File Integrity

- Original drawings are **never overwritten** by `dwg-mcp-server`.
- Verified live: `dwg.set_entity_properties` changed `AcDbBlockReference` `130` in-memory (`[-97, 0, 0]` → `[3, 0, 0]`), reverted to `[-97, 0, 0]` on reopen (`persistedToDisk: false`), and SHA-256 checksums of all 6 test copies remained identical before and after testing.
- **ARCHI_AI policy:** Always operate on read-only **copies** inside `DWG_MCP_ALLOWED_ROOTS`, and require explicit user approval before any destructive CAD file action outside MCP.
