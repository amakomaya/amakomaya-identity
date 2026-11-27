import { DoDont, Downloads, Figure, Grid, LogoCard, PageHeader, Section, Table } from "../components";
import { asset } from "../site";

const L = "brand/logos";
const VARIANTS = [
  { key: "color", label: "Full color", bg: "#FFFFFF", note: "Default on white, cream and light tints." },
  { key: "reversed", label: "Reversed", bg: "#002B5C", note: "On Ama Navy and dark brand backgrounds." },
  { key: "navy", label: "Monochrome navy", bg: "#F6F4F0", note: "Single-color print and embossing." },
  { key: "black", label: "Monochrome black", bg: "#FFFFFF", note: "Black-only print, newspapers, stamps." },
  { key: "white", label: "Monochrome white", bg: "#1A1F33", note: "Dark single colors and photography." },
];
const LAYOUTS = [
  { dir: "primary", stem: "amakomaya-logo-primary", title: "Primary logo", note: "Horizontal. The default for almost everything.", widths: [400, 1200, 2400], h: 56 },
  { dir: "secondary", stem: "amakomaya-logo-secondary", title: "Secondary logo — bilingual", note: "Horizontal with आमाको माया. For Nepal-facing material.", widths: [400, 1200, 2400], h: 60 },
  { dir: "vertical", stem: "amakomaya-logo-vertical", title: "Vertical logo", note: "Square and narrow spaces: posters, splash screens.", widths: [300, 900, 1800], h: 96 },
  { dir: "vertical-bilingual", stem: "amakomaya-logo-vertical-bilingual", title: "Vertical bilingual logo", note: "Banners, certificates, signage in Nepal.", widths: [300, 900, 1800], h: 116 },
  { dir: "symbol", stem: "amakomaya-symbol", title: "Symbol (icon only)", note: "App icons, avatars, small spaces where the name is visible.", widths: [256, 512, 1024], h: 76 },
];

const files = (dir: string, stem: string, v: string, widths: number[]) => [
  { label: "SVG", href: `${L}/${dir}/${stem}-${v}.svg` },
  ...widths.map((w) => ({ label: `PNG ${w}`, href: `${L}/${dir}/png/${stem}-${v}-${w}.png` })),
];

export function Logo() {
  return (
    <>
      <PageHeader eyebrow="Logo" title="The Two Peaks"
        lead="A larger peak shelters a smaller one. It is the mother and her child, the A of Amakomaya and Ama, and the Himalaya that frames every Nepali horizon." />
      <div className="logo-hero">
        <img src={asset(`${L}/primary/amakomaya-logo-primary-color.svg`)} alt="Amakomaya primary logo" />
      </div>
      <Section id="symbol" title="The symbol">
        <Grid cols={2}>
          <div className="logo-stage big" style={{ background: "#F6F4F0" }}>
            <img src={asset(`${L}/symbol/amakomaya-symbol-color.svg`)} alt="Amakomaya symbol" style={{ height: 180 }} />
          </div>
          <div>
            <Table head={["Element", "Meaning"]} rows={[
              [<strong key="1">Outer peak · Ama Navy</strong>, "The mother · the A of Amakomaya and Ama · the Himalaya"],
              [<strong key="2">Inner peak · Maya Rose</strong>, "The child she shelters · growth and hope"],
              [<strong key="3">Parallel legs</strong>, "Mother and child moving in the same direction — continuity of care"],
              [<strong key="4">Round monoline stroke</strong>, "Human warmth; continuity with Amakomaya’s previous A mark"],
            ]} />
            <p className="muted">The symbol evolves Amakomaya’s existing navy A with a rose cradle. The cradle read as a smiling face at small sizes, so the child became a second peak.</p>
          </div>
        </Grid>
      </Section>
      <Section id="construction" title="Construction"
        intro="Drawn on a 64-unit grid with a 7-unit round stroke. Each inner leg runs exactly parallel to its outer leg (slope 0.4335). Never redraw the symbol; use the master files.">
        <Figure src={`${L}/guides/symbol-construction.svg`} alt="Symbol construction grid" bg="#fff"
          files={[{ label: "Construction SVG", href: `${L}/guides/symbol-construction.svg` }]} />
      </Section>
      <Section id="wordmark" title="Wordmark"
        intro="Lowercase amakomaya, outlined from Mukta Bold with −1% tracking. The bilingual lockup adds आमाको माया in Mukta SemiBold, set so its foot aligns with the symbol’s base. Never retype the wordmark.">
        <Grid cols={2}>
          <LogoCard src={`${L}/primary/amakomaya-logo-primary-color.svg`} bg="#fff" title="English" height={52} />
          <LogoCard src={`${L}/secondary/amakomaya-logo-secondary-color.svg`} bg="#fff" title="Bilingual" height={56} />
        </Grid>
      </Section>
      <Section id="clear-space" title="Clear space"
        intro="x = one quarter of the symbol’s height. Keep at least 1x free of text, edges and other graphics on every side.">
        <Figure src={`${L}/guides/clear-space.svg`} alt="Logo clear space diagram" bg="#FBF9F6" />
      </Section>
      <Section id="minimum-size" title="Minimum size">
        <Figure src={`${L}/guides/minimum-size.svg`} alt="Minimum logo sizes at 1:1" bg="#fff" />
        <Table head={["Logo", "Digital", "Print"]} rows={[
          ["Symbol", "16 px", "6 mm"], ["Vertical", "64 px wide", "18 mm wide"], ["Primary", "96 px wide", "25 mm wide"],
          ["Secondary (bilingual)", "140 px wide", "35 mm wide"]]} />
      </Section>
    </>
  );
}

