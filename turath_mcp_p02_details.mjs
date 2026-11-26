import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";
const transport=new StdioClientTransport({command:"npx",args:["-y","turath-mcp"],stderr:"pipe"});
const client=new Client({name:"dr-turath-p02-details",version:"1.0.0"}, {capabilities:{}});
await client.connect(transport);
for(const [book,page] of [[89,372],[36515,346],[148535,104],[23789,124],[23789,137]]) {
 try{
  const info=await client.callTool({name:"get_book_info",arguments:{id:book}},undefined,{timeout:180000});
  console.log(`\nINFO book=${book}\n${JSON.stringify(info,null,2)}`);
 }catch(e){console.log(`INFO_ERROR ${book} ${e}`)}
 try{
  const pg=await client.callTool({name:"get_page",arguments:{book_id:book,page_number:page}},undefined,{timeout:180000});
  console.log(`\nPAGE book=${book} page=${page}\n${JSON.stringify(pg,null,2)}`);
 }catch(e){console.log(`PAGE_ERROR ${book}/${page} ${e}`)}
}
await transport.close();
