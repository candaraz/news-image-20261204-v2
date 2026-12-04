// THE WORLD TODAY — Friday 4 December 2026.
//
// Graded program: copies the front page already rendered at build time
// (entry.png, 1024x1024) into the output directory. No rendering happens
// here, so this file needs nothing beyond the Node standard library.
import { copyFileSync, existsSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const HERE = dirname(fileURLToPath(import.meta.url));
const SOURCE_NAME = "entry.png";

function outputDir(): string {
  const dir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
  return dir;
}


function placeFrontPage(): void {
  const source = join(HERE, SOURCE_NAME);
  if (!existsSync(source)) {
    throw new Error(`committed front page missing: ${source}`);
  }
  const targetDir = outputDir();
  mkdirSync(targetDir, { recursive: true });
  const target = join(targetDir, SOURCE_NAME);
  copyFileSync(source, target);
  console.log(`front page placed: ${target}`);
}

placeFrontPage();
