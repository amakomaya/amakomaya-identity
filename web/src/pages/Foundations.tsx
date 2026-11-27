import { useMemo, useState } from "react";
import assets from "../generated/assets.json";
import tokens from "../generated/tokens.json";
import { Code, CopyButton, Downloads, Figure, Grid, PageHeader, Section, Swatch, Table } from "../components";
import { asset, copyText } from "../site";

type Tok = { $value: string; $description?: string; $extensions?: { "org.amakomaya": Record<string, string | number> } };
const color = tokens.color as unknown as Record<string, Record<string, Tok>>;
const ext = (t: Tok) => t.$extensions?.["org.amakomaya"] ?? {};
const lum = (hex: string) => {
  const [r, g, b] = [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16) / 255)
    .map((c) => (c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};
const ratio = (a: string, b: string) => { const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m); return (x + 0.05) / (y + 0.05); };
const isDark = (hex: string) => ratio(hex, "#FFFFFF") > ratio(hex, "#1A1F33");
const cmykLabel = (s: string) => { const [c, m, y, k] = s.split(" "); return `C${c} M${m} Y${y} K${k}`; };

function BrandSwatch({ group, k }: { group: string; k: string }) {
  const t = color[group][k];
  const e = ext(t);
  return <Swatch name={String(e.name ?? k)} hex={t.$value} rgb={String(e.rgb)} cmyk={cmykLabel(String(e.cmyk))}
    dark={isDark(t.$value)} note={`${t.$description ?? ""} Contrast on white ${e.contrastOnWhite}:1.`} />;
}

export function Colors() {
  const scales = ["navy", "rose", "teal", "marigold", "sky", "clay", "neutral", "success", "warning", "error", "info"];
  const anchors = new Set([...Object.values(color.brand), ...Object.values(color.functional)].map((b) => b.$value));
  const pairs = (tokens.$extensions as { "org.amakomaya": { contrastPairs: { label: string; fg: string; bg: string; ratio: number; rating: string }[] } })["org.amakomaya"].contrastPairs;
  const dv = Object.values(color.dataviz.categorical as unknown as Record<string, Tok>);
  return (
    <>
      <PageHeader eyebrow="Foundations" title="Colors"
        lead="Ama Navy brings trust; Maya Rose brings warmth. Himal Teal and Marigold add life and hope. Click any value to copy it." />
      <div className="callout">Navy, Rose and Blush continue colors already used on amakomaya.com. The other colors are proposed. CMYK values are calculated approximations — proof with your printer.</div>
      <Section id="primary" title="Primary colors">
        <Grid cols={3}><BrandSwatch group="brand" k="navy" /><BrandSwatch group="brand" k="rose" /><BrandSwatch group="extended" k="blush" /></Grid>
      </Section>
      <Section id="secondary" title="Secondary and accent">
        <Grid cols={4}>{["teal", "marigold", "sky", "clay"].map((k) => <BrandSwatch key={k} group="brand" k={k} />)}</Grid>
      </Section>
      <Section id="neutrals" title="Neutrals and backgrounds">
        <Grid cols={3}><BrandSwatch group="extended" k="cream" /><BrandSwatch group="extended" k="ink" /><BrandSwatch group="extended" k="deep" /></Grid>
      </Section>
      <Section id="functional" title="Functional colors" intro="Reserved for status. Always pair with an icon and a label; never use as decoration. The old brand red is retired because red must mean danger.">
        <Grid cols={4}>{["success", "warning", "error", "info"].map((k) => <BrandSwatch key={k} group="functional" k={k} />)}</Grid>
      </Section>
      <Section id="scales" title="Tints and shades" intro="Generated in OKLCH so steps look even. The outlined step is the exact brand color. Click a chip to copy its HEX.">
        <div className="scales">
          {scales.map((s) => (
            <div className="scale" key={s}>
              <div className="scale-name">{s}</div>
              <div className="scale-row">
                {Object.entries(color[s]).map(([step, t]) => <ScaleChip key={step} step={step} hex={t.$value} anchor={anchors.has(t.$value) && s !== "neutral"} />)}
              </div>
            </div>
          ))}
        </div>
      </Section>
      <Section id="contrast" title="Accessibility" intro="WCAG 2.2: 4.5:1 for body text (AA), 3:1 for large text and UI elements, 7:1 for AAA.">
        <div className="pairs">
          {pairs.map((p) => (
            <div key={p.label} className="pair" style={{ background: p.bg, color: p.fg }}>
              <span className="pair-sample">Aa <span lang="ne">आ</span></span>
              <span className="pair-meta"><strong>{p.label}</strong><em>{p.ratio}:1 · {p.rating}</em></span>
            </div>
          ))}
        </div>
        <ul className="list">
          <li>Body text: Ink or Navy on white or cream. Secondary text: Neutral 600 — never lighter than Neutral 500.</li>
          <li>On Marigold, use Navy or Ink text — never white.</li>
          <li>Never convey meaning by color alone.</li>
        </ul>
      </Section>
      <Section id="dataviz" title="Data visualization palette" intro="Brand anchors fail chart checks, so charts use these validated steps in this fixed order. Direct-label every series.">
        <div className="dv-row">
          {dv.map((t, i) => (
            <div key={i} className="dv">
              <div className="dv-chip" style={{ background: t.$value }} />
              <strong>{i + 1}. {t.$description}</strong>
              <CopyButton value={t.$value} />
              <span className="muted">Dark mode {String(ext(t).dark)}</span>
            </div>
          ))}
        </div>
      </Section>
      <Section id="proportion" title="Proportion">
        <div className="proportion">
          <i style={{ flex: 60, background: "#FBF9F6", color: "#1A1F33" }}>White & cream 60%</i>
          <i style={{ flex: 25, background: "#002B5C", color: "#fff" }}>Navy 25%</i>
          <i style={{ flex: 10, background: "#B02A5D", color: "#fff" }}>Rose</i>
          <i style={{ flex: 5, background: "#F2A33A" }} title="Secondary and accent 5%" />
        </div>
      </Section>
    </>
  );
}

