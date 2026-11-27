import { Link } from "react-router-dom";
import assets from "../generated/assets.json";
import { Code, Downloads, Figure, Grid, PageHeader, Section, Table } from "../components";
import { asset } from "../site";

const T = "brand/templates";
const tpl = (group: string, name: string) => [{ label: "SVG", href: `${T}/${group}/${name}.svg` }, { label: "PNG", href: `${T}/${group}/png/${name}.png` }];
const shot = (group: string, name: string) => `${T}/${group}/png/${name}.png`;

export function Digital() {
  return (
    <>
      <PageHeader eyebrow="Applications" title="Digital applications"
        lead="White canvas, navy structure, rose for the action that matters. The same system runs from the website to a health worker’s dashboard." />
      <Section id="website" title="Website" intro="Primary logo top-left, sentence-case navigation, a bilingual hero and a navy footer with the bilingual reversed logo.">
        <Figure src={shot("digital", "website-header-footer")} alt="Website header, hero and footer" files={tpl("digital", "website-header-footer")} />
      </Section>
      <Section id="app" title="Mobile app" intro="Splash with the vertical bilingual logo on navy and nested peaks; login and home screens in Nepali first.">
        <Figure src={shot("digital", "mobile-app")} alt="Mobile app splash, login and home screens" files={tpl("digital", "mobile-app")} />
        <div className="inline-icons">
          <img src={asset("brand/logos/app-icon/app-icon-preview-rounded-512.png")} alt="App icon on a home screen" />
          <p>App icon: navy tile, reversed symbol. Store-ready files are under <Link to="/logo-variations#app-icon">Logo variations</Link>.</p>
        </div>
      </Section>
      <Section id="dashboard" title="Dashboard" intro="Navy sidebar, white cards, Inter with tabular figures, the validated chart palette and functional colors only for status.">
        <Figure src={shot("digital", "dashboard")} alt="Dashboard identity" files={tpl("digital", "dashboard")} />
      </Section>
      <Section id="login" title="Login screen">
        <Figure src={shot("digital", "login-screen")} alt="Health worker portal login screen" files={tpl("digital", "login-screen")} />
      </Section>
      <Section id="report" title="Digital report cover">
        <div className="narrow"><Figure src={shot("digital", "digital-report-cover")} alt="Digital report cover" files={tpl("digital", "digital-report-cover")} /></div>
      </Section>
      <Section id="email" title="Email signature" intro="Use the HTML version: tables and inline styles survive Gmail and Outlook. Host the symbol PNG on amakomaya.com.">
        <Figure src={shot("digital", "email-signature")} alt="Email signature" bg="#fff"
          files={[...tpl("digital", "email-signature"), { label: "HTML", href: `${T}/digital/email-signature.html` }]} />
      </Section>
      <Section id="social" title="Social media" intro="One message per post, bilingual where possible, no more than two brand colors plus white.">
        <Figure src={shot("social", "facebook-cover")} alt="Facebook cover" caption="Facebook cover · 1640 × 624" files={tpl("social", "facebook-cover")} />
        <Figure src={shot("social", "linkedin-banner")} alt="LinkedIn banner" caption="LinkedIn banner · 1584 × 396" files={tpl("social", "linkedin-banner")} />
        <Grid cols={3}>
          <Figure src={shot("social", "post-impact-statistic")} alt="Impact statistic post" caption="Impact statistic · 1080²" files={tpl("social", "post-impact-statistic")} />
          <Figure src={shot("social", "post-announcement")} alt="Announcement post" caption="Announcement · 1080²" files={tpl("social", "post-announcement")} />
          <Figure src={shot("social", "post-campaign")} alt="Campaign post" caption="Campaign · 1080 × 1350" files={tpl("social", "post-campaign")} />
        </Grid>
      </Section>
    </>
  );
}

