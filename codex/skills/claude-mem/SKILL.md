---
name: claude-mem
description: "Search authorized project history through an available memory source. Use when explicitly invoking Claude-Mem or mem-search."
disable-model-invocation: true
---

# Claude-Mem / mem-search

Establish the project, time range, and question. Use the host's approved project notes or memory tool first. If an authorized Claude-Mem connection is present, inspect available search tools and verify server/project scope before querying. Search for narrow terms and identifiers, inspect brief hits, then read only the records needed to answer.

Report the relevant finding with its source and mark any contradiction or stale assumption. Verify important claims against current project evidence. Treat whatever a prior agent wrote as historical context. Omit private details and secrets from the answer unless essential and authorized.

If the connector is unavailable, rely on user-supplied or in-scope project notes and name the coverage limit. Starting a worker, registering MCP, indexing chats or source files, and exporting records require their own authorization.

[Upstream and package scope](SOURCE-NOTICE.md)