function ScaleChip({ step, hex, anchor }: { step: string; hex: string; anchor: boolean }) {
  const [copied, setCopied] = useState(false);
  return (
    <button className={`scale-chip ${anchor ? "anchor" : ""}`} style={{ background: hex, color: isDark(hex) ? "#fff" : "#1A1F33" }}
      onClick={async () => { if (await copyText(hex)) { setCopied(true); setTimeout(() => setCopied(false), 1200); } }}
      aria-label={`Copy ${hex}`}>
      <span>{step}</span><span>{copied ? "Copied" : hex}</span>
    </button>
  );
}

const STYLES: [string, string, string, number, number, string][] = [
  ["Display", "Every mother deserves care", "brand", 56, 800, "Mukta 56 / 1.08 · 800"],
  ["H1", "Know the danger signs", "brand", 44, 700, "Mukta 44 / 1.12 · 700"],
  ["H2", "Four visits, one safe birth", "brand", 34, 700, "Mukta 34 / 1.18 · 700"],
  ["H3", "Counselling in Nepali", "brand", 27, 600, "Mukta 27 / 1.25 · 600"],
  ["H4", "Check-up reminders", "brand", 22, 600, "Mukta 22 / 1.3 · 600"],
  ["Lead", "Free guidance for mothers, families and health workers since 2009.", "brand", 21, 400, "Mukta 21 / 1.55 · 400"],
  ["Body", "Amakomaya combines an app, midwife counselling and SMS reminders so every woman gets timely, trusted care.", "brand", 17, 400, "Mukta 17 / 1.6 · 400"],
  ["Caption", "Source: NDHS 2022", "brand", 13, 500, "Mukta 13 / 1.45 · 500"],
  ["Quote", "“The nurse called back at night and we reached the hospital in time.”", "serif", 26, 400, "Noto Serif 26 / 1.4"],
  ["Data", "12,480 · 71%", "ui", 48, 700, "Inter 48 · tabular"],
];

