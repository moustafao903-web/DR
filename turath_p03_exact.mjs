import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";
const t=new StdioClientTransport({command:"npx",args:["-y","turath-mcp"],stderr:"pipe"});
const c=new Client({name:"p03-exact",version:"1.0.0"}, {capabilities:{}});
await c.connect(t);
for (const [q,book] of [
 ["أمن بعد تكفين النبي ودفنه",89],
 ["رزئنا رسول الله حقا",89],
 ["إذا اشتملت على اليأس القلوب",9307],
 ["لا دار للمرء بعد الموت يسكنها",12930],
 ["لا دار للمرء بعد الموت يسكنها",9307],
]) {
 const r=await c.callTool({name:"search",arguments:{query:q,book:book,page:1,precision:1}},undefined,{timeout:180000});
 const p=JSON.parse(r.content?.[0]?.text||"{}");
 console.log(`\nQ=${q} BOOK=${book} COUNT=${p.count}`);
 for(const x of (p.data||[]).slice(0,20)) console.log(JSON.stringify({book_id:x.book_id,meta:x.meta,text:x.text||x.content||""}));
}
await t.close();
