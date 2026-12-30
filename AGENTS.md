# AInvest Financial Data

This repository distributes a research skill and a read-only remote MCP connection. No local server or build is required.

## Choose the task

| User request | Action |
| --- | --- |
| Install AInvest | Follow [INSTALL.md](INSTALL.md). Check the target client, scope, existing connections and skills first. |
| Add the skill to an existing connection | [Install only the skill](INSTALL.md#install-the-skill-separately). Reuse the server even if its name differs. |
| Test or diagnose an installation | Follow [Verify](INSTALL.md#verify). Report skill discovery, tool availability and the live query separately. |
| Research financial data | Follow [SKILL.md](skills/ainvest-financial-data/SKILL.md). Load only relevant references. If the connection is missing, explain what is unavailable and offer setup. |
| Review or edit this repository | Keep client settings unchanged. Check the affected files as described below. |

Only change client settings for an explicit setup request. Preserve unrelated configuration. Let the user complete OAuth in the client. Never request credentials in chat or record tokens or callback URLs.

## Maintain the package

- Keep the plugin, skill, and default MCP server key unified as `ainvest-financial-data`, and the marketplace name as `ainvest`. Existing client configs using the legacy alias `ainvest-finance-data` should still be reused rather than duplicated.
- Keep installation decisions and verification steps in INSTALL.md. Check README quick-start commands against it.
- When changing the endpoint, check .mcp.json, all three client examples, documentation and encoded install links.
- Check local links and configuration syntax. For packaging changes, test discovery in an isolated client. An offline example cannot verify live access.
- Keep the `X-MCP-Channel: github` header on GitHub install configs (.mcp.json, examples, README and INSTALL instructions, encoded install links) and append `utm_source=financial-mcp` to every AInvest page link in the README and skill.
- Use **Grok Build** (formerly Cursor) in user-facing text. Keep `.cursor` config paths, `cursor://` deeplinks and `cursor.com` links unchanged.