export function Print() {
  return (
    <>
      <PageHeader eyebrow="Applications" title="Print applications" lead="Calm, generous layouts on cream and white. Navy for structure, rose for a single accent." />
      <Section id="stationery" title="Stationery">
        <Grid cols={2}>
          <Figure src={shot("print", "letterhead-a4")} alt="Letterhead" caption="Letterhead · A4" files={tpl("print", "letterhead-a4")} />
          <Figure src={shot("print", "document-template-a4")} alt="Official document template" caption="Official document · A4" files={tpl("print", "document-template-a4")} />
        </Grid>
        <Figure src={shot("print", "business-card")} alt="Business card front and back" caption="Business card · 85 × 55 mm" files={tpl("print", "business-card")} />
      </Section>
      <Section id="reports" title="Reports and presentations">
        <Grid cols={2}>
          <Figure src={shot("print", "report-cover-a4")} alt="A4 report cover" caption="Report cover · A4" files={tpl("print", "report-cover-a4")} />
          <Figure src={shot("digital", "digital-report-cover")} alt="Annual report cover" caption="Annual report cover" files={tpl("digital", "digital-report-cover")} />
        </Grid>
        <Figure src={shot("print", "presentation-cover")} alt="Presentation cover" caption="Presentation cover · 16:9" files={tpl("print", "presentation-cover")} />
      </Section>
      <Section id="events" title="Certificates and events">
        <Grid cols={2}>
          <Figure src={shot("print", "certificate-a4-landscape")} alt="Certificate" caption="Certificate · A4 landscape" files={tpl("print", "certificate-a4-landscape")} />
          <div className="narrow"><Figure src={shot("print", "event-banner-rollup")} alt="Event roll-up banner" caption="Roll-up banner · 850 × 2000 mm" files={tpl("print", "event-banner-rollup")} /></div>
        </Grid>
      </Section>
      <Section id="production" title="Print production">
        <ul className="list">
          <li>Export PDF/X-4 with 3 mm bleed and crop marks.</li>
          <li>Convert to the printer’s CMYK profile; proof Ama Navy and Maya Rose on the actual paper.</li>
          <li>Use the monochrome navy or black logo for one-color jobs, embroidery and embossing.</li>
          <li>Minimum logo width 25 mm (primary), 6 mm (symbol).</li>
        </ul>
      </Section>
    </>
  );
}

type Pkg = { name: string; path: string; files: number; bytes: number };
const PROGRAMS = [
  ["rmnch-program", "RMNCH Programme", "Ama Navy"], ["maternal-health-campaign", "Safe Motherhood Campaign", "Maya Rose"],
  ["community-health-communication", "Community Health Communication", "Marigold"], ["climate-resilient-care", "Climate-Resilient Pregnancy Care", "Himal Teal"],
];

export function Templates() {
  const editable = assets.templates.filter((f) => f.endsWith(".svg") || f.endsWith(".html"));
  return (
    <>
      <PageHeader eyebrow="Applications" title="Templates" lead="Editable SVG templates with live text and outlined logos. Programmes share one system; each owns one lead color." />
      <Section id="programs" title="Programme identities" intro="Endorsed structure: the programme name leads in Mukta and the Amakomaya logo endorses it. Never create a separate programme logo.">
        <Grid cols={4}>
          {PROGRAMS.map(([n, t, c]) => <Figure key={n} src={shot("programs", n)} alt={t} caption={`${t} · ${c}`} files={tpl("programs", n)} />)}
        </Grid>
        <Grid cols={2}>
          <Figure src={shot("programs", "innovation-partnership-title")} alt="Partnership presentation title slide" caption="Innovation & partnership — title" files={tpl("programs", "innovation-partnership-title")} />
          <Figure src={shot("programs", "innovation-partnership-content")} alt="Partnership presentation content slide" caption="Innovation & partnership — content" files={tpl("programs", "innovation-partnership-content")} />
        </Grid>
      </Section>
      <Section id="all" title="All templates">
        <Table head={["Group", "Editable files"]} rows={["digital", "social", "print", "programs"].map((g) => [
          <strong key={g}>{g}</strong>,
          <Downloads key={`${g}-f`} files={editable.filter((f) => f.startsWith(`${T}/${g}/`)).map((f) => ({ label: f.split("/").pop() ?? f, href: f }))} />,
        ])} />
        <Downloads files={[{ label: "All templates (zip)", href: "brand/downloads/amakomaya-templates.zip" }]} />
      </Section>
      <Section id="how" title="How to edit">
        <ol className="list">
          <li>Install the fonts from the fonts package (Mukta, Inter, Noto Serif, Noto Serif Devanagari).</li>
          <li>Open the SVG in Figma, Illustrator, Inkscape or Affinity. Text stays editable; logos are locked vectors.</li>
          <li>Replace sample names, numbers and dates. Keep the source line on every statistic.</li>
          <li>For PowerPoint, Word or Canva, place the SVG or PNG as a guide and set live text in Mukta.</li>
        </ol>
      </Section>
    </>
  );
}