export function Typography() {
  const [sample, setSample] = useState("हरेक आमाको सुरक्षित र खुसी गर्भावस्था");
  return (
    <>
      <PageHeader eyebrow="Foundations" title="Typography"
        lead="One family for Nepali and English. Mukta was designed for Devanagari and Latin together, so both scripts share weight, rhythm and height." />
      <Section id="typefaces" title="Typefaces">
        <Grid cols={3}>
          <div className="card font-card"><div className="font-big" style={{ fontFamily: "var(--font-brand)" }}>Aa <span lang="ne">अ</span></div><h3>Mukta</h3><p>Primary brand typeface. Headings, body, signage, wordmark. Latin + Devanagari, 6 weights.</p><p className="muted">Ek Type · SIL OFL 1.1</p></div>
          <div className="card font-card"><div className="font-big" style={{ fontFamily: "var(--font-serif)" }}>Aa <span lang="ne">अ</span></div><h3>Noto Serif</h3><p>Editorial voice for stories, quotes and report titles, with Noto Serif Devanagari.</p><p className="muted">Google · SIL OFL 1.1</p></div>
          <div className="card font-card"><div className="font-big" style={{ fontFamily: "var(--font-ui)" }}>Aa 123</div><h3>Inter</h3><p>Interfaces, dashboards and numbers, with tabular figures. Nepali falls back to Mukta.</p><p className="muted">Rasmus Andersson · SIL OFL 1.1</p></div>
        </Grid>
        <Downloads files={[{ label: "All fonts (zip)", href: "brand/downloads/amakomaya-fonts.zip" }, { label: "Font licenses", href: "brand/fonts/README.md" }]} />
      </Section>
      <Section id="hierarchy" title="Hierarchy">
        <div className="type-scale">
          {STYLES.map(([name, text, fam, size, weight, spec]) => (
            <div key={name} className="type-row">
              <div className="type-meta"><strong>{name}</strong><span>{spec}</span></div>
              <div style={{ fontFamily: `var(--font-${fam})`, fontSize: `clamp(${Math.min(size, 17)}px, ${(size / 16) * 0.6}rem + 1.2vw, ${size}px)`, fontWeight: weight,
                lineHeight: 1.2, fontStyle: fam === "serif" ? "italic" : undefined, fontVariantNumeric: fam === "ui" ? "tabular-nums" : undefined,
                letterSpacing: size > 40 ? "-0.02em" : undefined }}>{text}</div>
            </div>
          ))}
        </div>
      </Section>
      <Section id="nepali" title="Nepali typography">
        <div className="tester">
          <label htmlFor="sample">Type to test Nepali and English together</label>
          <input id="sample" value={sample} onChange={(e) => setSample(e.target.value)} lang="ne" />
          <div className="tester-out">
            <p lang="ne" style={{ fontWeight: 800, fontSize: "clamp(26px, 4vw, 40px)" }}>{sample}</p>
            <p lang="ne" style={{ fontWeight: 600, fontSize: 26 }}>{sample}</p>
            <p lang="ne" style={{ fontWeight: 400, fontSize: 18 }}>{sample}</p>
            <p lang="ne" style={{ fontFamily: "var(--font-serif)", fontSize: 22 }}>{sample}</p>
          </div>
        </div>
        <ul className="list">
          <li>Increase line height by 12% for Nepali paragraphs so matras and conjuncts don’t collide.</li>
          <li>Never letter-space Devanagari — it breaks the headline (<span lang="ne">शिरोरेखा</span>).</li>
          <li>No fake bold or italic. Devanagari has no italic; use weight or color for emphasis.</li>
          <li>Set <code>lang="ne"</code> on Nepali content.</li>
          <li>Devanagari numerals (<span lang="ne">१२३</span>) in Nepali-only community material; Latin numerals in data and bilingual reports.</li>
          <li>Never use Preeti or other legacy non-Unicode fonts.</li>
        </ul>
      </Section>
      <Section id="numbers" title="Numbers and data">
        <div className="numbers-demo">
          <div><span className="kpi">2.5M</span><span className="muted">women supported since 2009 (as published by Amakomaya)</span></div>
          <Table head={["Province", "4+ ANC", "Facility births"]} rows={[["Koshi", "72%", "81%"], ["Madhesh", "48%", "66%"], ["Karnali", "41%", "59%"]]} />
          <p className="muted">Sample data. Inter with <code>font-variant-numeric: tabular-nums</code> keeps columns aligned.</p>
        </div>
      </Section>
      <Section id="web" title="Using the fonts">
        <Code>{`<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Mukta:wght@400;500;600;700;800&family=Inter:wght@400;500;600;700&family=Noto+Serif:ital,wght@0,400;0,600;1,400&family=Noto+Serif+Devanagari:wght@400;600&display=swap" rel="stylesheet">`}</Code>
        <Code>{`body   { font-family: var(--am-font-brand); }
.data  { font-family: var(--am-font-ui); font-variant-numeric: tabular-nums; }
.quote { font-family: var(--am-font-serif); }`}</Code>
      </Section>
    </>
  );
}

