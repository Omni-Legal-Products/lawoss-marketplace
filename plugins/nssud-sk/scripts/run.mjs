import { spawn } from "node:child_process";
import { createHash } from "node:crypto";
import { createReadStream, createWriteStream } from "node:fs";
import { lstat, mkdir, mkdtemp, readFile, realpath, rename, rm } from "node:fs/promises";
import { homedir } from "node:os";
import { join } from "node:path";
import { Readable, Transform } from "node:stream";
import { pipeline } from "node:stream/promises";
import { fileURLToPath } from "node:url";

const releaseBase = "https://github.com/Omni-Legal-Products/mcp-nssud/releases/download";
const maxRuntimeSize = 96 * 1024 * 1024;
const targets = {
  "darwin-arm64": "nssud-mcp-darwin-arm64",
  "win32-x64": "nssud-mcp-win32-x64.exe",
  "win32-arm64": "nssud-mcp-win32-arm64.exe",
};

async function matchesPin(path, { sha256, size }) {
  const stat = await lstat(path).catch((error) => {
    if (error.code === "ENOENT") return undefined;
    throw error;
  });
  if (!stat?.isFile() || stat.size !== size) return false;
  const digest = createHash("sha256");
  for await (const chunk of createReadStream(path)) digest.update(chunk);
  return digest.digest("hex") === sha256;
}

async function downloadRuntime(url, temporary, pin, download) {
  const response = await download(url, { signal: AbortSignal.timeout(90_000) });
  if (!response.ok || !response.body) {
    throw new Error(`NSS SR runtime download failed (HTTP ${response.status})`);
  }
  if (response.url) {
    const final = new URL(response.url);
    if (final.protocol !== "https:" || !["github.com", "release-assets.githubusercontent.com"].includes(final.hostname)) {
      throw new Error("NSS SR runtime download redirected outside GitHub Releases");
    }
  }

  let length = 0;
  const digest = createHash("sha256");
  const check = new Transform({
    transform(chunk, _encoding, done) {
      length += chunk.length;
      if (length > pin.size) {
        done(new Error("NSS SR runtime integrity check failed (size)"));
        return;
      }
      digest.update(chunk);
      done(null, chunk);
    },
  });
  await pipeline(Readable.fromWeb(response.body), check, createWriteStream(temporary, { flags: "wx", mode: 0o700 }));
  if (length !== pin.size || digest.digest("hex") !== pin.sha256) {
    throw new Error("NSS SR runtime integrity check failed (size or SHA-256)");
  }
}

export async function stageRuntime(dataDir, { version, platform, arch, pin }, download = fetch) {
  const name = targets[`${platform}-${arch}`];
  if (!name) throw new Error(`NSS SR runtime is unavailable for ${platform}/${arch}`);
  if (!/^\d+\.\d+\.\d+$/.test(version) || !/^[0-9a-f]{64}$/.test(pin?.sha256) ||
      !Number.isSafeInteger(pin.size) || pin.size < 1 || pin.size > maxRuntimeSize) {
    throw new Error("Invalid NSS SR runtime release record");
  }

  const cache = join(dataDir, "runtime", pin.sha256);
  const executable = join(cache, name);
  if (await matchesPin(executable, pin)) return executable;

  await mkdir(cache, { recursive: true, mode: 0o700 });
  const stage = await mkdtemp(join(cache, "incoming-"));
  const temporary = join(stage, name);
  try {
    await downloadRuntime(`${releaseBase}/v${version}/${name}`, temporary, pin, download);
    try {
      await rename(temporary, executable);
    } catch (error) {
      // A concurrent install can already have published the same executable.
      if (!(await matchesPin(executable, pin))) throw error;
    }
  } finally {
    await rm(stage, { force: true, recursive: true });
  }
  return executable;
}

async function main() {
  const config = JSON.parse(await readFile(new URL("../runtime-config.json", import.meta.url), "utf8"));
  const { platform, arch } = process;
  const data = process.env.PLUGIN_DATA || process.env.CLAUDE_PLUGIN_DATA ||
    join(process.env.XDG_CACHE_HOME || process.env.LOCALAPPDATA || join(homedir(), ".cache"), "lawoss", "nssud-sk");
  const path = await stageRuntime(data, { version: config.version, platform, arch, pin: config.assets[`${platform}-${arch}`] });
  const child = spawn(path, [], {
    stdio: "inherit",
    windowsHide: true,
    env: { ...process.env, XDG_CACHE_HOME: data },
  });
  const stop = () => child.kill();
  process.once("SIGINT", stop);
  process.once("SIGTERM", stop);
  try {
    process.exitCode = await new Promise((resolve, reject) => {
      child.once("error", reject);
      child.once("close", (code) => resolve(code ?? 1));
    });
  } finally {
    process.off("SIGINT", stop);
    process.off("SIGTERM", stop);
  }
}

if (process.argv[1] && fileURLToPath(import.meta.url) === await realpath(process.argv[1]).catch(() => null)) {
  main().catch((error) => {
    console.error(`NSS SR MCP: ${error.message}`);
    process.exitCode = 1;
  });
}
