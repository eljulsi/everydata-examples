# Register the hosted everydata.io MCP server in Claude Code (key from your shell).
export EVERYDATA_KEY="ds_your_key"
claude mcp add --transport http everydata https://api.everydata.io/mcp \
  --header "Authorization: Bearer $EVERYDATA_KEY"
claude mcp list
