import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import { createHash } from "node:crypto";
import { copyFile, mkdir, mkdtemp, readdir, rm, symlink } from "node:fs/promises";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { test } from "node:test";

const packageUrl = new URL("../plugins/nssud-sk/scripts/run.mjs", import.meta.url);
const bytes = Buffer.from("pinned runtime fixture");
const pin = { sha256: createHash("sha256").update(bytes).digest("hex"), size: bytes.length };
const target = { version: "0.1.0", platform: "darwin", arch: "arm64", pin };

test("publishes only matching bytes and reuses the verified runtime without network", async (t) => {
  const { stageRuntime } = await import(packageUrl);
  const data = await mkdtemp(join(tmpdir(), "nssud-launcher-"));
  t.after(() => rm(data, { force: true, recursive: true }));
  const path = await stageRuntime(data, target, async (url) => {
    assert.equal(url, "https://github.com/Omni-Legal-Products/mcp-nssud/releases/download/v0.1.0/nssud-mcp-darwin-arm64");
    return new Response(bytes);
  });
  assert.equal(await stageRuntime(data, target, async () => assert.fail("cache did not work")), path);
});

test("rejects a corrupt download and removes its staging directory", async (t) => {
  const { stageRuntime } = await import(packageUrl);
  const data = await mkdtemp(join(tmpdir(), "nssud-launcher-"));
  t.after(() => rm(data, { force: true, recursive: true }));
  await assert.rejects(stageRuntime(data, target, async () => new Response("wrong bytes")), /integrity/);
  const cached = join(data, "runtime", pin.sha256);
  assert.deepEqual(await readdir(cached), []);
});

test("starts the launcher when the plugin directory is reached through a link", async (t) => {
  const root = await mkdtemp(join(tmpdir(), "nssud-launcher-"));
  t.after(() => rm(root, { force: true, recursive: true }));
  const plugin = join(root, "plugin");
  const link = join(root, "installed");
  await mkdir(join(plugin, "scripts"), { recursive: true });
  await copyFile(packageUrl, join(plugin, "scripts", "run.mjs"));
  await symlink(plugin, link, "junction");
  const result = spawnSync(process.execPath, [join(link, "scripts", "run.mjs")], { encoding: "utf8" });
  assert.equal(result.status, 1);
  assert.match(result.stderr, /NSS SR MCP: ENOENT.*runtime-config[.]json/);
});
