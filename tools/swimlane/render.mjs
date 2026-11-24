import { mkdir, readdir } from "node:fs/promises";
import path from "node:path";
import { fileURLToPath } from "node:url";
import sharp from "sharp";

const scriptDir = path.dirname(fileURLToPath(import.meta.url));
const outputDir = path.join(scriptDir, "out");
await mkdir(outputDir, { recursive: true });

const svgFiles = (await readdir(outputDir))
  .filter((name) => name.toLowerCase().endsWith(".svg"))
  .sort();

if (svgFiles.length === 0) {
  console.log("No SVG files found. Run the Python generators first.");
  process.exit(0);
}

for (const name of svgFiles) {
  const source = path.join(outputDir, name);
  const target = path.join(outputDir, name.replace(/\.svg$/i, ".png"));
  const info = await sharp(source, { density: 140 }).png().toFile(target);
  console.log(`${name} -> ${path.basename(target)} (${info.width}x${info.height})`);
}

console.log(`Rendered ${svgFiles.length} SVG file(s).`);
