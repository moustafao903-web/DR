import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "node",
  args: ["F:\\DR\\shamela-mcp\\dist\\index.js"],
  env: { ...process.env, SHAMELA_INSTALL_ROOT: "F:\\shamela_1" },
  stderr: "pipe",
});
const client = new Client({ name: "dr-targeted-search", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);

const queries = [
  "أولى الناس بالعفو",
  "أقدارهم على العقوبة",
  "أحق الناس بالعفو",
  "أولى الناس بالحلم",
  "الغلبة بغير حكم",
  "تظلم الضعيف",
  "لا تستبد",
  "الملك إلا",
  "يتقي الله في مجده",
  "فلا تحسبن القدرة",
  "الرشد حصان القوة",
  "ولست بممان",
  "متصرفا للهدى",
];

for (const q of queries) {
  const result = await client.callTool(
    { name: "shamela_search_phrase", arguments: { query: q, limit: 30 } },
    undefined,
    { timeout: 180000 },
  );
  console.log(`\nQUERY_PHRASE ${q}\n${JSON.stringify(result, null, 2)}`);
}

await transport.close();
