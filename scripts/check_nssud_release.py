"""Verify that NSS SR pins match the published, immutable GitHub assets."""
import json
from pathlib import Path
import subprocess


ROOT = Path(__file__).resolve().parents[1]
REPO = "Omni-Legal-Products/mcp-nssud"


def api(path: str) -> dict:
    response = subprocess.check_output(["gh", "api", f"repos/{REPO}/{path}"], text=True)
    return json.loads(response)


def main() -> None:
    releases = json.loads((ROOT / "releases.json").read_text(encoding="utf-8"))["releases"]
    record = next(item for item in releases if item["name"] == "nssud-sk")
    tag = f"v{record['version']}"
    tag_obj = api(f"git/ref/tags/{tag}")["object"]
    if tag_obj["type"] != "commit" or tag_obj["sha"] != record["commit"]:
        raise ValueError(f"{tag} does not name the reviewed source commit")
    release = api(f"releases/tags/{tag}")
    if not release.get("immutable") or release["draft"]:
        raise ValueError(f"{tag} must be an immutable published release")

    assets = {asset["name"]: asset for asset in release["assets"]}
    for platform, pin in record["assets"].items():
        suffix = ".exe" if platform.startswith("win32-") else ""
        name = f"nssud-mcp-{platform}{suffix}"
        asset = assets[name]
        if asset["size"] != pin["size"] or asset["digest"] != f"sha256:{pin['sha256']}":
            raise ValueError(f"{name} differs from the checked release pin")
    print(f"NSS SR {tag}: all three source and binary pins match")


if __name__ == "__main__":
    main()
