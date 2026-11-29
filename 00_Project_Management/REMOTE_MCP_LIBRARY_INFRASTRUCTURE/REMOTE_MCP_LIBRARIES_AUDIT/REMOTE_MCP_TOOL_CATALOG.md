# Remote MCP Tool Catalog

Counts below are from the current `tools/list` responses.

| Server | Tool count | Search/read tools discovered |
|---|---:|---|
| Shamela | 4 | `shamela_find`, `shamela_find_scoped`, `shamela_open`, `shamela_open_many` |
| Shamela Link | 0 | Not disclosed before OAuth |
| Khizanat Al-Maarif | 73 | Includes `search_text`, `read_pages`, `page_image`, `poetry_search`, `search_hadith`, `find_books`, `book_info` |
| Aljam3 | 7 | `search`, `get_book`, `get_page`, `list_books`, `list_authors`, `list_categories`, `list_libraries` |
| Qaf | 0 | Not disclosed before OAuth; published tools are `search`, `fetch`, `lookup_catalog` |
| Turath | 5 | `discover_turath`, `search_turath`, `get_book`, `get_page`, `get_author` |
| Quran Gallery | 15 | `search`, `fetch`, `shamela_search`, `shamela_verify_quote`, `shamela_read`, `shamela_cite` |
| Bayan | 6 | `search`, `get_hadith`, `get_verse`, `get_narrator`, `list_articles`, `get_article` |

The complete input schemas are preserved in `REMOTE_MCP_TEST_RESULTS.json`. Aljam3's search and page tools impose the documented query/page limits; the task is not a bulk corpus download.
