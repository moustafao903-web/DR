import { Client } from "/workspaces/DR/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StreamableHTTPClientTransport } from "/workspaces/DR/node_modules/@modelcontextprotocol/sdk/dist/esm/client/streamableHttp.js";
import { writeFileSync } from "fs";

const WITNESSES = [
  { id: "EVD-0089", text: "مَا الْمُلْكُ إِلَّا لِمَنْ يَعْمَلُ بِالْقِيَمِ", book: "ديوان الإمام علي", note: "شاهد شعري منسوب للإمام علي" },
  { id: "EVD-0091", text: "لا تَظْلِمَنَّ الضعيفَ وَلا تَسْتَبِدَّ", book: "ديوان الإمام علي", note: "شاهد شعري منسوب للإمام علي" },
  { id: "EVD-0092", text: "أَحَقُّ النَّاسِ بِالعَفْوِ أَقْدَرُهُمْ", book: "ديوان الإمام علي", note: "مشكلة في النسبة" },
];

const SERVERS = [
  { name: "shamela", url: "https://mcp.shamela.ws", auth: "none", source: "Shamela-based" },
  { name: "khizanat-almaarif", url: "https://mcp.khizanat-almaarif.com/mcp", auth: "none", source: "Mixed (Shamela + Dorar + indexes)" },
  { name: "quran-gallery", url: "https://qurangallery.com/mcp/shamela", auth: "none", source: "Shamela-based (Quran Gallery edition)" },
  { name: "shamela-link", url: "https://shamela.link/mcp", auth: "oauth", source: "Unknown (OAuth required)" },
  { name: "makteb", url: "https://api.makteb.org/mcp", auth: "unknown", source: "Unknown (Cloudflare blocked)" },
  { name: "shamela-cloudflare", url: "https://shamela-mcp.themuhammadpersonal.workers.dev/mcp", auth: "none", source: "Shamela-based (unofficial workers mirror)" },
];

const RESULTS = {};

function sleep(ms) { return new Promise((r) => setTimeout(r, ms)); }

function cleanResult(res) {
  if (!res) return null;
  const textParts = [];
  let isError = false;
  let structured = null;
  if (res.content) {
    for (const c of res.content) {
      if (c.type === "text") textParts.push(c.text);
      if (c.type === "image") textParts.push(`[IMAGE: ${c.mimeType || "?"}]`);
    }
  }
  if (res.structuredContent !== undefined) structured = res.structuredContent;
  if (res.isError === true) isError = true;
  else if (structured && structured.isError === true) isError = true;
  else if (typeof structured === "string" && structured.includes('"ok":false')) isError = true;
  const text = textParts.join("\n");
  return { isError, text: text.slice(0, 4000), structured, textLen: text.length };
}

async function testShamela(client, result, w) {
  try {
    const res = await client.callTool({ name: "shamela_find", arguments: { keywords: [w.text], difficulty: "easy" } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "shamela_find", ...c });
    if (!c.isError && c.textLen > 0) {
      const m = c.text.match(/book_id[^\d]*(\d+)[^\d]*page_id[^\d]*(\d+)/i);
      if (m) {
        const res2 = await client.callTool({ name: "shamela_open", arguments: { book_id: Number(m[1]), page_id: Number(m[2]) } });
        const c2 = cleanResult(res2);
        result.witnessTests.push({ witness: w.id, phase: "read", tool: "shamela_open", ...c2 });
      }
    }
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "shamela_find", ok: false, error: String(e) });
  }
}

async function testKhizana(client, result, w) {
  try {
    const res = await client.callTool({ name: "search_text", arguments: { query: w.text, mode: "phrase", limit: 10 } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "search_text", ...c });
    if (!c.isError && c.textLen > 0) {
      const m = c.text.match(/book_id[^\d]*(\d+)[^\d]*page_id[^\d]*(\d+)/i) || c.text.match(/page_rid[^\d]*(\d+)/i);
      if (m) {
        const args = m[1] && m[2] ? { book_id: Number(m[1]), page_id: Number(m[2]) } : { page_rid: Number(m[1]) };
        const res2 = await client.callTool({ name: "read_pages", arguments: { ...args, count: 1, max_chars: 6000 } });
        const c2 = cleanResult(res2);
        result.witnessTests.push({ witness: w.id, phase: "read", tool: "read_pages", ...c2 });
      }
    }
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "search_text", ok: false, error: String(e) });
  }
  try {
    const res = await client.callTool({ name: "verify_quotes", arguments: { quote: w.text } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "verify", tool: "verify_quotes", ...c });
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "verify", tool: "verify_quotes", ok: false, error: String(e) });
  }
  try {
    const res = await client.callTool({ name: "poetry_search", arguments: { query: w.text, limit: 10 } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "poetry", tool: "poetry_search", ...c });
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "poetry", tool: "poetry_search", ok: false, error: String(e) });
  }
}

