const endpoint = process.env.OPENTEMPL_MCP_ENDPOINT ?? "https://opentempl.org/api/mcp";
const protocolVersion = "2025-03-26";

async function rpc(id, method, params = {}) {
  const response = await fetch(endpoint, {
    method: "POST",
    headers: {
      "content-type": "application/json",
      "accept": "application/json, text/event-stream",
      ...(globalThis.sessionId ? { "mcp-session-id": globalThis.sessionId } : {}),
      ...(globalThis.negotiatedVersion ? { "mcp-protocol-version": globalThis.negotiatedVersion } : {}),
    },
    body: JSON.stringify({ jsonrpc: "2.0", id, method, params }),
    signal: AbortSignal.timeout(30000),
  });
  const sid = response.headers.get("mcp-session-id");
  if (sid) globalThis.sessionId = sid;
  const version = response.headers.get("mcp-protocol-version");
  if (version) globalThis.negotiatedVersion = version;
  const body = await response.text();
  if (!response.ok) throw new Error(`HTTP ${response.status}: ${body.slice(0, 1200)}`);
  let payload;
  try {
    payload = JSON.parse(body);
  } catch {
    const dataLine = body.split("\n").find((line) => line.startsWith("data:"));
    if (!dataLine) throw new Error(`Non-JSON MCP response: ${body.slice(0, 1200)}`);
    payload = JSON.parse(dataLine.slice(5).trim());
  }
  if (payload.error) throw new Error(`MCP ${payload.error.code}: ${payload.error.message}`);
  return payload.result;
}

console.log("OpenTempl MCP discovery (read-only; no design tools will be called)");
console.log("Endpoint:", endpoint);
const init = await rpc(1, "initialize", {
  protocolVersion,
  capabilities: {},
  clientInfo: { name: "root-media-cloud-opentempl-discovery", version: "1.0.0" },
});
globalThis.negotiatedVersion = init.protocolVersion ?? globalThis.negotiatedVersion;
console.log("SERVER:", JSON.stringify(init.serverInfo ?? {}));
console.log("PROTOCOL:", init.protocolVersion ?? "not returned");
await fetch(endpoint, {
  method: "POST",
  headers: {
    "content-type": "application/json",
    "accept": "application/json, text/event-stream",
    ...(globalThis.sessionId ? { "mcp-session-id": globalThis.sessionId } : {}),
    ...(init.protocolVersion ? { "mcp-protocol-version": init.protocolVersion } : {}),
  },
  body: JSON.stringify({ jsonrpc: "2.0", method: "notifications/initialized", params: {} }),
  signal: AbortSignal.timeout(30000),
});
const listed = await rpc(2, "tools/list", {});
const tools = listed.tools ?? [];
console.log("TOOL_COUNT:", tools.length);
for (const tool of tools) {
  console.log("\nTOOL:", tool.name);
  console.log("DESCRIPTION:", (tool.description ?? "").replace(/\s+/g, " ").slice(0, 1200));
  console.log("INPUT_SCHEMA:", JSON.stringify(tool.inputSchema ?? {}));
}
if (!tools.length) throw new Error("MCP server returned no tools; do not proceed to generation.");
console.log("\nDISCOVERY_OK: read-only tool discovery completed. No designs or images were generated or changed.");
