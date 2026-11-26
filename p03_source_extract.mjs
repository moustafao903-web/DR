import { Client as ShamelaClient } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport as ShamelaTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";
import { Client as TurathClient } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport as TurathTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";

const shT = new ShamelaTransport({command:"node",args:["F:\\DR\\shamela-mcp\\dist\\index.js"],env:{...process.env,SHAMELA_INSTALL_ROOT:"F:\\shamela_1"},stderr:"pipe"});
const sh = new ShamelaClient({name:"p03-shamela",version:"1.0.0"}, {capabilities:{}});
await sh.connect(shT);

for (const [book_id,page_id] of [[23789,1935],[23789,1948],[148535,85],[9307,98],[9297,98],[754,330]]) {
  try {
    const r=await sh.callTool({name:"shamela_get_page",arguments:{book_id,page_id,keep_html:false}},undefined,{timeout:180000});
    console.log(`\nSH_PAGE ${book_id}/${page_id}\n${JSON.stringify(r,null,2)}`);
  } catch(e) { console.log(`SH_ERROR ${book_id}/${page_id} ${String(e)}`); }
}
await shT.close();

const tuT = new TurathTransport({command:"npx",args:["-y","turath-mcp"],stderr:"pipe"});
const tu = new TurathClient({name:"p03-turath",version:"1.0.0"}, {capabilities:{}});
await tu.connect(tuT);

for (const [book_id,page] of [[89,372],[36515,346],[89,373],[36515,347],[148535,104],[23789,124],[23789,137],[9307,81],[12930,47]]) {
  try {
    const r=await tu.callTool({name:"get_page",arguments:{book_id,page_number:page}},undefined,{timeout:180000});
    console.log(`\nTU_PAGE ${book_id}/${page}\n${JSON.stringify(r,null,2)}`);
  } catch(e) { console.log(`TU_ERROR ${book_id}/${page} ${String(e)}`); }
}
await tuT.close();
