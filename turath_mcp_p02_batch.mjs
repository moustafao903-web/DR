import { Client } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/index.js";
import { StdioClientTransport } from "./shamela-mcp/node_modules/@modelcontextprotocol/sdk/dist/esm/client/stdio.js";
const transport=new StdioClientTransport({command:"npx",args:["-y","turath-mcp"],stderr:"pipe"});
const client=new Client({name:"dr-turath-p02-batch",version:"1.0.0"}, {capabilities:{}});
await client.connect(transport);
const qs=[
"ترجو النجاة ولم تسلك مسالكها",
"لا دار للمرء بعد الموت يسكنها",
"لا خير في حلم إذا لم تكن له بوادر",
"إذا اشتملت على اليأس القلوب",
"فلا تجزع فإن الفتح قريب",
"لا ترجع غير الله في كشف الشدائد",
"لا تخضعن لمخلوق على طمع",
"استغن بالله عن دنيا الملوك",
"تواضع إذا ما نلت في الناس رفعة",
"لا تظلم ولا تستبد",
"أحق الناس بالعفو أقدرهم",
"أفد الغنى بالعدل",
];
for(const q of qs){
 const r=await client.callTool({name:"search",arguments:{query:q,page:1,precision:1}},undefined,{timeout:180000});
 const p=JSON.parse(r.content?.[0]?.text||"{}");
 console.log(`\nQ=${q} count=${p.count}`);
 for(const x of (p.data||[]).slice(0,5)) console.log(JSON.stringify({book_id:x.book_id,meta:x.meta,text:(x.text||x.content||"").slice(0,500)}));
}
await transport.close();