export function LogoVariations() {
  return (
    <>
      <PageHeader eyebrow="Logo" title="Logo variations"
        lead="Five lockups, each in five color versions, plus favicons, app icons and social profile images. Every file is a clean, editable SVG with transparent PNG exports." />
      <Section id="lockups" title="Lockups">
        <div className="stack">
          {LAYOUTS.map((l) => (
            <LogoCard key={l.dir} src={`${L}/${l.dir}/${l.stem}-color.svg`} bg="#fff" title={l.title} note={l.note} height={l.h}
              files={files(l.dir, l.stem, "color", l.widths)} />
          ))}
        </div>
      </Section>
      <Section id="colors" title="Color versions" intro="Choose the version by background. Full color is always preferred when contrast allows.">
        {[LAYOUTS[0], LAYOUTS[1], LAYOUTS[4]].map((l) => (
          <div key={l.dir} className="variant-block">
            <h3>{l.title}</h3>
            <Grid cols={3}>
              {VARIANTS.map((v) => (
                <LogoCard key={v.key} src={`${L}/${l.dir}/${l.stem}-${v.key}.svg`} bg={v.bg} title={v.label} note={v.note}
                  height={l.dir === "symbol" ? 56 : 34} files={files(l.dir, l.stem, v.key, l.widths)} />
              ))}
            </Grid>
          </div>
        ))}
        <p className="muted">Vertical lockups come in the same five versions — see Downloads.</p>
      </Section>
      <Section id="favicon" title="Favicon" intro="A navy tile with the reversed symbol stays legible on light and dark browser chrome.">
        <div className="favicon-row">
          {[16, 32, 48].map((s) => (
            <div key={s} className="fav"><img src={asset(`${L}/favicon/favicon-${s}.png`)} alt={`Favicon ${s}px`} width={s} height={s} /><span>{s}px</span></div>
          ))}
          <div className="fav"><img src={asset(`${L}/favicon/apple-touch-icon.png`)} alt="Apple touch icon" width={90} height={90} style={{ borderRadius: 20 }} /><span>180px touch icon</span></div>
          <div className="browser-mock"><div className="tab"><img src={asset(`${L}/favicon/favicon.svg`)} alt="" width={16} height={16} />Amakomaya</div></div>
        </div>
        <Downloads files={[{ label: "favicon.svg", href: `${L}/favicon/favicon.svg` }, { label: "favicon.ico", href: `${L}/favicon/favicon.ico` },
          { label: "site.webmanifest", href: `${L}/favicon/site.webmanifest` }, { label: "Install guide", href: `${L}/favicon/README.md` }]} />
      </Section>
      <Section id="app-icon" title="App icon" intro="Submit the full-bleed square; iOS and Android apply their own masks. Android adaptive layers keep the symbol inside the 66 dp safe zone.">
        <Grid cols={3}>
          {[["app-icon-navy", "Navy (default)"], ["app-icon-light", "Light"], ["app-icon-rose", "Rose (campaigns)"]].map(([n, t]) => (
            <figure key={n} className="app-icon">
              <img src={asset(`${L}/app-icon/${n}-512.png`)} alt={`${t} app icon`} />
              <figcaption><strong>{t}</strong><Downloads files={[{ label: "SVG", href: `${L}/app-icon/${n}.svg` }, { label: "PNG 1024", href: `${L}/app-icon/${n}-1024.png` }]} /></figcaption>
            </figure>
          ))}
        </Grid>
        <Downloads files={[{ label: "Android foreground", href: `${L}/app-icon/android/ic_launcher_foreground.svg` },
          { label: "Android background", href: `${L}/app-icon/android/ic_launcher_background.svg` },
          { label: "Android monochrome", href: `${L}/app-icon/android/ic_launcher_monochrome.svg` }]} />
      </Section>
      <Section id="social" title="Social profile icon" intro="Circle-safe: the symbol fills half the square, so nothing is cropped by circular avatars.">
        <div className="social-row">
          {["navy", "cream", "rose"].map((n) => (
            <figure key={n}>
              <img src={asset(`${L}/social/social-profile-${n}-800.png`)} alt={`${n} social profile image`} />
              <Downloads files={[{ label: "PNG 800", href: `${L}/social/social-profile-${n}-800.png` }, { label: "SVG", href: `${L}/social/social-profile-${n}.svg` }]} />
            </figure>
          ))}
        </div>
      </Section>
    </>
  );
}

