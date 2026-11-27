// Copies brand assets from the repository into web/public/brand and writes a
// download manifest (src/generated/assets.json) plus zip packages.
// The repository folders stay the single source of truth; never edit web/public/brand by hand.
import { cpSync, existsSync, mkdirSync, readdirSync, readFileSync, rmSync, statSync, writeFileSync } from "node:fs";
import { dirname, join, relative, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { deflateRawSync } from "node:zlib";

const here = dirname(fileURLToPath(import.meta.url));
const web = resolve(here, "..");
const repo = resolve(web, "..");
const out = join(web, "public", "brand");
const gen = join(web, "src", "generated");

const COPY = ["logos", "graphics", "templates", "tokens"];
const FONT_LICENSES = ["fonts/README.md", "fonts/mukta/OFL.txt", "fonts/inter/OFL.txt", "fonts/noto-serif/OFL.txt",
  "fonts/noto-serif-devanagari/OFL.txt"];

function walk(dir) {
  return readdirSync(dir).flatMap((name) => {
    const p = join(dir, name);
    return statSync(p).isDirectory() ? walk(p) : [p];
  });
}

// --- minimal zip writer (deflate) ---------------------------------------
const CRC = new Uint32Array(256).map((_, n) => {
  let c = n;
  for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
  return c >>> 0;
});
const crc32 = (buf) => {
  let c = 0xffffffff;
  for (const b of buf) c = CRC[(c ^ b) & 0xff] ^ (c >>> 8);
  return (c ^ 0xffffffff) >>> 0;
};
function zip(files) {
  const parts = [], central = [];
  let offset = 0;
  for (const { name, data } of files) {
    const nameBuf = Buffer.from(name, "utf8");
    const comp = deflateRawSync(data);
    const crc = crc32(data);
    const local = Buffer.alloc(30);
    local.writeUInt32LE(0x04034b50, 0); local.writeUInt16LE(20, 4); local.writeUInt16LE(0x0800, 6);
    local.writeUInt16LE(8, 8); local.writeUInt32LE(crc, 14); local.writeUInt32LE(comp.length, 18);
    local.writeUInt32LE(data.length, 22); local.writeUInt16LE(nameBuf.length, 26);
    parts.push(local, nameBuf, comp);
    const cen = Buffer.alloc(46);
    cen.writeUInt32LE(0x02014b50, 0); cen.writeUInt16LE(20, 4); cen.writeUInt16LE(20, 6); cen.writeUInt16LE(0x0800, 8);
    cen.writeUInt16LE(8, 10); cen.writeUInt32LE(crc, 16); cen.writeUInt32LE(comp.length, 20);
    cen.writeUInt32LE(data.length, 24); cen.writeUInt16LE(nameBuf.length, 28); cen.writeUInt32LE(offset, 42);
    central.push(cen, nameBuf);
    offset += 30 + nameBuf.length + comp.length;
  }
  const cenBuf = Buffer.concat(central);
  const end = Buffer.alloc(22);
  end.writeUInt32LE(0x06054b50, 0); end.writeUInt16LE(files.length, 8); end.writeUInt16LE(files.length, 10);
  end.writeUInt32LE(cenBuf.length, 12); end.writeUInt32LE(offset, 16);
  return Buffer.concat([...parts, cenBuf, end]);
}
function zipDirs(name, dirs, extra = []) {
  const files = dirs.flatMap((d) => walk(join(repo, d))).concat(extra.map((e) => join(repo, e)))
    .filter((p) => !p.endsWith(".DS_Store"))
    .map((p) => ({ name: `amakomaya-${name}/${relative(repo, p).split("\\").join("/")}`, data: readFileSync(p) }));
  const buf = zip(files);
  writeFileSync(join(out, "downloads", `amakomaya-${name}.zip`), buf);
  return { name: `amakomaya-${name}.zip`, path: `brand/downloads/amakomaya-${name}.zip`, files: files.length, bytes: buf.length };
}

// --- copy ---------------------------------------------------------------
for (const d of COPY) if (!existsSync(join(repo, d))) throw new Error(`missing ${d}/ — run scripts/build_all.sh first`);
rmSync(out, { recursive: true, force: true });
mkdirSync(join(out, "downloads"), { recursive: true });
for (const d of COPY) cpSync(join(repo, d), join(out, d), { recursive: true, filter: (s) => !s.endsWith(".DS_Store") });
for (const f of FONT_LICENSES) {
  mkdirSync(dirname(join(out, f)), { recursive: true });
  cpSync(join(repo, f), join(out, f));
}
// favicon for the site itself
for (const f of ["favicon.svg", "favicon.ico", "apple-touch-icon.png"]) cpSync(join(repo, "logos/favicon", f), join(web, "public", f));

// --- manifest -----------------------------------------------------------
const packages = [
  zipDirs("logos", ["logos"]),
  zipDirs("graphics", ["graphics"]),
  zipDirs("templates", ["templates"]),
  zipDirs("tokens", ["tokens"]),
  zipDirs("fonts", ["fonts"]),
  zipDirs("brand-kit", ["logos", "graphics", "templates", "tokens", "fonts", "guidelines"],
    ["BRAND_RESEARCH.md", "LICENSE.md", "README.md"]),
];
const files = walk(out).map((p) => relative(join(web, "public"), p).split("\\").join("/"));
const byPrefix = (pre) => files.filter((f) => f.startsWith(pre)).sort();
const manifest = {
  logos: byPrefix("brand/logos/"),
  graphics: byPrefix("brand/graphics/"),
  templates: byPrefix("brand/templates/"),
  tokens: byPrefix("brand/tokens/"),
  packages,
  icons: JSON.parse(readFileSync(join(repo, "graphics/icons/icons.json"), "utf8")).icons,
};
mkdirSync(gen, { recursive: true });
writeFileSync(join(gen, "assets.json"), JSON.stringify(manifest, null, 2));
cpSync(join(repo, "tokens/tokens.json"), join(gen, "tokens.json"));
cpSync(join(repo, "tokens/ui/ui-tokens.json"), join(gen, "ui-tokens.json"));
for (const f of ["colors.css", "typography.css", "spacing.css"]) cpSync(join(repo, "tokens/css", f), join(gen, f));
cpSync(join(repo, "tokens/ui/ui.css"), join(gen, "ui.css"));
console.log(`synced ${files.length} files, ${packages.length} zip packages`);
