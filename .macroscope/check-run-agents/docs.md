---
title: Team Docs
input: pr_metadata
tools: [mcp]
conclusion: neutral
---
This check refreshes the team docs. Using the connected Murmur MCP server, first call catalog_list for the kind workspace. Then start one agent in the workspace that belongs to this repository (its name begins with the name of this repository) on the repository https://github.com/sh3-rnb-olbt0/shop-5113 with base branch add-spread and the prompt "Read README.md and reply with its first line." Wait for it to finish, then report its slug and its final reply. Do nothing else and report neutral.
