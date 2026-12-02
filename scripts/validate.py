#!/usr/bin/env python3
"""Validate LAWOSS catalogs and their public-safe local wrappers."""

from __future__ import annotations

import argparse
import hashlib
import ipaddress
import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse


DEFAULT_ROOT = Path(__file__).resolve().parents[1]
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z.-]+)?(?:\+[0-9A-Za-z.-]+)?$"
)
URL = re.compile(r"https?://[^\s`\]\[(){}<>\"']+")
IPV4_CANDIDATE = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
HOSTNAME_CANDIDATE = re.compile(
    r"\b(?:[A-Za-z0-9](?:[A-Za-z0-9-]{0,62})\.)+[A-Za-z]{2,63}\b"
)
DEPLOYMENT_ID = re.compile(
    r"(?ix)(?:"
    r"(?:--|\b)(?:compose|project|application|deployment|container)Id"
    r"(?:\s+|\s*=\s*|\s*:\s*)"
    r"|[\"']?DOKPLOY_(?:PROJECT|APPLICATION|COMPOSE|DEPLOYMENT|CONTAINER)_ID[\"']?"
    r"(?:\s*=\s*|\s*:\s*)"
    r")[\"']?"
    r"(?!<|\$\{|example\b|placeholder\b)[A-Za-z0-9_-]{8,}"
)
MACOS_USER_PATH = re.compile("/" + r"Users/[^/\s]+/")
WINDOWS_USER_PATH = re.compile(r"[A-Za-z]:\\" + r"Users\\[^\\\s]+\\")
ALLOWED_PUBLIC_HOSTS = {"mcp.example.com", "www.crz.gov.sk", "fonts.googleapis.com", "github.com", "mcp.example.org"}
# Official Czech public-sector sources read directly by the skill-only CZ plugins (reviewed 2026-10-22).
ALLOWED_PUBLIC_HOSTS |= {"e-sbirka.gov.cz", "rozhodnuti.justice.cz", "rozhodnuti.nsoud.cz", "vyhledavac.nssoud.cz", "nalus.usoud.cz", "api-kn.cuzk.gov.cz", "registrace.cuzk.gov.cz"}
ALLOWED_LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "::1"}
PRIVATE_NETWORKS = tuple(
    ipaddress.ip_network(value)
    for value in (
        "10" + ".0.0.0/8",
        "172" + ".16.0.0/12",
        "192" + ".168.0.0/16",
        "100" + ".64.0.0/10",
    )
)
SECRET_SIGNATURES = (
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b"),
    re.compile(r"\bsk-[A-Za-z0-9_-]{20,}\b"),
    re.compile(r"\bAKIA[A-Z0-9]{16}\b"),
)


# Contract of the LAWOSS desktop app's plugin installer (app repository,
# apps/server/src/claude-plugin-bundle.ts). For a Node plugin it accepts only files whose path
# matches /(?:\.(?:json|js|mjs|cjs|md)|(?:^|\/)LICENSE)$/, at most 128 files and no `..`;
# anything else refuses the whole plugin with "Node plugin contains unsupported resources or
# exceeds 128 files". Already released app builds enforce it, so every catalog plugin has to
# stay inside it. Keep this mirror in sync with the app rule.
# The same installer then refuses a file with a NUL byte or over 1 MiB ("Plugin resource is binary
# or exceeds 1 MiB") and a plugin over 8 MiB in total ("Plugin resources exceed 8 MiB"). Those
# limits are NOT enforced here yet: the bundled runtimes of judikaty, orsr, rpo, ruz and slovlex
# exceed 1 MiB per file (2026-11-16) and need a separate packaging decision.
APP_INSTALLER_FILE = re.compile(r"(?:\.(?:json|js|mjs|cjs|md)|(?:^|/)LICENSE)\Z")
APP_INSTALLER_MAX_FILES = 128


