# Remote MCP Test Report

Date: 29 November 2026

The latest evidence run was 10:01:41–10:01:51 UTC. The audit used real MCP initialization, `tools/list`, two Arabic queries, and a source-read call using an identifier returned by the first query. Statuses below are computed by the audit runner from the call results. It did not use or inspect the local Shamela installation.

The `shamela` endpoint (`https://mcp.shamela.ws`) is distinct from the requested `shamela-link` endpoint (`https://shamela.link/mcp`). Both are listed separately in the config and tested independently.

## Final matrix

| Library | Connected | Tools Listed | Arabic Search | Source Read | Final Status |
|---|---:|---:|---:|---:|---|
| Shamela (`mcp.shamela.ws`) | Yes | 4 | 20 + 20 results | Yes | FULLY_VERIFIED |
| Shamela Link (`shamela.link/mcp`) | No | No | No | No | AUTH_REQUIRED |
| Khizanat Al-Maarif | Yes | 73 | 5 + 5 returned (94 + 16 reported total) | Yes | FULLY_VERIFIED |
| Aljam3 | Yes | 7 | 5 + 5 returned | Yes | FULLY_VERIFIED |
| Qaf | No | No | No | No | AUTH_REQUIRED |
| Turath | Yes | 5 | 20 + 20 returned (64,188 + 11,643 reported total) | Yes | FULLY_VERIFIED |
| Quran Gallery | Yes | 15 | 10 + 10 returned | Yes | FULLY_VERIFIED |
| Bayan | Yes | 6 | 6 for patience; 0 for poetry query | Yes | FULLY_VERIFIED |

## Arabic queries

1. `الصبر عند المصيبة`
2. `النفس تبكي على الدنيا وقد علمت` — extracted from actual record `EVD-0005` in `G4_001_01_POETRY_EVIDENCE_MASTER.xlsx`.

## Main findings

- `shamela-link`: handshake reached the server but returned `missing authorization header`; OAuth remains required.
- `qaf`: handshake returned `Authorization required`; no account or OAuth session was available.
- Aljam3 returned five results per query (test deliberately below its documented maximum 20, and both queries are below 500 characters); `get_page` read a page from the first query's results.
- Turath returned result sets with 64,188 and 11,643 reported matches; `get_page` read a page from the first query's results.
- Quran Gallery returned ten results per query; `fetch` read an identifier from the first query's results. The returned passage matched in a footnote.
- Bayan returned six hadith results for the patience query and zero results for the poetry query; `get_hadith` read hadith 615 from the first query's results. This service is supplementary, not an independent heritage-book library.
- Khizanat returned five displayed results per query (reported totals 94 and 16); `read_pages` read a source identifier from the patience query's results.
- Shamela returned 20 results per query; `shamela_open` read a source identifier from the patience query's results.

## Read samples

- Aljam3: `شرح الصدور ببيان بدع الجنائز والقبور - الحمادي`, book 26250, file 54502, page 314.
- Turath: `سنن أبي داود - ط دهلي مع عون المعبود`, book 654, page 4274, volume 3, printed page 161.
- Quran Gallery: `البداية والنهاية - ط دار ابن كثير`, book/page `30097:4636`, printed 10/123; the search hit was marked as a footnote match.
- Bayan: `سبيل الرشاد، هدي محمد ﷺ`, hadith 615, chapter on patience at calamity.
- Khizanat: `سنن أبي داود - ط دهلي مع عون المعبود`, book 654, page ID 4274, ج3/ص161.
- Shamela: `الاستقامة`, Ibn Taymiyyah, book/page 6820/738, ج2/ص273.

Full tool schemas, inputs, outputs, read responses, and calculated statuses are in `REMOTE_MCP_TEST_RESULTS.json`.
