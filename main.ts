// news-image-20261126 entry (Node 22, standard library only).
// The image is entry.png beside this file: a newspaper front page drawn
// with Python PIL (see gen.py) summing up Thursday 26 November 2026.
// The program copies it to the output directory, deterministically.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const src = new URL("./entry.png", import.meta.url);
if (!existsSync(src)) {
  throw new Error("entry.png is missing from the repository");
}
mkdirSync(outDir, { recursive: true });
// The output file keeps the name entry.png, as the competition requires.
copyFileSync(src, join(outDir, "entry.png"));
