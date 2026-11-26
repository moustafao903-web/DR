import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command:"npx", args:["-y","turath-mcp"], stderr:"pipe",
});
const client = new Client({name:"dr-turath-elegy",version:"1.0.0"}, {capabilities:{}});
await client.connect(transport);
for (const q of [
 "أمن بعد تكفين النبي ودفنه",
 "رزئنا رسول الله حقا",
 "أمين بعد تكفين",
]) {
 const r=await client.callTool({name:"search",arguments:{query:q,page:1,precision:1}},undefined,{timeout:180000});
 const parsed=JSON.parse(r.content?.[0]?.text||"{}");
 console.log(`\nQ=${q} count=${parsed.count}`);
 for (const item of (parsed.data||[]).slice(0,12)) {
  console.log(JSON.stringify({book_id:item.book_id,author_id:item.author_id,meta:item.meta,text:item.text||item.content||""}));
 }
}
await transport.close();
