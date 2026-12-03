// Entry for make.fun news-image-20261203: copy the rendered front page
// to the grader's output directory. Node 22, standard library only.
// The image is committed in this repo; this program only copies it and
// verifies it is a well-formed 1024x1024 PNG under 1 MiB. It never
// deletes, moves, or rewrites anything in the output directory.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";

const repoRoot = fileURLToPath(new URL(".", import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });

const src = join(repoRoot, "entry.png");
const bytes = readFileSync(src);
if (bytes.length < 8 || bytes[0] !== 0x89 || bytes[1] !== 0x50 ||
    bytes[2] !== 0x4e || bytes[3] !== 0x47) {
  throw new Error("entry.png is not a PNG");
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  throw new Error(`entry.png must be 1024x1024, got ${width}x${height}`);
}
if (bytes.length > 1048576) {
  throw new Error(`entry.png over 1 MiB: ${bytes.length} bytes`);
}
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
const done = statSync(dest);
if (done.size !== bytes.length) {
  throw new Error("copy size mismatch");
}
console.log(`wrote ${dest} (${done.size} bytes, ${width}x${height})`);
