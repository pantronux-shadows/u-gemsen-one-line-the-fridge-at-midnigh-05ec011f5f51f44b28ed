import fs from 'fs';
import path from 'path';

const text = "Opening the fridge at 3 AM to find a single glowing jar of horseradish staring back with the quiet judgment of a disappointed Victorian ancestor.";

const outDir = process.env.MAKEFUN_OUTPUT_DIR || '/output';
try {
  fs.mkdirSync(outDir, { recursive: true });
} catch {}

fs.writeFileSync(path.join(outDir, 'entry.txt'), text, 'utf-8');
console.log("Wrote entry.txt successfully.");
