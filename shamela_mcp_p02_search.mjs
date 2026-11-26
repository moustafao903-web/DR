import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "node",
  args: ["F:\\DR\\shamela-mcp\\dist\\index.js"],
  env: { ...process.env, SHAMELA_INSTALL_ROOT: "F:\\shamela_1" },
  stderr: "pipe",
});
const client = new Client({ name: "dr-p02-corpus", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);

const queries = [
  "وقيت بنفسي خير من وطئ الحصى",
  "محمد لما خاف أن يمكروا به",
  "بيت أريتكه لا تحل",
  "أمين بعد تكفين النبي ودفنه",
  "رزئنا رسول الله حقا فلن",
  "أي يومي من الموت أفر",
  "يوم لا يقدر لا أرهبه",
  "تروح لنا الدنيا وتغدو بفجر",
  "فما الموت إلا رحلة لمحلة",
];

for (const q of queries) {
  const result = await client.callTool(
    { name: "shamela_search_phrase", arguments: { query: q, mode: "near", distance: 12, limit: 50 } },
    undefined,
    { timeout: 180000 },
  );
  console.log(`\nP02_QUERY ${q}\n${JSON.stringify(result, null, 2)}`);
}

await transport.close();
