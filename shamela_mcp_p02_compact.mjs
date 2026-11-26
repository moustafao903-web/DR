import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const transport = new StdioClientTransport({
  command:"node", args:["F:\\DR\\shamela-mcp\\dist\\index.js"],
  env:{...process.env,SHAMELA_INSTALL_ROOT:"F:\\shamela_1"}, stderr:"pipe",
});
const client = new Client({name:"dr-p02-shamela-compact",version:"1.0.0"}, {capabilities:{}});
await client.connect(transport);
const queries = [
 "وقيت بنفسي خير من وطئ الحصى",
 "محمد لما خاف أن يمكروا به",
 "رزئنا رسول الله حقا",
 "أي يومي من الموت أفر",
 "يوم لا يقدر لا أرهبه",
];
for (const q of queries) {
 const r = await client.callTool({name:"shamela_search_phrase",arguments:{query:q,mode:"near",distance:12,limit:30}},undefined,{timeout:180000});
 const data = r.structuredContent || {};
 console.log(`\nQ=${q} hits=${data.total_hits}`);
 for (const x of data.results||[]) {
   console.log(JSON.stringify({book_id:x.book_id,book_name:x.book_name,author_name:x.author_name,book_date:x.book_date,page_id:x.page_id,printed_page:x.printed_page,snippet:x.snippet_body}));
 }
}
await transport.close();
