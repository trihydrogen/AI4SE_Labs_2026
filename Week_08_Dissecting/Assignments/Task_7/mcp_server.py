import json
import sys
from typing import Any


PROTOCOL_VERSION = "2025-03-26"
TOOL_NAME = "say_hello"


def send_response(request_id: Any, result: dict[str, Any]) -> None:
    response = {"jsonrpc": "2.0", "id": request_id, "result": result}
    print(json.dumps(response), flush=True)


def send_error(request_id: Any, code: int, message: str) -> None:
    response = {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": code, "message": message},
    }
    print(json.dumps(response), flush=True)


def say_hello(arguments: dict[str, Any]) -> dict[str, Any]:
    name = arguments.get("name", "world")
    if not isinstance(name, str):
        return {
            "content": [{"type": "text", "text": "The name must be a string."}],
            "isError": True,
        }

    return {"content": [{"type": "text", "text": f"Hello, {name}!"}]}


def handle_message(message: dict[str, Any]) -> None:
    request_id = message.get("id")
    method = message.get("method")
    params = message.get("params", {})

    if method == "notifications/initialized":
        return
    if request_id is None:
        return
    if not isinstance(params, dict):
        send_error(request_id, -32602, "Request parameters must be an object.")
        return
    if method == "initialize":
        send_response(
            request_id,
            {
                "protocolVersion": PROTOCOL_VERSION,
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "task-7-greeting", "version": "1.0.0"},
            },
        )
    elif method == "ping":
        send_response(request_id, {})
    elif method == "tools/list":
        send_response(
            request_id,
            {
                "tools": [
                    {
                        "name": TOOL_NAME,
                        "description": "Say hello to a person.",
                        "inputSchema": {
                            "type": "object",
                            "properties": {
                                "name": {
                                    "type": "string",
                                    "description": "Name to greet.",
                                }
                            },
                        },
                    }
                ]
            },
        )
    elif method == "tools/call":
        if params.get("name") != TOOL_NAME:
            send_error(request_id, -32602, "Unknown tool.")
            return
        arguments = params.get("arguments", {})
        if not isinstance(arguments, dict):
            send_error(request_id, -32602, "Tool arguments must be an object.")
            return
        send_response(request_id, say_hello(arguments))
    else:
        send_error(request_id, -32601, "Method not found.")


def main() -> None:
    for line in sys.stdin:
        try:
            message = json.loads(line)
        except json.JSONDecodeError:
            send_error(None, -32700, "Parse error.")
            continue
        if isinstance(message, dict):
            handle_message(message)
        else:
            send_error(None, -32600, "Invalid request.")


if __name__ == "__main__":
    main()
