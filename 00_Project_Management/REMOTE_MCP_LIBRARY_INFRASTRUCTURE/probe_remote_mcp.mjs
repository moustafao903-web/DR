import { Client } from "/workspaces/DR/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StreamableHTTPClientTransport } from "/workspaces/DR/node_modules/@modelcontextprotocol/sdk/dist/esm/client/streamableHttp.js";
import { writeFileSync } from "fs";

const SERVERS = [
  { name: "shamela", url: "https://mcp.shamela.ws", auth: "none" },
  { name: "khizanat-almaarif", url: "https://mcp.khizanat-almaarif.com/mcp", auth: "none" },
  { name: "quran-gallery", url: "https://qurangallery.com/mcp/shamela", auth: "none" },
  { name: "shamela-link", url: "https://shamela.link/mcp", auth: "oauth" },
  { name: "makteb", url: "https://api.makteb.org/mcp", auth: "unknown" },
  { name: "shamela-cloudflare", url: "https://shamela-mcp.themuhammadpersonal.workers.dev/mcp", auth: "none" },
];

const RESULTS = {};

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

async function testServer(server) {
  const result = {
    name: server.name,
    url: server.url,
    auth: server.auth,
    reachable: false,
    httpStatus: null,
    mcpError: null,
    tools: [],
    toolCount: 0,
    searchTests: [],
    readTests: [],
    timestamp: new Date().toISOString(),
  };

  console.log(`\n===== Testing ${server.name} (${server.url}) =====`);

  let transport;
  let client;
  try {
    transport = new StreamableHTTPClientTransport(server.url, {
      requestInit: { signal: AbortSignal.timeout(30000) },
    });
    client = new Client({ name: "dr-remote-mcp-probe", version: "1.0.0" }, { capabilities: {} });
    await client.connect(transport);
    result.reachable = true;
    console.log(`  [CONNECT] OK`);

    // Layer 2: tools/list
    const toolsResp = await client.listTools({});
    const tools = toolsResp.tools || [];
    result.toolCount = tools.length;
    for (const t of tools) {
      result.tools.push({
        name: t.name,
        description: t.description || "",
        inputSchema: t.inputSchema || {},
        required: t.inputSchema?.required || [],
        properties: t.inputSchema?.properties || {},
      });
    }
    console.log(`  [TOOLS] ${tools.length} tools: ${tools.map((t) => t.name).join(", ")}`);

    // Identify likely search/read tools
    const searchToolNames = tools
      .filter((t) => /search|find|query|look/i.test(t.name))
      .map((t) => t.name);
    const pageToolNames = tools
      .filter((t) => /page|read|open|get|content|text|fetch/i.test(t.name))
      .map((t) => t.name);
    const docToolNames = tools
      .filter((t) => /citat|verif|doc|source|ref/i.test(t.name))
      .map((t) => t.name);

    console.log(`  [SEARCH TOOLS] ${searchToolNames.join(", ")}`);
    console.log(`  [READ TOOLS] ${pageToolNames.join(", ")}`);
    console.log(`  [DOC TOOLS] ${docToolNames.join(", ")}`);

    // Layer 3: search tests — try generic Arabic queries
    const searchQueries = [
      "الإمام علي",
      "نحو",
    ];

    for (const toolName of searchToolNames.slice(0, 3)) {
      for (const q of searchQueries.slice(0, 2)) {
        try {
          const res = await client.callTool({
            name: toolName,
            arguments: { query: q, limit: 5 },
          });
          result.searchTests.push({
            tool: toolName,
            query: q,
            ok: true,
            result: JSON.stringify(res).slice(0, 2000),
          });
          console.log(`  [SEARCH] ${toolName}("${q}") -> OK`);
        } catch (e) {
          result.searchTests.push({
            tool: toolName,
            query: q,
            ok: false,
            error: String(e),
          });
          console.log(`  [SEARCH] ${toolName}("${q}") -> ERROR: ${String(e).slice(0, 200)}`);
        }
        await sleep(500);
      }
    }

    // Layer 4: read test — try to open a page/content if a read tool exists
    for (const toolName of pageToolNames.slice(0, 2)) {
      try {
        const res = await client.callTool({
          name: toolName,
          arguments: { page: 1, limit: 5 },
        });
        result.readTests.push({
          tool: toolName,
          args: { page: 1 },
          ok: true,
          result: JSON.stringify(res).slice(0, 2000),
        });
        console.log(`  [READ] ${toolName}(page:1) -> OK`);
      } catch (e) {
        result.readTests.push({
          tool: toolName,
          args: { page: 1 },
          ok: false,
          error: String(e),
        });
        console.log(`  [READ] ${toolName}(page:1) -> ERROR: ${String(e).slice(0, 200)}`);
      }
      await sleep(500);
    }

    await client.close();
  } catch (e) {
    result.mcpError = String(e);
    console.log(`  [MCP ERROR] ${String(e).slice(0, 500)}`);
    try {
      if (client) await client.close();
    } catch (_) {}
  }

  RESULTS[server.name] = result;
  writeFileSync(
    "/workspaces/DR/00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/_probe_raw.json",
    JSON.stringify(RESULTS, null, 2),
    "utf8"
  );
}

async function main() {
  for (const s of SERVERS) {
    await testServer(s);
    await sleep(1000);
  }
  console.log("\n===== SUMMARY =====");
  for (const [name, r] of Object.entries(RESULTS)) {
    console.log(
      `${name}: reachable=${r.reachable}, tools=${r.toolCount}, searches_ok=${r.searchTests.filter((t) => t.ok).length}, reads_ok=${r.readTests.filter((t) => t.ok).length}, error=${r.mcpError || "-"}`,
    );
  }
  writeFileSync(
    "/workspaces/DR/00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/_probe_raw.json",
    JSON.stringify(RESULTS, null, 2),
    "utf8",
  );
  console.log("\nRaw results saved to _probe_raw.json");
}

main().catch((e) => {
  console.error("FATAL", e);
  process.exit(1);
});
