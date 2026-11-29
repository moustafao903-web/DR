const fs = require("fs");
const { Client } = require("@modelcontextprotocol/sdk/client/index.js");
const { StreamableHTTPClientTransport } = require("@modelcontextprotocol/sdk/client/streamableHttp.js");

const servers = [
  {
    name: "shamela",
    url: "https://mcp.shamela.ws",
    searchTool: "shamela_find",
    searchArgs: (query) => ({ keywords: [query] }),
    read: (hit) => hit && ({
      tool: "shamela_open",
      args: { book_id: hit.book_id, page_id: hit.page_id }
    })
  },
  {
    name: "shamela-link",
    url: "https://shamela.link/mcp"
  },
  {
    name: "khizanat-almaarif",
    url: "https://mcp.khizanat-almaarif.com/mcp",
    searchTool: "search_text",
    searchArgs: (query) => ({ query, mode: "phrase", limit: 5 }),
    read: (hit) => hit && ({
      tool: "read_pages",
      args: { book_id: hit.book_id, page_id: hit.page_id || hit.page_id_start, count: 1, max_chars: 4000 }
    })
  },
  {
    name: "aljam3",
    url: "https://aljam3.com/mcp",
    searchTool: "search",
    searchArgs: (query) => ({ q: query, per_page: 5, locale: "ar" }),
    read: (hit) => hit && ({
      tool: "get_page",
      args: { file_id: hit.file_id, page_number: hit.page_number, locale: "ar", max_chars: 4000 }
    })
  },
  {
    name: "qaf",
    url: "https://api.qaf.ai/mcp"
  },
  {
    name: "turath",
    url: "https://mcp.turath.io/mcp/",
    searchTool: "search_turath",
    searchArgs: (query) => ({ q: query }),
    read: (hit) => hit && ({
      tool: "get_page",
      args: { book_id: hit.book_id, page_id: hit.meta?.page_id }
    })
  },
  {
    name: "quran-gallery",
    url: "https://qurangallery.com/mcp/shamela",
    searchTool: "search",
    searchArgs: (query) => ({ query }),
    read: (hit) => hit && ({ tool: "fetch", args: { id: hit.id } })
  },
  {
    name: "bayan",
    url: "https://bayan.alwa7i.com/mcp",
    searchTool: "search",
    searchArgs: (query) => ({ q: query }),
    read: (hit) => {
      if (!hit) return null;
      const segments = new URL(hit.api).pathname.split("/").filter(Boolean);
      const book = segments.at(-2);
      return {
        tool: "get_hadith",
        args: { book, number: hit.number, seq: hit.seq }
      };
    }
  }
];

const queries = [
  { text: "الصبر عند المصيبة", evidenceId: null },
  { text: "النفس تبكي على الدنيا وقد علمت", evidenceId: "EVD-0005" }
];

function safeError(error) {
  const message = error?.message || String(error);
  return message.replace(/[A-Za-z0-9+/_=-]{40,}/g, "[redacted]");
}

function contentObject(response) {
  if (response?.structuredContent) return response.structuredContent;
  for (const item of response?.content || []) {
    if (item.type !== "text") continue;
    try {
      return JSON.parse(item.text);
    } catch {
      continue;
    }
  }
  return null;
}

function searchItems(value) {
  if (!value || typeof value !== "object") return [];
  for (const key of ["results", "items", "hadith", "verses", "articles", "pages"]) {
    if (Array.isArray(value[key])) return value[key];
  }
  for (const nested of Object.values(value)) {
    const items = searchItems(nested);
    if (items.length) return items;
  }
  return [];
}

function toolMetadata(tools, name) {
  const tool = tools.find((entry) => entry.name === name);
  return tool ? {
    name: tool.name,
    description: tool.description || null,
    inputSchema: tool.inputSchema || null
  } : null;
}

function finalStatus(result) {
  if (result.authRequired) return "AUTH_REQUIRED";
  if (!result.connected) return "OFFLINE";
  if (result.error) return "TOOL_ERROR";
  if (!result.toolsListed) return "CONNECTED_ONLY";
  const searches = result.searches || [];
  const foundSearch = searches.some((search) => search.resultCount > 0 && !search.error);
  if (!foundSearch) {
    return searches.some((search) => search.resultCount === 0) ? "EMPTY_RESULT" : "CONNECTED_ONLY";
  }
  const successfulRead = (result.sourceReads || []).some((read) => read.success);
  return successfulRead ? "FULLY_VERIFIED" : "SEARCH_VERIFIED";
}

