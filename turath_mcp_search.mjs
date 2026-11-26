import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "npx",
  args: ["-y", "turath-mcp"],
  stderr: "pipe",
});
transport.stderr?.on("data", (chunk) => process.stderr.write(chunk));
const client = new Client({ name: "dr-turath-p02", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);

const queries = [
  "أي يومي من الموت أفر",
  "يوم لا يقدر لا أرهبه",
  "وقيت بنفسي خير من وطئ الحصى",
  "محمد لما خاف أن يمكروا به",
  "رزئنا رسول الله حقا",
];

for (const q of queries) {
  try {
    const result = await client.callTool(
      { name: "search", arguments: { query: q, page: 1, precision: 1 } },
      undefined,
      { timeout: 180000 },
    );
    console.log(`\nTURATH_QUERY ${q}\n${JSON.stringify(result, null, 2)}`);
  } catch (e) {
    console.log(`\nTURATH_ERROR ${q}\n${String(e)}`);
  }
}

await transport.close();
