import json

d = json.load(open('00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/_probe_raw.json', encoding='utf-8'))
for k, v in d.items():
    if not v['reachable'] or not v['tools']:
        continue
    print('=' * 80)
    print(f"SERVER: {k} ({v['url']})")
    for t in v['tools']:
        print(f"\n  TOOL: {t['name']}")
        print(f"  DESC: {(t.get('description') or '')[:200]}")
        schema = t.get('inputSchema') or {}
        print(f"  REQUIRED: {schema.get('required', [])}")
        props = schema.get('properties', {})
        for pname, pdef in props.items():
            req = 'REQ' if pname in schema.get('required', []) else 'opt'
            typ = pdef.get('type', '?')
            enum = pdef.get('enum')
            default = pdef.get('default')
            desc = (pdef.get('description') or '')[:80].replace('\n', ' ')
            print(f"    - {pname} [{req}] {typ} default={default} enum={enum} :: {desc}")
