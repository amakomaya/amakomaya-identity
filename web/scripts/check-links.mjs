// Verifies that every asset path referenced by the built site exists in dist/.
// Checks literal paths in the JS bundle, paths composed by the logo/icon pages,
// and every path in the generated download manifest.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const web = resolve(dirname(fileURLToPath(import.meta.url)), "..");
const dist = join(web, "dist");
if (!existsSync(dist)) { console.error("dist/ not found — run npm run build first"); process.exit(1); }

const bundle = readdirSync(join(dist, "assets")).filter((f) => f.endsWith(".js"))
  .map((f) => readFileSync(join(dist, "assets", f), "utf8")).join("\n");
const literal = [...bundle.matchAll(/brand\/[\w./-]+\.(?:svg|png|zip|json|css|md|html|geojson|ico|webmanifest)/g)].map((m) => m[0]);
const manifest = JSON.parse(readFileSync(join(web, "src/generated/assets.json"), "utf8"));
const listed = [...manifest.logos, ...manifest.graphics, ...manifest.templates, ...manifest.tokens, ...manifest.packages.map((p) => p.path)];

// Paths composed from template literals in the pages (logo variants, PNG sizes, icons).
const composed = [];
const L = "brand/logos";
for (const [dir, stem, widths] of [["primary", "amakomaya-logo-primary", [400, 1200, 2400]], ["secondary", "amakomaya-logo-secondary", [400, 1200, 2400]],
  ["vertical", "amakomaya-logo-vertical", [300, 900, 1800]], ["vertical-bilingual", "amakomaya-logo-vertical-bilingual", [300, 900, 1800]],
  ["symbol", "amakomaya-symbol", [256, 512, 1024]]]) {
  for (const v of ["color", "reversed", "navy", "black", "white"]) {
    composed.push(`${L}/${dir}/${stem}-${v}.svg`, ...widths.map((w) => `${L}/${dir}/png/${stem}-${v}-${w}.png`));
  }
}
for (const icon of manifest.icons) composed.push(`brand/graphics/icons/svg/${icon.name}.svg`);

const all = [...new Set([...literal, ...listed, ...composed])];
const missing = all.filter((p) => !existsSync(join(dist, p)));
for (const f of ["index.html", "favicon.svg", "favicon.ico", "apple-touch-icon.png"]) if (!existsSync(join(dist, f))) missing.push(f);
console.log(`checked ${all.length} asset paths`);
if (missing.length) { console.error(`missing ${missing.length}:\n  ${missing.join("\n  ")}`); process.exit(1); }
console.log("all links resolve ✓");
