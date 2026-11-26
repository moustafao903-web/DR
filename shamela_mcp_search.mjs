import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "node",
  args: ["F:\\DR\\shamela-mcp\\dist\\index.js"],
  env: { ...process.env, SHAMELA_INSTALL_ROOT: "F:\\shamela_1" },
  stderr: "pipe",
});
transport.stderr?.on("data", (chunk) => process.stderr.write(chunk));
const client = new Client({ name: "dr-text-probe", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);

const queries = [
  "ما الملك إلا لمن يعمل بالقيم",
  "تظلم الضعيف تستبد الغلبة",
  "أحق الناس بالعفو أقدارهم",
  "أولى الناس بالحلم أقواهم",
  "حصان القوة",
  "الرشد هو حصان",
  "ولست بممان لأمر أريده",
];

for (const q of queries) {
  console.log(`\nQUERY ${q}`);
  try {
    const result = await client.callTool(
      { name: "shamela_search_pages", arguments: { query: q, limit: 20 } },
      undefined,
      { timeout: 180000 },
    );
    console.log(JSON.stringify(result, null, 2));
  } catch (e) {
    console.log("ERROR", String(e));
  }
}

await transport.close();