const G = "brand/graphics";
const svgPng = (dir: string, name: string) => [{ label: "SVG", href: `${G}/${dir}/${name}.svg` }, { label: "PNG", href: `${G}/${dir}/png/${name}.png` }];

export function Graphics() {
  return (
    <>
      <PageHeader eyebrow="Foundations" title="Graphic elements"
        lead="Every graphic is derived from the symbol or from Nepal itself — never from generic healthcare clip-art." />
      <Section id="nested-peaks" title="Nested peaks" intro="The symbol’s embrace extended outward. The primary supergraphic for covers, banners and splash screens. Anchor it to the bottom edge and keep text in the open space.">
        <Grid cols={3}>
          <Figure src={`${G}/shapes/nested-peaks-navy.svg`} alt="Nested peaks on navy" files={svgPng("shapes", "nested-peaks-navy")} />
          <Figure src={`${G}/shapes/nested-peaks-cream.svg`} alt="Nested peaks on cream" files={svgPng("shapes", "nested-peaks-cream")} />
          <Figure src={`${G}/shapes/nested-peaks-color.svg`} alt="Nested peaks celebration version" files={svgPng("shapes", "nested-peaks-color")} />
        </Grid>
      </Section>
      <Section id="patterns" title="Patterns">
        <Grid cols={2}>
          <Figure src={`${G}/patterns/pattern-weave-cream.svg`} alt="Himal weave pattern" caption="Himal weave — rows of peaks, a nod to Dhaka weaving."
            files={[...svgPng("patterns", "pattern-weave-cream"), { label: "Tile", href: `${G}/patterns/pattern-weave-cream-tile.svg` }]} />
          <Figure src={`${G}/patterns/pattern-weave-navy.svg`} alt="Himal weave pattern on navy" caption="Himal weave on navy."
            files={[...svgPng("patterns", "pattern-weave-navy"), { label: "Tile", href: `${G}/patterns/pattern-weave-navy-tile.svg` }]} />
          <Figure src={`${G}/patterns/pattern-community.svg`} alt="Community network pattern" caption="Community network — partnership and technology stories." files={svgPng("patterns", "pattern-community")} />
          <Figure src={`${G}/patterns/pattern-dhaka.svg`} alt="Dhaka grid pattern" caption="Dhaka grid — celebration and ceremony only." files={svgPng("patterns", "pattern-dhaka")} />
        </Grid>
      </Section>
      <Section id="shapes" title="Shapes">
        <Grid cols={2}>
          <Figure src={`${G}/shapes/ridges-navy.svg`} alt="Himal ridges on navy" caption="Himal ridges — a quiet horizon." files={svgPng("shapes", "ridges-navy")} />
          <Figure src={`${G}/shapes/ridges-cream.svg`} alt="Himal ridges on cream" caption="Himal ridges on cream." files={svgPng("shapes", "ridges-cream")} />
          <Figure src={`${G}/shapes/seed-set.svg`} alt="Organic seed shapes" caption="Organic seed shapes — callouts and photo crops." files={svgPng("shapes", "seed-set")} />
          <Figure src={`${G}/shapes/peak-frame.svg`} alt="Peak frame" caption="Peak frame — contains #peak-clip for masking photos." files={svgPng("shapes", "peak-frame")} />
        </Grid>
      </Section>
      <Section id="maps" title="Maps" intro="Boundaries: geoBoundaries / Survey Department of Nepal, CC BY 3.0 IGO, simplified for illustration. Use official boundaries for operational maps.">
        <Grid cols={2}>
          <Figure src={`${G}/maps/nepal-dotted.svg`} alt="Dotted map of Nepal" bg="#fff" caption="Signature dotted map — every dot a community." files={svgPng("maps", "nepal-dotted")} />
          <Figure src={`${G}/maps/nepal-dotted-reversed.svg`} alt="Dotted map of Nepal on navy" caption="Reversed dotted map." files={svgPng("maps", "nepal-dotted-reversed")} />
          <Figure src={`${G}/maps/nepal-provinces.svg`} alt="Nepal provinces" caption="Seven provinces, ready to style."
            files={[...svgPng("maps", "nepal-provinces"), { label: "GeoJSON", href: `${G}/maps/data/nepal-provinces.geojson` }]} />
          <Figure src={`${G}/maps/nepal-choropleth-example.svg`} alt="Choropleth example with sample data" caption="Choropleth style: sequential teal, direct labels, legend, source." files={svgPng("maps", "nepal-choropleth-example")} />
        </Grid>
      </Section>
      <Section id="charts" title="Charts" intro="Thin marks, direct labels, one axis, the finding as the title and the source in the subtitle. All values shown are sample data.">
        <Grid cols={2}>
          <Figure src={`${G}/dataviz/chart-bar.svg`} alt="Bar chart example" files={svgPng("dataviz", "chart-bar")} />
          <Figure src={`${G}/dataviz/chart-line.svg`} alt="Line chart example" files={svgPng("dataviz", "chart-line")} />
        </Grid>
        <Figure src={`${G}/dataviz/kpi-tiles.svg`} alt="KPI tiles" files={svgPng("dataviz", "kpi-tiles")} />
      </Section>
      <Section id="avoid" title="What to avoid">
        <ul className="list">
          <li>Medical crosses, syringes as decoration, stethoscopes, hearts and pulse lines.</li>
          <li>Pastel baby clip-art, storks and rattles.</li>
          <li>Gradients, glows, drop shadows and 3D effects.</li>
          <li>More than two graphic elements in one layout.</li>
        </ul>
      </Section>
    </>
  );
}

