# /// script
# requires-python = ">=3.13"
# dependencies = ["mcp==2.3.0"]
# ///
"""Start the published plugin from a clean cache and use tools that never contact the cadastre."""
import asyncio
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client


async def smoke(plugin: Path) -> None:
    config = json.loads((plugin / ".mcp.json").read_text())
    server = config["mcpServers"]["kataster_sk"]
    with TemporaryDirectory() as directory:
        env = {
            "UV_CACHE_DIR": str(Path(directory) / "cache"),
            "KATASTER_DATA_DIR": str(Path(directory) / "data"),
        }
        params = StdioServerParameters(
            command=server["command"], args=server["args"], env=env, cwd=directory
        )
        async with (
            asyncio.timeout(300),
            stdio_client(params) as (read, write),
            ClientSession(read, write) as client,
        ):
            await client.initialize()
            tools = {tool.name for tool in (await client.list_tools()).tools}
            assert {"kataster_status", "kataster_ku", "kataster_lv_import", "kataster_mapa"} <= tools
            status = await client.call_tool("kataster_status", {})
            assert not status.is_error
            payload = json.loads(status.content[0].text)["data"]
            assert payload["verzia"] == "0.3.1"
            print(f"Kataster {payload['verzia']}: {len(tools)} tools, status OK")


if __name__ == "__main__":
    default_plugin = Path(__file__).resolve().parents[1] / "plugins/kataster-sk"
    plugin = Path(sys.argv[1]) if len(sys.argv) > 1 else default_plugin
    asyncio.run(smoke(plugin))
