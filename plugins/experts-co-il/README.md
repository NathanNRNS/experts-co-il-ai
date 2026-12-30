# Experts.co.il

Experts helps people find local professionals in Israel. Search by service and city, see original Google ratings and review counts, check reported availability, and look up sourced category price ranges. People can open a profile to send a free inquiry on Experts.co.il. Experts receives a referral commission when a hire results from the site. The plugin includes search instructions and connects to the existing public directory.

To install in Claude Code, run `/plugin install experts-co-il --marketplace NathanNRNS/experts-co-il-ai`.

## Example prompts

- “מצא לי אינסטלטור בחיפה”
- “Find an electrician in Tel Aviv and show recent review highlights.”
- “כמה עולה ביקור חשמלאי?”

The hosted MCP endpoint is `https://experts.co.il/mcp` over Streamable HTTP with no authentication. The plugin provides read access to public directory information. Tool inputs are transmitted to Experts.co.il. See the [developer documentation](https://experts.co.il/developers), [privacy policy](https://experts.co.il/privacy), [terms](https://experts.co.il/terms), and [support](https://experts.co.il/contact).

## Discovery and compatibility

The [MCP server card](https://experts.co.il/.well-known/mcp/server-card.json) and the [OpenAPI definition](https://experts.co.il/openapi.json) describe the public directory. The [A2A agent card](https://experts.co.il/.well-known/agent-card.json) identifies the JSON-RPC endpoint. With one service and an optional locality in Hebrew, the agent can return up to three profile links and a comparison page. A nationwide result does not confirm coverage in a requested town. Reported availability can change. Contact is initiated by the user on the profile.

The plugin bundle follows its own version sequence. The server manifest tracks the hosted MCP API. A2A advertises its application and protocol versions separately.