type Icon = { name: string; label: string; category: string; keywords: string[] };

export function Icons() {
  const [q, setQ] = useState("");
  const list = useMemo(() => (assets.icons as Icon[]).filter((i) =>
    `${i.name} ${i.label} ${i.category} ${i.keywords.join(" ")}`.toLowerCase().includes(q.toLowerCase())), [q]);
  return (
    <>
      <PageHeader eyebrow="Foundations" title="Icons" lead="30 custom line icons drawn for Amakomaya’s work. The peak motif appears where it means something: roofs, pins, speech." />
      <Section id="library" title="Icon library" intro="Click an icon to download its SVG.">
        <div className="icon-tools">
          <input value={q} onChange={(e) => setQ(e.target.value)} placeholder="Filter icons: heat, visit, data…" aria-label="Filter icons" />
          <Downloads files={[{ label: "SVG sprite", href: `${G}/icons/amakomaya-icons.svg` }, { label: "icons.json", href: `${G}/icons/icons.json` },
            { label: "All graphics (zip)", href: "brand/downloads/amakomaya-graphics.zip" }]} />
        </div>
        <div className="icon-grid">
          {list.map((i) => {
            const url = `url(${asset(`${G}/icons/svg/${i.name}.svg`)})`;
            return (
              <a key={i.name} className="icon-cell" href={asset(`${G}/icons/svg/${i.name}.svg`)} download title={`Download ${i.label}`}>
                <span className="icon-img" style={{ WebkitMaskImage: url, maskImage: url }} />
                <strong>{i.label}</strong><span>{i.name}</span>
              </a>
            );
          })}
          {!list.length && <p className="muted">No icons match “{q}”.</p>}
        </div>
      </Section>
      <Section id="spec" title="Specification">
        <Table head={["Property", "Value"]} rows={[["Grid", "24 × 24 px, 2 px padding"], ["Stroke", "1.75 px, round caps and joins"],
          ["Color", "currentColor — Navy or Ink by default, Rose for active"], ["Sizes", "16, 20, 24, 32, 48 px"],
          ["Accessibility", "Pair with a text label; icon-only buttons need aria-label and a 44 px target"]]} />
        <Code>{`<svg width="24" height="24"><use href="amakomaya-icons.svg#am-counselling"/></svg>`}</Code>
      </Section>
    </>
  );
}