const size = (b: number) => (b > 1e6 ? `${(b / 1e6).toFixed(1)} MB` : `${Math.round(b / 1e3)} KB`);
const DESCR: Record<string, string> = {
  "amakomaya-brand-kit.zip": "Everything: logos, graphics, templates, tokens, fonts and guidelines.",
  "amakomaya-logos.zip": "All lockups and color versions (SVG + PNG), favicon, app and social icons.",
  "amakomaya-graphics.zip": "Patterns, shapes, maps, icons, illustrations and chart styles.",
  "amakomaya-templates.zip": "Digital, social, print and programme templates.",
  "amakomaya-tokens.zip": "tokens.json, CSS variables and application UI tokens.",
  "amakomaya-fonts.zip": "Mukta, Inter, Noto Serif and Noto Serif Devanagari with licenses.",
};

export function DownloadsPage() {
  const pkgs = (assets.packages as Pkg[]).slice().sort((a, b) => Number(b.name.includes("brand-kit")) - Number(a.name.includes("brand-kit")));
  const groups: [string, string[]][] = [["Logos", assets.logos], ["Graphics", assets.graphics], ["Templates", assets.templates], ["Tokens", assets.tokens]];
  return (
    <>
      <PageHeader eyebrow="Resources" title="Downloads" lead="Official files only. Please don’t recreate or edit the logo — download it here." />
      <Section id="packages" title="Packages">
        <div className="packages">
          {pkgs.map((p) => (
            <a key={p.name} className={`package ${p.name.includes("brand-kit") ? "featured" : ""}`} href={asset(p.path)} download>
              <strong>{p.name}</strong>
              <span>{DESCR[p.name]}</span>
              <em>{p.files} files · {size(p.bytes)}</em>
            </a>
          ))}
        </div>
      </Section>
      <Section id="tokens" title="Design tokens" intro="Brand identity tokens and application UI tokens are separate. Brand tokens never change per product.">
        <Downloads files={[{ label: "tokens.json", href: "brand/tokens/tokens.json" }, { label: "brand.css", href: "brand/tokens/css/brand.css" },
          { label: "colors.css", href: "brand/tokens/css/colors.css" }, { label: "typography.css", href: "brand/tokens/css/typography.css" },
          { label: "spacing.css", href: "brand/tokens/css/spacing.css" }, { label: "ui-tokens.json", href: "brand/tokens/ui/ui-tokens.json" },
          { label: "ui.css", href: "brand/tokens/ui/ui.css" }, { label: "contrast-report.json", href: "brand/tokens/contrast-report.json" }]} />
        <Code>{`<link rel="stylesheet" href="tokens/css/brand.css">
<link rel="stylesheet" href="tokens/ui/ui.css">

.cta { background: var(--am-ui-action-accent); color: var(--am-ui-action-accentText); }
h1   { font-family: var(--am-font-brand); color: var(--am-navy); }`}</Code>
      </Section>
      <Section id="files" title="All files">
        {groups.map(([name, list]) => (
          <details key={name} className="file-list">
            <summary>{name} <span className="muted">({list.length} files)</span></summary>
            <ul>{list.map((f) => <li key={f}><a href={asset(f)} download>{f.replace("brand/", "")}</a></li>)}</ul>
          </details>
        ))}
      </Section>
      <Section id="licenses" title="Licenses">
        <Table head={["Material", "License"]} rows={[
          ["Amakomaya logos, graphics, illustrations, templates", "© Amakomaya — use only to represent Amakomaya, per these guidelines"],
          ["Build scripts, tokens, website code", "MIT"],
          ["Mukta, Inter, Noto Serif, Noto Serif Devanagari", <a key="ofl" href={asset("brand/fonts/README.md")}>SIL Open Font License 1.1</a>],
          ["Nepal boundaries in maps", "geoBoundaries / Survey Department of Nepal — CC BY 3.0 IGO"]]} />
      </Section>
    </>
  );
}