async function auditServer(server) {
  const result = {
    name: server.name,
    endpoint: server.url,
    transport: "Streamable HTTP",
    startedAt: new Date().toISOString(),
    connected: false,
    protocolVersion: null,
    toolsListed: false,
    tools: [],
    searches: [],
    sourceReads: [],
    authRequired: false,
    error: null
  };
  const client = new Client({ name: "DR-remote-mcp-audit", version: "1.1.0" });
  const transport = new StreamableHTTPClientTransport(new URL(server.url));

  try {
    await client.connect(transport);
    result.connected = true;
    result.protocolVersion = transport.protocolVersion || null;

    const list = await client.listTools();
    result.toolsListed = true;
    result.tools = (list.tools || []).map((tool) => ({
      name: tool.name,
      description: tool.description || null,
      inputSchema: tool.inputSchema || null
    }));

    if (!server.searchTool) {
      result.status = finalStatus(result);
      return result;
    }
    if (!toolMetadata(result.tools, server.searchTool)) {
      result.error = `Configured search tool ${server.searchTool} was not returned by tools/list`;
      result.status = "TOOL_ERROR";
      return result;
    }

    for (const query of queries) {
      const started = Date.now();
      const args = server.searchArgs(query.text);
      const search = {
        query: query.text,
        evidenceId: query.evidenceId,
        tool: server.searchTool,
        input: args,
        elapsedMs: null,
        resultCount: null,
        reportedTotal: null,
        error: null,
        response: null
      };
      try {
        const response = await client.callTool({ name: server.searchTool, arguments: args });
        search.response = response;
        if (response.isError) {
          search.error = "Tool response isError=true";
        } else {
          const parsed = contentObject(response);
          const items = searchItems(parsed);
          search.resultCount = items.length;
          if (typeof parsed?.count === "number") search.reportedTotal = parsed.count;
          if (typeof parsed?.total === "number") search.reportedTotal = parsed.total;

          if (query === queries[0] && items.length && typeof server.read === "function") {
            const readSpec = server.read(items[0]);
            if (readSpec?.tool && readSpec.args && Object.values(readSpec.args).every((value) => value !== undefined)) {
              const read = {
                query: query.text,
                searchTool: server.searchTool,
                searchInput: args,
                source: items[0],
                tool: readSpec.tool,
                input: readSpec.args,
                success: false,
                error: null,
                response: null
              };
              try {
                const readResponse = await client.callTool({
                  name: readSpec.tool,
                  arguments: readSpec.args
                });
                read.response = readResponse;
                read.success = !readResponse.isError && Boolean(contentObject(readResponse));
                if (!read.success) read.error = "Source read returned no content or isError=true";
              } catch (error) {
                read.error = safeError(error);
              }
              result.sourceReads.push(read);
            } else {
              result.sourceReads.push({
                query: query.text,
                searchTool: server.searchTool,
                searchInput: args,
                source: items[0],
                success: false,
                error: "Search result did not contain the identifiers required by the discovered read tool"
              });
            }
          }
        }
      } catch (error) {
        search.error = safeError(error);
      }
      search.elapsedMs = Date.now() - started;
      result.searches.push(search);
    }
  } catch (error) {
    result.error = safeError(error);
    result.authRequired = /401|unauthor|authorization|oauth|forbidden/i.test(result.error);
  } finally {
    result.elapsedMs = Date.now() - Date.parse(result.startedAt);
    try {
      await client.close();
    } catch {
      // The transport can already be closed after a failed initialization.
    }
  }

  result.status = finalStatus(result);
  return result;
}

async function main() {
  const started = new Date().toISOString();
  const results = [];
  for (const server of servers) results.push(await auditServer(server));

  const output = {
    started,
    finished: new Date().toISOString(),
    queries,
    note: "Statuses are derived from the recorded handshake, tools/list, search responses, and source-read responses. No local Shamela server or corpus is accessed.",
    results
  };
  const dir = "00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/REMOTE_MCP_LIBRARIES_AUDIT";
  fs.mkdirSync(dir, { recursive: true });
  fs.writeFileSync(`${dir}/REMOTE_MCP_TEST_RESULTS.json`, JSON.stringify(output, null, 2), "utf8");
  console.log(JSON.stringify(results.map((result) => ({
    name: result.name,
    connected: result.connected,
    toolsListed: result.toolsListed,
    toolCount: result.tools.length,
    resultCounts: result.searches.map((search) => search.resultCount),
    sourceRead: result.sourceReads.some((read) => read.success),
    status: result.status,
    error: result.error
  })), null, 2));
}

main().catch((error) => {
  console.error(safeError(error));
  process.exitCode = 1;
});