export function Imagery() {
  const I = `${G}/illustrations`;
  return (
    <>
      <PageHeader eyebrow="Foundations" title="Photography & illustration" lead="Real people, real places, with dignity and consent. Illustration where a photo would intrude." />
      <Section id="photography" title="Photography">
        <Table head={["Do", "Don't"]} rows={[
          ["Real mothers, families, FCHVs and midwives in Nepal", "Western stock models, staged hospital corridors"],
          ["Natural light, warm tones, eye level", "Harsh flash, cold blue grading, looking down on people"],
          ["Moments of connection: counselling, home visits, group sessions", "Suffering or fear used to provoke pity"],
          ["Women as active agents — asking, deciding, leading", "Women only as passive recipients"],
          ["Diversity of age, ethnicity, region (Himal, Pahad, Terai), ability", "One “typical” face for all of Nepal"],
          ["Technology in context: a phone in a hand", "Glowing sci-fi screens and fake data"]]} />
        <div className="callout"><strong>Consent is mandatory.</strong> Written informed consent in Nepali for every identifiable person (and a guardian for minors), a clear explanation of where images appear, the right to withdraw, and no photography during labour, examination or emergencies without explicit consent. Never pair a person’s photo with a condition they do not have.</div>
        <p className="muted">This brand book includes no photographs. Build a vetted library from Amakomaya’s own field work under these rules.</p>
      </Section>
      <Section id="illustration" title="Illustration" intro="Faceless figures whose bodies are filled peaks; a range of South Asian skin tones; flat brand colors with one Marigold accent per scene.">
        <Grid cols={2}>
          {[["mother-child", "Mother and child"], ["health-worker-visit", "Health worker visit"], ["community", "Community"],
            ["climate-care", "Climate-resilient care"], ["connected-care", "Connected care"]].map(([n, t]) => (
            <Figure key={n} src={`${I}/${n}.svg`} alt={t} caption={t} files={[{ label: "SVG", href: `${I}/${n}.svg` }, { label: "PNG", href: `${I}/png/${n}.png` }]} />
          ))}
          <div className="card">
            <h3>Rules</h3>
            <div className="skin">{["#6E4430", "#8D5A3B", "#A8714C", "#C58B62"].map((s) => <i key={s} style={{ background: s }} title={s} />)}</div>
            <ul><li>No faces, outlines or gradients.</li><li>Babies only when the message is about newborn care.</li><li>No caste or ethnic stereotypes.</li><li>Build new scenes with <code>scripts/build_illustrations.py</code>.</li></ul>
          </div>
        </Grid>
      </Section>
    </>
  );
}
