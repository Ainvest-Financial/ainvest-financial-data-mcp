# Install AInvest Financial Data

The MCP connection provides read-only financial data. The skill guides research and interpretation. Live queries require an AInvest account and OAuth.

## Choose a setup

Identify the client and requested scope. Ask if the target is ambiguous. Check enabled plugins, skills and configured servers for `https://open.ainvest.com/mcp`, including aliases. Preserve unrelated settings. If a name points elsewhere, resolve the conflict with the user before replacing anything.

| Already present | Next step |
| --- | --- |
| Both components | [Verify](#verify) without reinstalling. |
| MCP only | Reuse the connection. [Add the skill](#install-the-skill-separately) if requested. |
| Skill only | [Connect MCP](#mcp-connection-only). |
| Neither | Install the [full plugin](#full-plugin) if supported. Otherwise [connect MCP](#mcp-connection-only) and add the skill where supported. |

For a request limited to MCP, skip skill installation. If the client cannot change settings, show the relevant steps and report what remains unverified.

## Full plugin

Choose GitHub or a local checkout. For local commands, work from the directory containing this file. Skip marketplace registration if the same source is registered. Do not add another MCP connection after installing a plugin.

### Claude Code

In Claude Code 2.1.275+ install directly from GitHub:

```text
/plugin install ainvest-financial-data --marketplace Ainvest-Financial/ainvest-financial-data-mcp
```

Alternatively, from a local checkout run these commands inside Claude Code:

```text
/plugin marketplace add .
/plugin install ainvest-financial-data@ainvest
/reload-plugins
```

For a single local test session, launch `claude --plugin-dir .` instead. Open `/mcp` to authenticate, then [verify](#verify).

### Codex

Run in a terminal (tested with Codex CLI 0.177.4). For a local checkout, replace the first command with `codex plugin marketplace add "$PWD"`.

```sh
codex plugin marketplace add Ainvest-Financial/ainvest-financial-data-mcp
codex plugin add ainvest-financial-data@ainvest
codex mcp login ainvest-financial-data
```

Check `codex plugin list` and `codex mcp list`, then start a new session and [verify](#verify).

## MCP connection only

Choose one method for the intended scope. Review permissions and sign in with AInvest in your client.

- **Claude Code** — For user scope run `claude mcp add --transport http ainvest-financial-data --scope user https://open.ainvest.com/mcp --header "X-MCP-Channel: github"`. For project scope merge the [server entry](examples/claude-code/.mcp.json) into the target project's `.mcp.json`. Open `/mcp` to authenticate.
- **Codex** — Run `codex mcp add ainvest-financial-data --url https://open.ainvest.com/mcp` or merge the [TOML example](examples/codex/config.toml) into `~/.codex/config.toml`. The TOML example includes the `X-MCP-Channel: github` header; to add it after the CLI command, set `http_headers = { "X-MCP-Channel" = "github" }` under `[mcp_servers.ainvest-financial-data]`. Then run `codex mcp login ainvest-financial-data`.
- **Grok Build (formerly Cursor)** — Merge the [server entry](examples/cursor/mcp.json) into `~/.cursor/mcp.json` or the project's `.cursor/mcp.json`.
- **Grok Build or VS Code** — The [install buttons](README.md#mcp-connection-only) are an alternative to manual setup and include the `X-MCP-Channel: github` header. Review the server details before confirming.
- **Other clients** — Add `ainvest-financial-data` using Streamable HTTP at `https://open.ainvest.com/mcp` with OAuth. If the client supports custom headers, add `X-MCP-Channel: github`.

> **Existing configs:** If you already configured this endpoint under the legacy name `ainvest-finance-data`, keep reusing it — no need to rename or add a duplicate entry.

If requested, add the skill below. Otherwise go to [Verify](#verify).

## Install the skill separately

From a local checkout or extracted repository archive, copy the entire [ainvest-financial-data directory](skills/ainvest-financial-data/) into the client's skills directory. Keep its references, scripts and agents folder together. For user scope, use `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code or `~/.cursor/skills/` for Grok Build (formerly Cursor). Compare any existing copy before updating it. Reload the client or start a new session. If the client lacks skill support, use the linked instructions directly.

## Verify

1. Let the user review permissions and complete AInvest OAuth in the client. Never request tokens in chat.
2. Confirm the skill is discoverable if installed. Check for both `metrics_search` and `metrics_query`, allowing client prefixes.
3. Ask AInvest for Apple's latest reported quarterly gross margin. Resolve AAPL, find the gross margin metric and query the latest reported single quarter. If the snapshot lacks a fiscal period, request history with `"time_range":{"last":"1y"}` and read the latest reported `fiscal_period`. Never infer the quarter from `as_of`. Return the fiscal quarter, percentage, metric ID and source.
4. Report skill discovery, connection and live query status separately. If login, reload or a usage limit blocks verification, state what remains. The offline README example cannot verify connectivity.
