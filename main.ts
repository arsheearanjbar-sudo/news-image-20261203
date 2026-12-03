// news-image-20261203 — entry program.
//
// Copies the front-page image this repository ships (entry.png) into
// the grader's output directory as /output/entry.png. The image is
// drawn ahead of time by draw_image.py; this program only moves the
// bytes, so both graded runs produce identical output.

import { copyFileSync, existsSync, mkdirSync, readdirSync, rmSync } from "node:fs";
import { join } from "node:path";

const source = new URL("./entry.png", import.meta.url).pathname;
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

// Create the output directory first, then empty only what is inside
// it. The directory itself is never removed.
mkdirSync(outDir, { recursive: true });
for (const name of readdirSync(outDir)) {
  rmSync(join(outDir, name), { recursive: true, force: true });
}

const target = join(outDir, "entry.png");
if (!existsSync(source)) {
  throw new Error(`missing image to copy: ${source}`);
}
copyFileSync(source, target);
console.log(`wrote ${target}`);
