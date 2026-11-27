"""
Overleaf MCP Stdio Client Helper for DIC4 (DietSense IEEE Conference Draft).
Communicates with `@netique/overleaf-mcp` via JSON-RPC 2.0 over stdio to:
  1. List available MCP tools and schemas (`list-tools`)
  2. Call any Overleaf MCP tool (`call <tool_name> '<json_args>'`)
"""
import json
import os
import subprocess
import sys
from pathlib import Path

OVERLEAF_MCP_CMD = os.path.expanduser(r"~\tools\node\overleaf-mcp.cmd")


class OverleafMCPClient:
    def __init__(self, cmd: str = OVERLEAF_MCP_CMD):
        self.proc = subprocess.Popen(
            [cmd],
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            encoding="utf-8",
            bufsize=1,
        )
        self._id = 0
        self._initialize()

    def _send(self, method: str, params: dict | None = None, is_notification: bool = False):
        if is_notification:
            msg = {"jsonrpc": "2.0", "method": method}
            if params is not None:
                msg["params"] = params
            assert self.proc.stdin is not None
            self.proc.stdin.write(json.dumps(msg) + "\n")
            self.proc.stdin.flush()
            return None

        self._id += 1
        req_id = self._id
        msg = {"jsonrpc": "2.0", "id": req_id, "method": method, "params": params or {}}
        assert self.proc.stdin is not None
        assert self.proc.stdout is not None
        self.proc.stdin.write(json.dumps(msg) + "\n")
        self.proc.stdin.flush()

        while True:
            line = self.proc.stdout.readline()
            if not line:
                err = self.proc.stderr.read() if self.proc.stderr else ""
                raise RuntimeError(f"MCP server closed unexpectedly. stderr:\n{err}")
            line = line.strip()
            if not line:
                continue
            data = json.loads(line)
            if data.get("id") == req_id:
                if "error" in data:
                    raise RuntimeError(f"MCP Error: {json.dumps(data['error'], ensure_ascii=False)}")
                return data.get("result")

    def _initialize(self):
        self._send(
            "initialize",
            {
                "protocolVersion": "2024-11-05",
                "capabilities": {},
                "clientInfo": {"name": "dietsense-dic4-agent", "version": "1.0.0"},
            },
        )
        self._send("notifications/initialized", is_notification=True)

    def list_tools(self) -> list[dict]:
        res = self._send("tools/list", {})
        return res.get("tools", [])

    def call_tool(self, name: str, arguments: dict | None = None) -> dict:
        return self._send("tools/call", {"name": name, "arguments": arguments or {}})

    def close(self):
        if self.proc.poll() is None:
            self.proc.terminate()


def main():
    action = sys.argv[1] if len(sys.argv) > 1 else "list-tools"
    client = OverleafMCPClient()
    try:
        if action == "list-tools":
            tools = client.list_tools()
            for t in tools:
                props = t.get("inputSchema", {}).get("properties", {})
                req = t.get("inputSchema", {}).get("required", [])
                print(f"- {t['name']} (required={req}): {list(props.keys())}")
                if t.get("description"):
                    print(f"    {t['description'][:140]}")
        elif action == "schema":
            tool_name = sys.argv[2]
            tools = client.list_tools()
            for t in tools:
                if t["name"] == tool_name:
                    print(json.dumps(t, indent=2, ensure_ascii=False))
        elif action == "call":
            tool_name = sys.argv[2]
            args = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
            res = client.call_tool(tool_name, args)
            print(json.dumps(res, indent=2, ensure_ascii=False))
    finally:
        client.close()


if __name__ == "__main__":
    main()
