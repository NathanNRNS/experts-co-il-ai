# Experts.co.il

Experts helps people find local professionals in Israel. Search by service and city, see original Google ratings and review counts, check reported availability, and look up sourced category price ranges. People can open a profile to send a free inquiry on Experts.co.il. Experts receives a referral commission when a hire results from the site. The plugin includes search instructions and connects to the existing public directory.

Try “מצא לי אינסטלטור בחיפה” or “Find an electrician in Tel Aviv and show recent review highlights.”

The hosted MCP endpoint is `https://experts.co.il/mcp` over Streamable HTTP with no authentication. The plugin provides read access to public directory information. Tool inputs are transmitted to Experts.co.il. See the [developer documentation](https://experts.co.il/developers), [privacy policy](https://experts.co.il/privacy), [terms](https://experts.co.il/terms), and [support](https://experts.co.il/contact).

## Installation

In Claude Code, run `claude plugin marketplace add NathanNRNS/experts-co-il-ai` and then `claude plugin install experts-co-il@experts-co-il-marketplace`. The repository also contains the Grok Build and Cursor plugin manifests.

In Gemini CLI, run `gemini extensions install https://github.com/NathanNRNS/experts-co-il-ai`.

In Antigravity CLI, install the local package with `agy plugin install ./plugins/experts-co-il` from the repository root.

In Codex, run `codex plugin marketplace add NathanNRNS/experts-co-il-ai` and then `codex plugin add experts-co-il@experts-co-il-marketplace`.

For other MCP clients, add the same endpoint as a remote HTTP server. The configuration samples cover Cline and OpenClaw. In OpenClaw, merge the MCP server entry into the gateway configuration and place the included skill in the configured skills directory.

- [Install the MCP server in Kiro](https://kiro.dev/launch/mcp/add?name=experts-co-il&config=%7B%22url%22%3A%22https%3A%2F%2Fexperts.co.il%2Fmcp%22%7D)
- [Install the MCP server in VS Code](vscode:mcp/install?%7B%22name%22%3A%22experts-co-il%22%2C%22type%22%3A%22http%22%2C%22url%22%3A%22https%3A%2F%2Fexperts.co.il%2Fmcp%22%7D)
- In Cline CLI, run `cline mcp add experts-co-il https://experts.co.il/mcp --transport http`.

## License

The MIT license covers the installation manifests, configuration samples, and instructions in this repository. The Experts name and logo, the hosted service, its website source, and the directory data remain subject to their respective ownership and terms.

## Discovery and compatibility

The [MCP server card](https://experts.co.il/.well-known/mcp/server-card.json) and the [OpenAPI definition](https://experts.co.il/openapi.json) describe the public directory. The [A2A agent card](https://experts.co.il/.well-known/agent-card.json) identifies the JSON-RPC endpoint. With one service and an optional locality in Hebrew, the agent can return up to three profile links and a comparison page. A nationwide result does not confirm coverage in a requested town. Reported availability can change. Contact is initiated by the user on the profile.

The plugin bundle follows its own version sequence. The server manifest tracks the hosted MCP API. A2A advertises its application and protocol versions separately.

Run `python3 -B compatibility.py` with Python 3.10 or later to check the public version declarations and search policy. The checker reads official upstream release metadata on GitHub and returns test suggestions. It does not install remote code or look up professionals.