const PRIMARY = `${L}/primary/amakomaya-logo-primary-color.svg`;
const SYMBOL = `${L}/symbol/amakomaya-symbol-color.svg`;

export function LogoUsage() {
  return (
    <>
      <PageHeader eyebrow="Logo" title="Logo usage and restrictions"
        lead="Consistency builds trust. Use the official files as supplied, on backgrounds that give them room and contrast." />
      <Section id="backgrounds" title="Backgrounds">
        <Grid cols={2}>
          <DoDont kind="do" caption="Full color on white or cream."><img src={asset(PRIMARY)} alt="" /></DoDont>
          <DoDont kind="do" caption="Reversed on Ama Navy."><div className="fill" style={{ background: "#002B5C" }}><img src={asset(`${L}/primary/amakomaya-logo-primary-reversed.svg`)} alt="" /></div></DoDont>
          <DoDont kind="do" caption="White version on calm, dark imagery."><div className="fill photo-dark"><img src={asset(`${L}/primary/amakomaya-logo-primary-white.svg`)} alt="" /></div></DoDont>
          <DoDont kind="dont" caption="Full color on navy or other dark colors."><div className="fill" style={{ background: "#002B5C" }}><img src={asset(PRIMARY)} alt="" /></div></DoDont>
        </Grid>
      </Section>
      <Section id="dont" title="Don'ts" intro="Each example below is the real logo file, misused. Never do any of these.">
        <Grid cols={3}>
          <DoDont kind="dont" caption="Don't stretch or squash."><img src={asset(PRIMARY)} alt="" style={{ transform: "scaleX(1.45)" }} /></DoDont>
          <DoDont kind="dont" caption="Don't recolor the logo."><img src={asset(PRIMARY)} alt="" style={{ filter: "hue-rotate(130deg) saturate(1.4)" }} /></DoDont>
          <DoDont kind="dont" caption="Don't rotate."><img src={asset(PRIMARY)} alt="" style={{ transform: "rotate(-12deg)" }} /></DoDont>
          <DoDont kind="dont" caption="Don't add shadows, glows or effects."><img src={asset(PRIMARY)} alt="" style={{ filter: "drop-shadow(4px 6px 3px rgba(0,0,0,.45))" }} /></DoDont>
          <DoDont kind="dont" caption="Don't place it on busy backgrounds.">
            <div className="fill" style={{ backgroundImage: `url(${asset("brand/graphics/patterns/pattern-dhaka.svg")})`, backgroundSize: "cover" }}><img src={asset(PRIMARY)} alt="" /></div>
          </DoDont>
          <DoDont kind="dont" caption="Don't rearrange the symbol and wordmark.">
            <div className="rearranged"><span className="fake-word">amakomaya</span><img src={asset(SYMBOL)} alt="" /></div>
          </DoDont>
          <DoDont kind="dont" caption="Don't retype the name in another font or in capitals.">
            <div className="rearranged"><img src={asset(SYMBOL)} alt="" /><span className="fake-word caps">AMAKOMAYA</span></div>
          </DoDont>
          <DoDont kind="dont" caption="Don't misspell it — never “Aamakomaya”.">
            <div className="rearranged"><img src={asset(SYMBOL)} alt="" /><span className="fake-word mukta">aamakomaya</span></div>
          </DoDont>
          <DoDont kind="dont" caption="Don't add crosses, hearts, taglines or other shapes.">
            <div className="rearranged"><img src={asset(PRIMARY)} alt="" style={{ height: 34 }} /><span className="fake-cross">✚ ♥</span></div>
          </DoDont>
        </Grid>
        <p className="muted">Also never: swap the peak colors, outline the logo, or use the legacy red logo for new material.</p>
      </Section>
      <Section id="cobranding" title="Co-branding" intro="Partner logos share a baseline, separated by 1x clear space and a hairline divider. Match them by the visual height of the wordmark.">
        <div className="cobrand">
          <img src={asset(PRIMARY)} alt="Amakomaya" />
          <span className="divider" />
          <div className="partner">Partner logo</div>
          <span className="divider" />
          <div className="partner">Government logo</div>
        </div>
        <ul className="list">
          <li>When Amakomaya leads, it comes first (left or top). For government-led work, follow the government’s order.</li>
          <li>Use the monochrome version if any partner logo is monochrome.</li>
          <li>Never merge the symbol with a partner’s mark or create joint logos.</li>
        </ul>
      </Section>
      <Section id="placement" title="Placement">
        <ul className="list">
          <li>Top-left for websites, apps, documents and reports; bottom-left or bottom-right for social posts and posters.</li>
          <li>Align the logo to the layout margin. Covers and certificates may center it.</li>
          <li>One logo per surface. Don’t repeat it as a pattern.</li>
        </ul>
      </Section>
    </>
  );
}
