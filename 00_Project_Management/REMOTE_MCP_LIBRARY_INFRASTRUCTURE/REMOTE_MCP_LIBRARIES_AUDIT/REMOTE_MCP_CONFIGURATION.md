# MCP Configuration

The active client configuration is `.agents/mcp_config.json`. It uses the existing repository format `serverUrl` for remote MCP endpoints.

The configuration now lists:

- `shamela`
- `shamela-link`
- `khizanat-almaarif`
- `aljam3`
- `qaf`
- `turath`
- `quran-gallery`
- `bayan`

A prior copy was saved before the change at `/tmp/mcp_config.backup.json`. No credentials or tokens are stored in Git or in the reports.

Re-test with:

```bash
node 99_SYSTEM_TOOLS/remote_mcp_audit.js
```

OAuth-backed servers `shamela-link` and `qaf` require an authenticated MCP client session. Current direct attempts returned `missing authorization header` and `Authorization required`, respectively, and are classified `AUTH_REQUIRED`. The repository configuration provides the official endpoints but cannot complete user consent or store user tokens. Finish the sign-in/consent flow in a client that supports Remote MCP OAuth, then rerun the audit.

The existing `shamela` endpoint (`https://mcp.shamela.ws`) is preserved unchanged and is not an alias for `shamela-link` (`https://shamela.link/mcp`).
