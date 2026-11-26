import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command: "npx", args: ["-y", "turath-mcp"], stderr: "pipe",
});
const client = new Client({ name: "dr-turath-p02-compact", version: "1.0.0" }, { capabilities: {} });
await client.connect(transport);
const queries = [
  "أي يومي من الموت أفر",
  "يوم لا يقدر لا أرهبه",
  "وقيت بنفسي خير من وطئ الحصى",
  "محمد لما خاف أن يمكروا به",
  "رزئنا رسول الله حقا",
];
for (const q of queries) {
  const r = await client.callTool({ name:"search", arguments:{query:q,page:1,precision:1}}, undefined, {timeout:180000});
  const txt = r.content?.[0]?.text || "";
  const parsed = JSON.parse(txt);
  console.log(`\nQ=${q} count=${parsed.count}`);
  for (const item of (parsed.data||[]).slice(0,20)) {
    console.log(JSON.stringify({
      book_id:item.book_id, cat_id:item.cat_id, author_id:item.author_id,
      meta:item.meta, text:item.text || item.content || item.highlight || ""
    }));
  }
}
await transport.close();
