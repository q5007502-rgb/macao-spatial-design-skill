"""Capture and verify the current Rhino viewport through a local MCP endpoint."""

import argparse
import base64
import hashlib
import json
from io import BytesIO
from itertools import count
from pathlib import Path
from urllib.error import URLError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, ProxyHandler, Request, build_opener

from PIL import Image


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--endpoint", default="http://localhost:10500/")
    parser.add_argument("--width", type=int, required=True)
    parser.add_argument("--height", type=int, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--display-mode")
    args = parser.parse_args()
    try:
        url = urlsplit(args.endpoint)
        if (url.scheme != "http" or url.hostname not in {"localhost", "127.0.0.1"}
            or url.path != "/" or url.username or url.query or url.fragment):
            raise ValueError("Use the Rhino MCP loopback root URL reported by Rhino.")
        if not 1 <= args.width <= 1280 or not 1 <= args.height <= 720:
            raise ValueError("Rhino capture dimensions must be within 1280 × 720.")
        if args.output.suffix.lower() not in {".jpg", ".jpeg"} or args.output.exists():
            raise ValueError("Use a new .jpg path for the Rhino MCP capture.")

        opener = build_opener(ProxyHandler({}), NoRedirect())
        ids = count(1)

        def rpc(method, params=None, notify=False):
            payload = {"jsonrpc": "2.0", "method": method, "params": params or {}}
            if not notify:
                payload["id"] = next(ids)
            request = Request(args.endpoint, data=json.dumps(payload).encode(),
                              headers={"Content-Type": "application/json",
                                       "Accept": "application/json, text/event-stream"})
            with opener.open(request, timeout=20) as response:
                if notify:
                    return None
                result = json.load(response)
            if result.get("id") != payload["id"] or "result" not in result:
                raise ValueError(f"Rhino MCP {method} failed: {result.get('error')}")
            return result["result"]

        def tool(name, parameters=None):
            result = rpc("tools/call", {"name": name, "arguments": parameters or {}})
            if result.get("isError"):
                detail = next((item.get("text", "") for item in result.get("content", [])
                               if item.get("type") == "text"), "")
                raise ValueError(f"Rhino MCP {name} failed: {detail[:240]}")
            return result["content"]

        def text_payload(items):
            return json.loads(next(item["text"] for item in items if item["type"] == "text"))

        server = rpc("initialize", {"protocolVersion": "2024-11-05", "capabilities": {},
                                    "clientInfo": {"name": "view-to-render", "version": "1"}})
        rpc("notifications/initialized", notify=True)
        schemas = {t["name"]: t["inputSchema"] for t in rpc("tools/list")["tools"]}
        capture_schema = schemas.get("get_viewport_image", {}).get("properties", {})
        parameters = {"width": args.width, "height": args.height}
        if args.display_mode:
            parameters["displayMode"] = args.display_mode
        if "get_context" not in schemas or not parameters.keys() <= capture_schema.keys():
            raise ValueError("This Rhino MCP session lacks the required context or capture capability.")
        before = text_payload(tool("get_context"))
        viewport = before.get("activeViewport")
        if not viewport or not (before.get("document") or {}).get("objectCount"):
            raise ValueError("Rhino has no nonempty model and active viewport for capture.")
        captured = tool("get_viewport_image", parameters)
        metadata = text_payload(captured)["metadata"]
        after = text_payload(tool("get_context"))
        camera = viewport["camera"]
        camera_keys = ("location", "target", "up", "lensLength")
        same_camera = all(camera[key] == metadata["camera"][key] for key in camera_keys)
        frame = metadata["viewport"]
        if (not same_camera or camera["projection"] != frame["projection"]
            or viewport["name"] != frame["name"] or viewport != after.get("activeViewport")
            or before["document"] != after.get("document")):
            raise ValueError("The Rhino viewport or camera changed during capture.")
        if not metadata["scene"]["visibleObjectCount"]:
            raise ValueError("Rhino returned an empty viewport capture.")
        block = next(item for item in captured if item["type"] == "image")
        raw = base64.b64decode(block["data"], validate=True)
        with Image.open(BytesIO(raw)) as image:
            image.load()
            if image.format != "JPEG" or image.size != (args.width, args.height):
                raise ValueError("Rhino returned an unexpected image format or size.")
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("xb") as file:
            file.write(raw)
    except (OSError, URLError, ValueError, KeyError, TypeError, StopIteration) as error:
        parser.exit(1, f"Rhino capture failed: {error}\n")
    print(json.dumps({
        "server": server["serverInfo"], "endpoint": args.endpoint,
        "calls": ["initialize", "tools/list", "get_context", "get_viewport_image", "get_context"],
        "before": before, "capture": metadata, "after": after,
        "camera_verified": True, "source": str(args.output), "sha256": hashlib.sha256(raw).hexdigest(),
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