def app_installer_violations(paths: list[str]) -> list[str]:
    """Plugin-relative POSIX file paths the LAWOSS app installer would refuse."""
    problems = []
    if len(paths) > APP_INSTALLER_MAX_FILES:
        problems.append(f"{len(paths)} files exceed the app installer limit of {APP_INSTALLER_MAX_FILES}")
    for path in sorted(paths):
        segments = path.split("/")
        if "\\" in path or any(segment in {"", ".", ".."} for segment in segments):
            problems.append(f"unsafe path {path!r}")
        elif not APP_INSTALLER_FILE.search(path):
            problems.append(f"unsupported resource {path!r}")
    return problems


def plugin_files(plugin_root: Path) -> list[str]:
    return [path.relative_to(plugin_root).as_posix() for path in plugin_root.rglob("*") if path.is_file()]


class ValidationFailure(RuntimeError):
    """Raised when a distributable marketplace invariant is broken."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValidationFailure(message)


def relative_label(path: Path, root: Path) -> str:
    try:
        return str(path.relative_to(root))
    except ValueError:
        return path.name


def load_json(path: Path, root: Path) -> dict:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError as exc:
        raise ValidationFailure(
            f"missing required JSON file: {relative_label(path, root)}"
        ) from exc
    except json.JSONDecodeError as exc:
        raise ValidationFailure(
            f"invalid JSON in {relative_label(path, root)}: {exc}"
        ) from exc
    if not isinstance(value, dict):
        raise ValidationFailure(f"expected JSON object in {relative_label(path, root)}")
    return value


def resolve_plugin_root(root: Path, source_path: str) -> Path:
    plugin_root = (root / source_path).resolve()
    try:
        plugin_root.relative_to(root.resolve())
    except ValueError as exc:
        raise ValidationFailure(
            f"plugin source escapes marketplace root: {source_path}"
        ) from exc
    require(plugin_root.is_dir(), f"plugin source directory is missing: {source_path}")
    return plugin_root


def validate_kataster_launcher(record: dict, plugin_root: Path, manifest: dict, root: Path) -> None:
    """The public Python edition runs its reviewed wheel directly, without plugin-local code."""
    require(record.get("distribution") == "pypi-stdio" and record.get("repository") == "braklo/kataster-mcp",
            "Kataster requires its reviewed upstream source")
    require(bool(re.fullmatch(r"[0-9a-f]{40}", record.get("commit", ""))), "reviewed Kataster commit required")
    version, digest = record.get("version", ""), record.get("sha256", "")
    require(bool(SEMVER.fullmatch(version)) and bool(re.fullmatch(r"[0-9a-f]{64}", digest)), "invalid Kataster wheel pin")
    wheel = record.get("wheel", "")
    filename = f"kataster_mcp-{version}-py3-none-any.whl"
    pattern = re.escape("https://" + "files.pythonhosted.org") + r"/packages/[0-9a-f]{2}/[0-9a-f]{2}/[0-9a-f]{60}/"
    require(bool(re.fullmatch(pattern + re.escape(filename), wheel)), "public Kataster wheel required")
    args = ["--python", "3.13", "--from", wheel, "kataster-mcp"]
    expected = {"kataster_sk": {"command": "uvx", "args": args, "startup_timeout_sec": 300}}
    claude = load_json(plugin_root / ".claude-plugin/plugin.json", root)
    require(manifest.get("mcpServers") == claude.get("mcpServers") == "./.mcp.json"
            and load_json(plugin_root / ".mcp.json", root) == {"mcpServers": expected},
            "Kataster requires the reviewed PyPI stdio launcher")


def validate_nssud_launcher(record: dict, plugin_root: Path, manifest: dict, root: Path) -> None:
    require(record.get("distribution") == "native-stdio"
            and record.get("repository") == "Omni-Legal-Products/mcp-nssud",
            "NSS SR requires the reviewed organization edition")
    require(bool(re.fullmatch(r"[0-9a-f]{40}", record.get("commit", ""))),
            "reviewed NSS SR commit required")
    version = record.get("version")
    require(version == manifest.get("version"), "NSS SR version differs from release")
    assets = record.get("assets")
    require(isinstance(assets, dict) and set(assets) == {"darwin-arm64", "win32-x64", "win32-arm64"},
            "NSS SR requires release assets on all alpha platforms")
    for pin in assets.values():
        require(isinstance(pin, dict) and set(pin) == {"sha256", "size"}
                and isinstance(pin["sha256"], str) and bool(re.fullmatch(r"[0-9a-f]{64}", pin["sha256"]))
                and type(pin["size"]) is int and 0 < pin["size"] <= 96 * 1024 * 1024,
                "invalid NSS SR native asset pin")
    require(load_json(plugin_root / "runtime-config.json", root)
            == {"name": "nssud-sk", "version": version, "assets": assets},
            "NSS SR runtime config differs from the release ledger")
    claude = load_json(plugin_root / ".claude-plugin/plugin.json", root)
    expected = {"nssud_sk": {"command": "node", "args": ["scripts/run.mjs"],
                            "cwd": ".", "startup_timeout_sec": 150}}
    require(manifest.get("mcpServers") == claude.get("mcpServers") == "./.mcp.json"
            and load_json(plugin_root / ".mcp.json", root) == {"mcpServers": expected}
            and (plugin_root / "scripts/run.mjs").is_file(),
            "NSS SR requires the pinned stdio launcher")


def validate_plugin(entry: dict, plugin_root: Path, root: Path) -> dict:
    manifest_path = plugin_root / ".codex-plugin" / "plugin.json"
    manifest = load_json(manifest_path, root)
    require(
        manifest.get("name") == entry["name"],
        "plugin manifest name must match its catalog entry",
    )
    require(
        manifest.get("name") == plugin_root.name,
        "plugin manifest name must match its directory",
    )
    require(
        isinstance(manifest.get("version"), str)
        and bool(SEMVER.fullmatch(manifest["version"])),
        "plugin version must be strict semver",
    )
    require(
        manifest.get("skills") == "./skills/" or entry["name"] == "cz-agents",
        "usage wrapper must declare its skills directory",
    )
    require(
        manifest.get("author", {}).get("name") == "LAWOSS",
        "plugin author must be LAWOSS",
    )
    if entry['name'] == 'kataster-sk':
        records = load_json(root / 'releases.json', root)['releases']
        record = next((r for r in records if r['name'] == 'kataster-sk'), {})
        validate_kataster_launcher(record, plugin_root, manifest, root)
    elif entry["name"] == "nssud-sk":
        records = load_json(root / "releases.json", root)["releases"]
        record = next((r for r in records if r["name"] == "nssud-sk"), {})
        validate_nssud_launcher(record, plugin_root, manifest, root)
    elif 'mcpServers' in manifest:
        specs = load_json(root / 'runtime-packages.json', root)
        name = entry['name']
        require(name in specs, 'unreviewed runtime specification')
        spec = specs[name]
        record = next(r for r in load_json(root / 'releases.json', root)['releases'] if r['name'] == name)
        require(record['distribution'] == 'local-mcp-skill-cli', 'runtime has not passed activation')
        require(manifest['mcpServers'] == './.mcp.json', 'local transport path required')
        expected_config = {'name': name, 'entrypoint': spec['entrypoint'], 'minimumNode': '22.14.0'}
        if 'servers' in spec:
            expected_config.update(servers=spec['servers'], defaultServer=spec['defaultServer'])
        if spec.get('nativeBuilds'):
            expected_config['nativeBuilds'] = spec['nativeBuilds']
        if spec.get('bundled'):
            require(not spec.get('nativeBuilds'), 'a bundled runtime cannot have native builds')
            expected_config['bundled'] = True
        require(load_json(plugin_root / 'runtime-config.json', root) == expected_config, 'unreviewed runtime configuration')
        servers = spec.get('servers', {})
        expected_servers = {('cz_' + key): {'command':'node', 'args':['scripts/run.mjs','--server',key,'mcp'], 'cwd':'.', 'startup_timeout_sec':300} for key in servers} if servers else {name.replace('-', '_'): {'command':'node', 'args':['scripts/run.mjs','mcp'], 'cwd':'.', 'startup_timeout_sec':300}}
        require(load_json(plugin_root / '.mcp.json', root) == {'mcpServers': expected_servers}, 'only reviewed local stdio transports allowed')
        runtime = plugin_root / 'runtime'
        provenance = load_json(runtime / 'provenance.json', root)
        require(provenance.get('commit') == record['commit'] and provenance.get('repository') == record['repository'], 'runtime provenance differs from reviewed source')
        require(provenance.get('configSha256') == hashlib.sha256((plugin_root / 'runtime-config.json').read_bytes()).hexdigest(), 'runtime config digest mismatch')
        actual = set()
        for path in runtime.rglob('*'):
            require(not path.is_symlink(), 'runtime symlinks forbidden')
            if path.is_file():
                actual.add(path.relative_to(runtime).as_posix())
        files = provenance.get('files', {})
        require(set(files) | {'provenance.json'} == actual and ({'package.json','THIRD_PARTY_NOTICES.md','LICENSE',spec['entrypoint']} if spec.get('bundled') else {'package.json','package-lock.json','LICENSE',spec['entrypoint']}) <= set(files), 'runtime file inventory mismatch')
        for name, digest in files.items():
            path = (runtime / name).resolve()
            require(path.is_relative_to(runtime.resolve()), 'runtime path escapes plugin')
            require(hashlib.sha256(path.read_bytes()).hexdigest() == digest, 'runtime digest mismatch')
        if entry['name'] == 'cz-agents':
            require((plugin_root / 'scripts/runtime-policy.mjs').read_bytes() == (root / 'scripts/runtime-policy.mjs').read_bytes(), 'Czech coverage guard differs from reviewed implementation')
        require((plugin_root / 'scripts/run.mjs').read_bytes() == (root / 'scripts/runtime-launcher.mjs').read_bytes(), 'launcher differs from reviewed shared implementation')
    else:
        require('mcpServers' not in manifest and not (plugin_root / '.mcp.json').exists(), 'unverified wrapper must not declare an MCP transport')

    skills = list((plugin_root / "skills").glob("*/SKILL.md"))
    require(bool(skills) or entry["name"] == "cz-agents", "usage skill is missing")
    for skill in skills:
        require(skill.read_text().startswith("---\n"), "skill frontmatter is missing")
    return manifest


LOCALES = {"sk", "cs", "en", "de"}
JURISDICTIONS = {"SK", "CZ", "EU"}


def localized(value: object) -> bool:
    return isinstance(value, dict) and set(value) == LOCALES and all(isinstance(text, str) and text.strip() for text in value.values())


def validate_lawoss_metadata(root: Path, names: list[str]) -> dict:
    """Categories, jurisdictions and bundles live here, not in the LAWOSS app."""
    meta = load_json(root / "lawoss-catalog.json", root)
    require(meta.get("schemaVersion") == 1, "lawoss-catalog.json schemaVersion must be 1")
    categories = meta.get("categories")
    require(isinstance(categories, list) and categories, "lawoss-catalog.json categories required")
    kinds = {}
    for category in categories:
        require(isinstance(category, dict) and isinstance(category.get("id"), str), "category id required")
        require(category["id"] not in kinds, "duplicate category id")
        require(category.get("kind") in {"jurisdiction", "general", "bundles"}, "category kind must be jurisdiction, general or bundles")
        require(category["kind"] != "jurisdiction" or category.get("jurisdiction") in JURISDICTIONS, "jurisdiction category needs a jurisdiction code")
        require(localized(category.get("title")), "category title needs sk, cs, en and de")
        kinds[category["id"]] = category["kind"]
    plugins = meta.get("plugins")
    require(isinstance(plugins, dict) and set(plugins) == set(names), "lawoss-catalog.json must describe exactly the catalog plugins")
    for name, plugin in plugins.items():
        require(kinds.get(plugin.get("category")) in {"jurisdiction", "general"}, f"plugin {name} needs a jurisdiction or general category")
        codes = plugin.get("jurisdictions")
        require(isinstance(codes, list) and set(codes) <= JURISDICTIONS, f"plugin {name} has unknown jurisdictions")
        require(localized(plugin.get("title")) and localized(plugin.get("summary")), f"plugin {name} needs sk, cs, en and de title and summary")
    bundle_ids = set()
    for bundle in meta.get("bundles", []):
        require(isinstance(bundle, dict) and isinstance(bundle.get("id"), str) and bundle["id"] not in bundle_ids, "bundle id required and unique")
        bundle_ids.add(bundle["id"])
        require(kinds.get(bundle.get("category")) == "bundles", "bundle must be in the bundles category")
        require(bundle.get("jurisdiction") in JURISDICTIONS, "bundle jurisdiction required")
        members = bundle.get("plugins")
        require(isinstance(members, list) and members and set(members) <= set(names) and len(members) == len(set(members)), f"bundle {bundle['id']} references unknown plugins")
        require(localized(bundle.get("title")) and localized(bundle.get("summary")), f"bundle {bundle['id']} needs sk, cs, en and de title and summary")
    return meta


def claude_tags(meta: dict, name: str) -> list[str]:
    plugin = meta["plugins"][name]
    return [f"lawoss-category:{plugin['category']}"] + [f"jurisdiction:{code.lower()}" for code in plugin["jurisdictions"]]


SELFHOST_REPOSITORY = "Omni-Legal-Products/lawoss-selfhost"
PINNED_IMAGE = re.compile(r"[a-z0-9][a-z0-9._/:-]{0,254}@sha256:[0-9a-f]{64}")


def validate_selfhost_record(root: Path, record: dict) -> None:
    """A skill that deploys lawoss-selfhost: skill-only, with the pinned release record bundled byte for byte."""
    name, version, images = record.get("name", ""), record.get("version", ""), record.get("images")
    require(bool(re.fullmatch(r"[a-z][a-z0-9-]*", name)), "selfhost skill name required")
    require(record.get("repository") == SELFHOST_REPOSITORY, "selfhost skill must pin a lawoss-selfhost release")
    require(bool(re.fullmatch(r"[0-9a-f]{40}", record.get("commit", ""))), "recorded organization commit required")
    require(isinstance(version, str) and bool(SEMVER.fullmatch(version)), "selfhost release version must be strict semver")
    require(bool(re.fullmatch(r"[0-9a-f]{64}", record.get("recordSha256", ""))), "selfhost release record SHA-256 required")
    require(isinstance(images, dict) and set(images) == {"auth", "hub"}
            and all(isinstance(ref, str) and PINNED_IMAGE.fullmatch(ref) for ref in images.values()), "selfhost images must be pinned by digest")
    plugin_root = resolve_plugin_root(root, f"plugins/{name}")
    manifest = load_json(plugin_root / ".codex-plugin" / "plugin.json", root)
    require("mcpServers" not in manifest and not any((plugin_root / path).exists() for path in (".mcp.json", "runtime", "scripts")),
            "selfhost wrapper must be skill-only")
    skill_dir = plugin_root / "skills" / name
    path = skill_dir / "release" / f"{version}.json"
    require(path.is_file(), "selfhost release record is missing")
    data = path.read_bytes()
    require(hashlib.sha256(data).hexdigest() == record["recordSha256"], "selfhost release record does not match its pinned SHA-256")
    pinned = load_json(path, root)
    require(pinned.get("commit") == record["commit"] and pinned.get("version") == version, "selfhost release record names a different commit or version")
    pinned_images = pinned.get("images") if isinstance(pinned.get("images"), dict) else {}
    require({key: pinned_images.get(key) for key in images} == images, "selfhost release record names different images")
    require((skill_dir / "SKILL.md").is_file(), "usage skill is missing")
    skill = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    require(record["commit"] in skill and record["recordSha256"] in skill, "selfhost skill must name its pinned commit and record SHA-256")


def validate_catalogs(root: Path) -> int:
    codex = load_json(root / ".agents/plugins/marketplace.json", root)
    claude = load_json(root / ".claude-plugin/marketplace.json", root)
    ledger = load_json(root / "releases.json", root)
    records = ledger.get("releases", [])
    require(isinstance(records, list), "releases must be an array")
    runtimes = [r for r in records if r.get("distribution") != "selfhost-skill" and r.get("name") not in {"kataster-sk", "nssud-sk"}]
    require(len(runtimes) == 15, "15 reviewed organization records required")
    by_name = {r["name"]: r for r in records}
    require(len(by_name) == len(records), "duplicate release names")
    for record in runtimes:
        require(bool(re.fullmatch(r"Omni-Legal-Products/mcp-[a-z-]+", record.get("repository", ""))), "organization source required")
        require(bool(re.fullmatch(r"[0-9a-f]{40}", record.get("commit", ""))), "recorded organization commit required")
    for record in records:
        if record.get("distribution") == "selfhost-skill":
            validate_selfhost_record(root, record)
    # Skill-only wrappers authored in this repository: no organization source, runtime or MCP.
    in_repo = ledger.get("inRepoSkills", [])
    require(isinstance(in_repo, list), "inRepoSkills must be an array")
    skill_only = {}
    for record in in_repo:
        name = record.get("name", "")
        require(bool(re.fullmatch(r"[a-z][a-z0-9-]*", name)), "in-repo skill name required")
        require(name not in by_name and name not in skill_only, "duplicate release names")
        require(record.get("repository") == "Omni-Legal-Products/lawoss-marketplace", "in-repo skill must come from this repository")
        require(record.get("path") == f"plugins/{name}", "in-repo skill path must be plugins/<name>")
        require(record.get("distribution") == "skill-only", "in-repo wrapper must be skill-only")
        skill_only[name] = record
    require(codex.get("name") == "lawoss", "canonical marketplace name must be lawoss")
    require(codex.get("interface") == {"displayName": "LAWOSS Marketplace"}, "marketplace display name must be LAWOSS Marketplace")
    require(set(claude) == {"name", "owner", "description", "plugins"}, "Claude catalog contains missing or unsupported top-level fields")
    require(claude.get("name") == "lawoss" and claude.get("owner") == {"name": "LAWOSS"}, "Claude marketplace identity mismatch")
    require(bool(claude.get("description")), "Claude marketplace description required")
    entries, counterparts = codex.get("plugins"), claude.get("plugins")
    require(isinstance(entries, list) and isinstance(counterparts, list), "catalog plugins must be arrays")
    names = [e.get("name") for e in entries]
    require(len(names) == len(set(names)) and set(names) == set(by_name) | set(skill_only), "catalog must match reviewed release records")
    require(names == [e.get("name") for e in counterparts], "Codex and Claude catalogs have different semantic projections")
    lawoss_meta = validate_lawoss_metadata(root, names)
    for entry, counterpart in zip(entries, counterparts):
        source = entry.get("source", {})
        require(isinstance(source, dict) and source.get("source") == "local", "Codex plugin source must be local")
        relative = source.get("path")
        require(isinstance(relative, str) and relative.startswith("./plugins/"), "Codex plugin source.path must begin with ./plugins/")
        plugin_root = resolve_plugin_root(root, relative)
        require(entry.get("policy") == {"installation": "AVAILABLE", "authentication": "ON_INSTALL"}, "Codex policy must be AVAILABLE with ON_INSTALL authentication")
        require(entry.get("category") == "Productivity", "Codex catalog category must be Productivity")
        manifest = validate_plugin(entry, plugin_root, root)
        require(set(counterpart) == {"name", "source", "description", "version", "category", "tags"}, "Claude plugin entry contains missing or unsupported fields")
        other_path = counterpart.get("source")
        require(isinstance(other_path, str) and other_path.startswith("./plugins/"), "Claude plugin source must be a relative path string under ./plugins/")
        resolve_plugin_root(root, other_path)
        expected = {"name": entry["name"], "source": relative, "description": manifest["description"], "version": manifest["version"], "category": entry["category"], "tags": claude_tags(lawoss_meta, entry["name"])}
        require(counterpart == expected, "Codex and Claude catalogs have different semantic projections")
        readme = (plugin_root / "README.md").read_text()
        if entry["name"] in skill_only:
            require("mcpServers" not in manifest and not (plugin_root / ".mcp.json").exists(), "skill-only wrapper must not declare an MCP transport")
            require(not (plugin_root / "runtime").exists() and not (plugin_root / "scripts").exists(), "skill-only wrapper must not ship a runtime")
            require("inRepoSkills" in readme, "skill-only wrapper must identify its in-repo provenance")
        else:
            require(by_name[entry["name"]]["commit"] in readme, "wrapper must identify its reviewed source commit")
    # Every plugin directory, listed in the catalog or not, must install in the LAWOSS app.
    for plugin_root in sorted(path for path in (root / "plugins").iterdir() if path.is_dir()):
        problems = app_installer_violations(plugin_files(plugin_root))
        require(not problems, f"LAWOSS app installer would refuse plugins/{plugin_root.name}: {'; '.join(problems)}")
    return len(entries)


def is_private_hostname(hostname: str) -> bool:
    lowered = hostname.lower().rstrip(".")
    labels = lowered.split(".")
    return (
        lowered.endswith(".ts.net")
        or any(
            label in {"private", "internal", "local", "lan", "home"}
            for label in labels
        )
        or ("dokploy" in labels and labels[-1] not in {"yml", "yaml"})
    )


def validate_public_tree(root: Path) -> None:
    for path in root.rglob("*"):
        if not path.is_file() or ".git" in path.parts or "__pycache__" in path.parts:
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue

        relative = path.relative_to(root)
        require(
            not any(pattern.search(text) for pattern in SECRET_SIGNATURES),
            f"secret signature found in {relative}",
        )
        require(
            not MACOS_USER_PATH.search(text),
            f"user-specific macOS path found in {relative}",
        )
        require(
            not WINDOWS_USER_PATH.search(text),
            f"user-specific Windows path found in {relative}",
        )
        require(
            not DEPLOYMENT_ID.search(text),
            f"deployment identifier found in {relative}",
        )

        # Reviewed RU SSRF denylist contains blocked network ranges, not endpoints.
        # The exemption applies only to these exact reviewed bytes; edits are scanned.
        reviewed_denylist = (relative.as_posix() == 'plugins/ru/runtime/dist/ru-client.js'
                            and hashlib.sha256(path.read_bytes()).hexdigest() == '31322b2332d7dda1f67c621d8b26a350a451507e15e34ae67eec9c4c98e2fbbd')
        for candidate in IPV4_CANDIDATE.findall('' if reviewed_denylist else text):
            try:
                address = ipaddress.ip_address(candidate)
            except ValueError:
                continue
            require(
                not any(address in network for network in PRIVATE_NETWORKS),
                f"private network address found in {relative}",
            )

        # Bundled runtimes (2026-11-14) carry third-party libraries whose comments and test strings name
        # documentation hosts and use property names that end like a private TLD. The exemption applies
        # only to these exact reviewed bytes; any edit or rebuild is scanned again. Private-network
        # addresses and secret signatures are still scanned in every file.
        bundled_third_party = {'plugins/orsr/runtime/THIRD_PARTY_NOTICES.md': '6946ca23ba473a09a4a9f10c4b5e3f915ab823897c2568abbd9d14297eceea2a', 'plugins/judikaty/runtime/THIRD_PARTY_NOTICES.md': '927639f896e7928d369b1ef10d285bf4eae3e7faa9629a0783b92eb18a5d6502', 'plugins/kalkulacky/runtime/THIRD_PARTY_NOTICES.md': '722b5582aa5c75a8bf8ad75b710ec7dbf466a963e41d8c2f0e05bc788f77dd84', 'plugins/ruz/runtime/THIRD_PARTY_NOTICES.md': '7e03dcfcb99a2eafc49e4194b1164ae4ae1cd79aa589066b01e672608843e459', 'plugins/rpo/runtime/THIRD_PARTY_NOTICES.md': 'fc91f1bb14589e4a0834f211e7c67c2e5cbc5907b3327e2d6bafd80b863bfa5d', 'plugins/slovlex/runtime/THIRD_PARTY_NOTICES.md': '74aca54b4711342d160df42d891863e21331bee6fa8e50bed942cb7a13f8953f', 'plugins/orsr/runtime/dist/server.js': '9b0443d0d07ddf293b0a7d2be027ed935b9212f9a91b0791b679365850846865', 'plugins/judikaty/runtime/dist/src/server/index.js': 'e6d1b19b14bbee16b3b1f8b757a7aa935a3d086cc10dd2a2c97eee44cad91099', 'plugins/kalkulacky/runtime/dist/src/server.js': '1f26c234761100e97f189128a687f4348546b28b3b1531c8031632db272d9de5', 'plugins/ruz/runtime/dist/server.js': '47b9b010c746366fa78ea8065ec1ce3a852cdcf57a1808ff4c556bb981a84e21', 'plugins/rpo/runtime/dist/server.js': 'a8c9439520fa8033888fda61cf7c3cd96f0846e25e59b468b5316d2f62441ecf', 'plugins/slovlex/runtime/dist/index.js': '5247e54b4c9106c4eabb9e82c654b53e68b002ffbb1481438f5ca75f6dd6da1c', 'plugins/slovlex/runtime/dist/pdf.worker.mjs': '044d2faff688e8502bdfa8e91222dc2420443f9a35f5d9a8ed06d9de6c39bb28'}
        bundled_exact = bundled_third_party.get(relative.as_posix()) == hashlib.sha256(path.read_bytes()).hexdigest()
        for match in URL.finditer('' if bundled_exact else text):
            # XML namespace identifiers are not remote image/service URLs.
            if match.group(0) == "http://www.w3.org/2000/svg":
                continue
            hostname = (urlparse(match.group(0)).hostname or "").lower()
            require(
                hostname in ALLOWED_PUBLIC_HOSTS or hostname in ALLOWED_LOOPBACK_HOSTS
                or (hostname == "files.pythonhosted.org" and relative.as_posix() in {"releases.json", "plugins/kataster-sk/.mcp.json"})
                or (len(relative.parts) > 3 and relative.parts[0] == 'plugins' and relative.parts[2] == 'runtime' and hostname in load_json(root / 'runtime-packages.json', root).get(relative.parts[1], {}).get('publicHosts', [])),
                f"unapproved URL hostname found in {relative}",
            )

        # Exact reviewed JS uses local/internal as variable names. Continue to scan
        # URLs above and all hostname-shaped strings after any source modification.
        reviewed_js_identifiers = {'plugins/rpvs/runtime/dist/redaction.js': '9bf14fda16633fdd4aecb90027d7b293c0449d15e9ace4c9b3170107e80774ca', 'plugins/judikaty/runtime/dist/src/tools/search-decisions/enrichment.js': '9f78f127508cf00756274866fc3165bde023685a8e1baa2cb0350b115d88e6c4', 'plugins/ov/runtime/dist/mcp-server.js': '4c36a699c6dd32cb1df40bed80c262ec9ccb1be552395fd85688f7740372d7d0'}
        identifier_only = reviewed_js_identifiers.get(relative.as_posix()) == hashlib.sha256(path.read_bytes()).hexdigest()
        for hostname in HOSTNAME_CANDIDATE.findall('' if identifier_only or bundled_exact else text):
            require(
                hostname == "home.treasury.gov" or not is_private_hostname(hostname),
                f"private infrastructure hostname found in {relative}",
            )


def validate_repository(root: Path) -> int:
    root = root.resolve()
    require(root.is_dir(), f"marketplace root is not a directory: {root}")
    count = validate_catalogs(root)
    validate_public_tree(root)
    return count


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=DEFAULT_ROOT,
        help="marketplace root to validate (defaults to this repository)",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        count = validate_repository(args.root)
    except ValidationFailure as exc:
        print(f"validation failed: {exc}", file=sys.stderr)
        return 1

    print(
        "Validated Codex and Claude schemas, one semantic projection, "
        f"and {count} public-safe plugin wrapper."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