async function testQuranGallery(client, result, w) {
  try {
    const res = await client.callTool({ name: "shamela_verify_quote", arguments: { quote: w.text, limit: 5 } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "verify", tool: "shamela_verify_quote", ...c });
    if (!c.isError && c.textLen > 0) {
      const m = c.text.match(/bookId[^\d]*(\d+)[^\d]*pageId[^\d]*(\d+)/i) || c.text.match(/(\d+):(\d+)/);
      if (m) {
        const res2 = await client.callTool({ name: "fetch", arguments: { id: `${m[1]}:${m[2]}` } });
        const c2 = cleanResult(res2);
        result.witnessTests.push({ witness: w.id, phase: "read", tool: "fetch", ...c2 });
      }
    }
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "verify", tool: "shamela_verify_quote", ok: false, error: String(e) });
  }
  try {
    const res = await client.callTool({ name: "search", arguments: { query: w.text } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "search", ...c });
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "search", ok: false, error: String(e) });
  }
}

async function testCloudflare(client, result, w) {
  try {
    const res = await client.callTool({ name: "search_library", arguments: { query: w.text, match_mode: "exact_phrase", limit: 10 } });
    const c = cleanResult(res);
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "search_library", ...c });
    if (!c.isError && c.textLen > 0) {
      const m = c.text.match(/book_id[^\d]*(\d+)[^\d]*page_number[^\d]*(\d+)/i) || c.text.match(/book_id[^\d]*(\d+)[^\d]*page[^\d]*(\d+)/i);
      if (m) {
        const res2 = await client.callTool({ name: "get_book_page", arguments: { book_id: m[1], page_number: m[2] } });
        const c2 = cleanResult(res2);
        result.witnessTests.push({ witness: w.id, phase: "read", tool: "get_book_page", ...c2 });
      }
    }
  } catch (e) {
    result.witnessTests.push({ witness: w.id, phase: "search", tool: "search_library", ok: false, error: String(e) });
  }
}

async function testServer(server) {
  const result = {
    name: server.name, url: server.url, auth: server.auth, source: server.source,
    reachable: false, mcpError: null, tools: [], toolCount: 0,
    layer1_connect: false, layer2_tools: false,
    layer3_search: false, layer4_read: false,
    witnessTests: [], timestamp: new Date().toISOString(),
  };
  console.log(`\n===== ${server.name} =====`);
  let transport, client;
  try {
    transport = new StreamableHTTPClientTransport(server.url, {
      requestInit: { signal: AbortSignal.timeout(40000) },
    });
    client = new Client({ name: "dr-deep-test", version: "1.0.0" }, { capabilities: {} });
    await client.connect(transport);
    result.reachable = true; result.layer1_connect = true;
    console.log("  [CONNECT] OK");

    const toolsResp = await client.listTools({});
    const tools = toolsResp.tools || [];
    result.toolCount = tools.length; result.layer2_tools = true;
    for (const t of tools) {
      result.tools.push({ name: t.name, description: t.description || "", required: t.inputSchema?.required || [], properties: Object.keys(t.inputSchema?.properties || {}) });
    }
    console.log(`  [TOOLS] ${tools.length}: ${tools.map((t) => t.name).join(", ")}`);

    const toolNames = tools.map((t) => t.name);
    for (const w of WITNESSES) {
      if (server.name === "shamela") await testShamela(client, result, w);
      else if (server.name === "khizanat-almaarif") await testKhizana(client, result, w);
      else if (server.name === "quran-gallery") await testQuranGallery(client, result, w);
      else if (server.name === "shamela-cloudflare") await testCloudflare(client, result, w);
      await sleep(700);
    }
    result.layer3_search = result.witnessTests.some((t) => t.phase === "search" && !t.isError && t.textLen > 0);
    result.layer4_read = result.witnessTests.some((t) => t.phase === "read" && !t.isError && t.textLen > 0);

    await client.close();
  } catch (e) {
    result.mcpError = String(e);
    console.log(`  [MCP ERROR] ${String(e).slice(0, 300)}`);
    try { if (client) await client.close(); } catch (_) {}
  }
  RESULTS[server.name] = result;
  writeFileSync("/workspaces/DR/00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/_deep_raw.json", JSON.stringify(RESULTS, null, 2), "utf8");
}

async function main() {
  for (const s of SERVERS) {
    await testServer(s);
    await sleep(800);
  }
  console.log("\n========== FINAL SUMMARY ==========");
  for (const [name, r] of Object.entries(RESULTS)) {
    const okSearch = r.witnessTests.filter((t) => t.phase === "search" && !t.isError && t.textLen > 0).length;
    const okRead = r.witnessTests.filter((t) => t.phase === "read" && !t.isError && t.textLen > 0).length;
    console.log(`${name}: reachable=${r.reachable} tools=${r.toolCount} searchOK=${okSearch} readOK=${okRead} err=${r.mcpError || "-"}`);
  }
  writeFileSync("/workspaces/DR/00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/_deep_raw.json", JSON.stringify(RESULTS, null, 2), "utf8");
  console.log("Saved _deep_raw.json");
}

main().catch((e) => { console.error("FATAL", e); process.exit(1); });
