# Inventory of Remote MCP Libraries

Date: 29 November 2026

| Server | Endpoint | Transport | Authentication | Nature |
|---|---|---|---|---|
| shamela | https://mcp.shamela.ws | Streamable HTTP | None in the observed test | Existing Shamela MCP endpoint |
| shamela-link | https://shamela.link/mcp | Streamable HTTP/remote MCP | OAuth account authorization required | Separate official Shamela Link service |
| khizanat-almaarif | https://mcp.khizanat-almaarif.com/mcp | Streamable HTTP | None observed | Mixed classical and contemporary corpus |
| aljam3 | https://aljam3.com/mcp | Streamable HTTP | None observed | Multi-library source search |
| qaf | https://api.qaf.ai/mcp | Streamable HTTP | OAuth 2.1 + PKCE/account | Passage search and catalog |
| turath | https://mcp.turath.io/mcp/ | Streamable HTTP | None observed | Heritage books and page retrieval |
| quran-gallery | https://qurangallery.com/mcp/shamela | Streamable HTTP | None observed | Shamela-related corpus interface; not counted as an independent corpus |
| bayan | https://bayan.alwa7i.com/mcp | Streamable HTTP | None observed | Quran, hadith, narrators, and articles |

`shamela-link` and `shamela` are distinct services and retain distinct server names and endpoints. OAuth was not completed for Shamela Link or Qaf because no user authorization session was available; neither is classified as offline.
