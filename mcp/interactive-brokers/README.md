# Interactive Brokers

Ask about the positions, balances, P&L, allocations, orders and trades in your Interactive Brokers account, get real-time quotes and historical prices, search contracts, and draft trade instructions.

**Remote server:** `https://api.ibkr.com/v1/api/mcp-public`

## Notes

Girard signs in with OAuth in your browser after you add it: open **Settings → MCP servers** and click **Sign in**, then log in to IBKR and approve the access it asks for. Girard keeps the tokens in the system keychain and refreshes them; the agents never see them, and IBKR never shares your credentials.

Orders the agents draft are staged in your IBKR account for you to review and approve there; they are not sent to the market directly.

To revoke access, open IBKR's **Client Portal → Settings → Manage Third-Party Consents**.

Upstream: <https://www.ibkrguides.com/releasenotes/connector-v1.1.5.htm>
