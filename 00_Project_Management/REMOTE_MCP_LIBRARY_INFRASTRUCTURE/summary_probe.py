import json

d = json.load(open('00_Project_Management/REMOTE_MCP_LIBRARY_INFRASTRUCTURE/_probe_raw.json', encoding='utf-8'))
for k, v in d.items():
    print('=' * 70)
    print(k, '| reachable:', v['reachable'], '| tools:', v['toolCount'], '| error:', v['mcpError'])
    for t in v['tools']:
        print('   -', t['name'])
    print('   searches_ok:', sum(1 for s in v['searchTests'] if s['ok']), 'of', len(v['searchTests']))
    print('   reads_ok:', sum(1 for s in v['readTests'] if s['ok']), 'of', len(v['readTests']))
    for s in v['searchTests']:
        if not s['ok'] or 'error' in s:
            print('      SEARCH-ERR', s['tool'], s['query'], str(s.get('error', ''))[:120])
    for r in v['readTests']:
        if not r['ok'] or 'error' in r:
            print('      READ-ERR', r['tool'], str(r.get('error', ''))[:120])
