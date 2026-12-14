# /// script
# requires-python = ">=3.13"
# dependencies = ["mcp==2.3.0"]
# ///
"""Start the published plugin from a clean cache and use tools that never contact the cadastre."""
import asyncio
import hashlib
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory
from urllib.request import urlopen

ROOT = Path(__file__).resolve().parents[1]


def verify_wheel(url: str, expected_digest: str) -> None:
    with urlopen(url, timeout=30) as response:
        actual_digest = hashlib.file_digest(response, "sha256").hexdigest()
    if actual_digest != expected_digest:
        raise ValueError("PyPI wheel SHA-256 differs from the reviewed release")


async def smoke(plugin: Path) -> None:
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    ledger = json.loads((ROOT / "releases.json").read_text())
    record = next(r for r in ledger["releases"] if r["name"] == "kataster-sk")
    config = json.loads((plugin / ".mcp.json").read_text())
    server = config["mcpServers"]["kataster_sk"]
    if server["args"][3] != record["wheel"]:
        raise ValueError("Installed connector does not reference the reviewed wheel")
    verify_wheel(record["wheel"], record["sha256"])
    with TemporaryDirectory() as directory:
        env = {
            "HOME": directory, "USERPROFILE": directory,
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
            assert {"kataster_sprava", "kataster_adresa", "kataster_profil", "kataster_oblast",
                    "kataster_suradnice"} <= tools
            assert len((await client.list_prompts()).prompts) >= 4
            point = await client.call_tool("kataster_suradnice", {"a": 49.18, "b": 19.31})
            assert not point.is_error
            status = await client.call_tool("kataster_status", {})
            assert not status.is_error
            payload = json.loads(status.content[0].text)["data"]
            assert payload["verzia"] == record["version"]
            print(f"Kataster {payload['verzia']}: {len(tools)} tools, status OK")


if __name__ == "__main__":
    default_plugin = ROOT / "plugins/kataster-sk"
    plugin = Path(sys.argv[1]) if len(sys.argv) > 1 else default_plugin
    asyncio.run(smoke(plugin))
