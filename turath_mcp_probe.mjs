import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "npx",
  args: ["-y", "turath-mcp"],
  stderr: "pipe",
});
transport.stderr?.on("data", (chunk) => process.stderr.write(chunk));
const client = new Client({ name: "dr-turath-probe", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);
const tools = await client.listTools({});
console.log(JSON.stringify(tools, null, 2));
await transport.close();
