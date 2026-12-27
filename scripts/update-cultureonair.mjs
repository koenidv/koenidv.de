// Builds the game from its own repository and copies it into this site.
// Usage: node scripts/update-cultureonair.mjs [path to the cultureonair repo]
import { execFileSync } from "node:child_process";
import { cpSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";

const BASE = "/projects/cultureonair/";
const site = resolve(import.meta.dirname, "..");
const web = resolve(process.argv[2] ?? join(site, "../cultureonair"), "web");
const target = join(site, "public", BASE);
const out = mkdtempSync(join(tmpdir(), "cultureonair-"));

execFileSync("npx", ["tsc", "--noEmit"], { cwd: web, stdio: "inherit" });
execFileSync("npx", ["vite", "build", `--base=${BASE}`, `--outDir=${out}`, "--emptyOutDir"], { cwd: web, stdio: "inherit" });

// The page itself comes from src/pages/projects/cultureonair, it only needs to know the hashed file names.
const html = readFileSync(join(out, "index.html"), "utf8");
const entry = { script: html.match(/<script[^>]+src="([^"]+)"/)[1], style: html.match(/<link[^>]+rel="stylesheet"[^>]+href="([^"]+)"/)[1] };
rmSync(join(out, "index.html"));
rmSync(target, { recursive: true, force: true });
cpSync(out, target, { recursive: true });
rmSync(out, { recursive: true });
writeFileSync(join(site, "src/data/cultureonair.json"), JSON.stringify(entry, null, 2) + "\n");
console.log("Updated", target, entry);
