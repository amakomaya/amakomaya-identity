// Page registry: drives the sidebar, previous/next links and the search index.
export type Section = { id: string; title: string; keywords?: string };
export type Page = { path: string; title: string; group: string; summary: string; sections: Section[] };

export const PAGES: Page[] = [
  {
    path: "/", title: "Overview", group: "Brand", summary: "Who we are, the brand idea, personality and voice.",
    sections: [
      { id: "idea", title: "Brand idea", keywords: "shelter that connects mission purpose" },
      { id: "personality", title: "Personality", keywords: "warm trustworthy grounded modern inclusive" },
      { id: "voice", title: "Voice and tone", keywords: "writing copy language nepali plain" },
      { id: "naming", title: "Naming", keywords: "spelling aamakomaya amakomaya आमाको माया legal name" },
      { id: "system", title: "The system at a glance" },
    ],
  },
  {
    path: "/logo", title: "Logo", group: "Logo", summary: "The Two Peaks symbol, its meaning and construction.",
    sections: [
      { id: "symbol", title: "The symbol", keywords: "two peaks mother child himalaya meaning" },
      { id: "construction", title: "Construction", keywords: "grid stroke geometry" },
      { id: "wordmark", title: "Wordmark", keywords: "mukta bold lowercase devanagari" },
      { id: "clear-space", title: "Clear space", keywords: "margin padding exclusion zone" },
      { id: "minimum-size", title: "Minimum size", keywords: "smallest pixels mm" },
    ],
  },
  {
    path: "/logo-variations", title: "Logo variations", group: "Logo",
    summary: "Primary, secondary, vertical, symbol, color versions, favicon, app and social icons.",
    sections: [
      { id: "lockups", title: "Lockups", keywords: "primary secondary horizontal vertical bilingual symbol icon" },
      { id: "colors", title: "Color versions", keywords: "reversed monochrome black white navy dark background" },
      { id: "favicon", title: "Favicon", keywords: "browser tab ico" },
      { id: "app-icon", title: "App icon", keywords: "ios android adaptive play store" },
      { id: "social", title: "Social profile icon", keywords: "avatar facebook linkedin profile" },
    ],
  },
  {
    path: "/logo-usage", title: "Logo usage", group: "Logo", summary: "Backgrounds, misuse, co-branding and placement.",
    sections: [
      { id: "backgrounds", title: "Backgrounds", keywords: "photo dark light contrast" },
      { id: "dont", title: "Don'ts", keywords: "misuse stretch recolor shadow rotate wrong restrictions" },
      { id: "cobranding", title: "Co-branding", keywords: "partner logos government" },
      { id: "placement", title: "Placement", keywords: "corner position" },
    ],
  },
  {
    path: "/colors", title: "Colors", group: "Foundations", summary: "Palette, scales, functional colors and accessible pairings.",
    sections: [
      { id: "primary", title: "Primary colors", keywords: "navy rose blush hex rgb cmyk" },
      { id: "secondary", title: "Secondary and accent", keywords: "teal marigold sky clay" },
      { id: "neutrals", title: "Neutrals and backgrounds", keywords: "cream ink grey text" },
      { id: "functional", title: "Functional colors", keywords: "success warning error info status" },
      { id: "scales", title: "Tints and shades", keywords: "50 100 900 scale light dark variations" },
      { id: "contrast", title: "Accessibility", keywords: "wcag contrast aa aaa" },
      { id: "dataviz", title: "Data visualization palette", keywords: "charts categorical colorblind" },
      { id: "proportion", title: "Proportion" },
    ],
  },
  {
    path: "/typography", title: "Typography", group: "Foundations", summary: "Mukta, Noto Serif and Inter for Nepali and English.",
    sections: [
      { id: "typefaces", title: "Typefaces", keywords: "mukta inter noto serif fonts license ofl" },
      { id: "hierarchy", title: "Hierarchy", keywords: "heading h1 h2 body size scale" },
      { id: "nepali", title: "Nepali typography", keywords: "devanagari नेपाली line height matra" },
      { id: "numbers", title: "Numbers and data", keywords: "tabular figures dashboard" },
      { id: "web", title: "Using the fonts", keywords: "google fonts css install" },
    ],
  },
  {
    path: "/graphics", title: "Graphic elements", group: "Foundations", summary: "Supergraphics, patterns, shapes, maps and chart style.",
    sections: [
      { id: "nested-peaks", title: "Nested peaks", keywords: "supergraphic" },
      { id: "patterns", title: "Patterns", keywords: "himal weave dhaka community network" },
      { id: "shapes", title: "Shapes", keywords: "organic seed ridges peak frame" },
      { id: "maps", title: "Maps", keywords: "nepal provinces dotted choropleth geography" },
      { id: "charts", title: "Charts", keywords: "data visualization bar line kpi" },
      { id: "avoid", title: "What to avoid", keywords: "cross heart syringe stock" },
    ],
  },
  {
    path: "/icons", title: "Icons", group: "Foundations", summary: "30 custom 24 px line icons.",
    sections: [
      { id: "library", title: "Icon library", keywords: "svg download search" },
      { id: "spec", title: "Specification", keywords: "grid stroke size" },
    ],
  },
  {
    path: "/imagery", title: "Photography & illustration", group: "Foundations",
    summary: "Dignified, consented photography and faceless flat illustration.",
    sections: [
      { id: "photography", title: "Photography", keywords: "photo consent safeguarding" },
      { id: "illustration", title: "Illustration", keywords: "figures skin tones flat" },
    ],
  },
  {
    path: "/digital", title: "Digital applications", group: "Applications",
    summary: "Website, app, dashboard, login, email signature and social media.",
    sections: [
      { id: "website", title: "Website", keywords: "header footer hero" },
      { id: "app", title: "Mobile app", keywords: "splash login home app icon" },
      { id: "dashboard", title: "Dashboard", keywords: "dhis2 analytics" },
      { id: "login", title: "Login screen", keywords: "portal sign in" },
      { id: "report", title: "Digital report cover", keywords: "pdf annual report" },
      { id: "email", title: "Email signature", keywords: "outlook gmail" },
      { id: "social", title: "Social media", keywords: "facebook linkedin post campaign announcement impact" },
    ],
  },
  {
    path: "/print", title: "Print applications", group: "Applications", summary: "Stationery, reports, certificates and event material.",
    sections: [
      { id: "stationery", title: "Stationery", keywords: "letterhead business card document" },
      { id: "reports", title: "Reports and presentations", keywords: "a4 cover slide" },
      { id: "events", title: "Certificates and events", keywords: "certificate roll-up banner" },
      { id: "production", title: "Print production", keywords: "cmyk bleed pdf" },
    ],
  },
  {
    path: "/templates", title: "Templates", group: "Applications", summary: "Programme identities and every editable template.",
    sections: [
      { id: "programs", title: "Programme identities", keywords: "rmnch campaign community climate partnership" },
      { id: "all", title: "All templates", keywords: "svg editable download" },
      { id: "how", title: "How to edit", keywords: "figma illustrator inkscape canva powerpoint" },
    ],
  },
  {
    path: "/downloads", title: "Downloads", group: "Resources", summary: "Logo, graphics, templates, tokens and font packages.",
    sections: [
      { id: "packages", title: "Packages", keywords: "zip brand kit" },
      { id: "tokens", title: "Design tokens", keywords: "json css variables developers" },
      { id: "files", title: "All files", keywords: "svg png" },
      { id: "licenses", title: "Licenses", keywords: "ofl mit cc by" },
    ],
  },
];

export const GROUPS = ["Brand", "Logo", "Foundations", "Applications", "Resources"];

export const asset = (p: string) => `${import.meta.env.BASE_URL}${p.replace(/^\//, "")}`;

export async function copyText(text: string): Promise<boolean> {
  try {
    await navigator.clipboard.writeText(text);
    return true;
  } catch {
    const ta = document.createElement("textarea");
    ta.value = text;
    ta.style.position = "fixed";
    ta.style.opacity = "0";
    document.body.appendChild(ta);
    ta.select();
    const ok = document.execCommand("copy");
    ta.remove();
    return ok;
  }
}
