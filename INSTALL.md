# Install AInvest Financial Data

Use the client's native plugin flow when available. Choose one connection method per client. The skill provides research instructions. Live queries require the remote MCP connection and an AInvest account.

## Before installing

Identify the target client and requested scope. Ask if the target is ambiguous. Check enabled plugins and configured servers for `https://open.ainvest.com/mcp`, including aliases. Reuse an existing connection and add only the missing skill. If the name points elsewhere, resolve the conflict with the user before replacing anything.

## Claude Code

From the repository root, test the plugin for one session with `claude --plugin-dir .`. For a persistent installation from a local checkout, run these commands inside Claude Code from that directory:

```text
/plugin marketplace add .
/plugin install ainvest-financial-data@ainvest
/reload-plugins
```

The plugin includes the root [.mcp.json](.mcp.json) and the skill. Open `/mcp` to authenticate. For MCP alone, merge the [project example](examples/claude-code/.mcp.json) into the target project's `.mcp.json`.

## Codex

The [Codex manifest](.codex-plugin/plugin.json) bundles the skill and MCP configuration for plugin hosts. From the repository root with Codex CLI 0.177.4, install the plugin with:

```sh
codex plugin marketplace add "$PWD"
codex plugin add ainvest-financial-data@ainvest
codex mcp login ainvest-finance-data
```

Check `codex plugin list` and `codex mcp list`, then start a new session. Skip the direct setup below.

Alternatively, for a direct user installation without a marketplace, install the skill as described below and register the server once:

```sh
codex mcp add ainvest-finance-data --url https://open.ainvest.com/mcp
codex mcp login ainvest-finance-data
```

Alternatively, merge the [TOML example](examples/codex/config.toml) into `~/.codex/config.toml` and run the login command. Start a new session to discover the skill.

## Cursor and other clients

For Cursor, merge the [server entry](examples/cursor/mcp.json) into `~/.cursor/mcp.json` or the project's `.cursor/mcp.json`. For other clients, add `ainvest-finance-data` using Streamable HTTP at `https://open.ainvest.com/mcp` with OAuth. Preserve unrelated settings.

## Install the skill separately

Copy the entire [ainvest-financial-data directory](skills/ainvest-financial-data/) into the client's skills directory. Keep its references, scripts and agents folder together. For user scope, use `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code or `~/.cursor/skills/` for Cursor. Compare any existing copy before updating it. If the client lacks skill support, use the linked instructions directly.

## Verify

1. Let the user review permissions and complete AInvest OAuth in the client. Never request tokens in chat.
2. Confirm the skill is discoverable if installed. Check for both `metrics_search` and `metrics_query`, allowing client prefixes.
3. Ask AInvest for Apple's latest reported quarterly gross margin. Resolve AAPL, find the gross margin metric and query the latest reported single quarter. If the snapshot lacks a fiscal period, request history with `"time_range":{"last":"1y"}` and read the latest reported `fiscal_period`. Never infer the quarter from `as_of`. Return the fiscal quarter, percentage, metric ID and source.
4. Report skill discovery, connection and live query status separately. If login, reload or a usage limit blocks verification, state what remains. The offline README example cannot verify connectivity.
