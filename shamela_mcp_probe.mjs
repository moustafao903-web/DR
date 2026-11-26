import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "node",
  args: ["F:\\DR\\shamela-mcp\\dist\\index.js"],
  env: { ...process.env, SHAMELA_INSTALL_ROOT: "F:\\shamela_1" },
  stderr: "pipe",
});

transport.stderr?.on("data", (chunk) => process.stderr.write(chunk));
const client = new Client({ name: "dr-research-probe", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);
const tools = await client.listTools({});
console.log(JSON.stringify(tools.tools.map(t => ({name:t.name, description:t.description, inputSchema:t.inputSchema})), null, 2));

for (const [name, args] of [
  ["shamela_health", {}],
  ["shamela_search_books", {query:"شتيو", limit:50}],
  ["shamela_search_books", {query:"ديوان علي", limit:50}],
  ["shamela_search_books", {query:"نهج البلاغة", limit:50}],
  ["shamela_search_books", {query:"المنتظم", limit:50}],
  ["shamela_search_books", {query:"آداب نافعة", limit:50}],
  ["shamela_search_books", {query:"موارد الظمآن", limit:50}],
]) {
  try {
    const result = await client.callTool({ name, arguments: args });
    console.log(`\nTOOL ${name} ${JSON.stringify(args)}\n${JSON.stringify(result, null, 2)}`);
  } catch (e) {
    console.log(`ERROR ${name} ${String(e)}`);
  }
}

await transport.close();
