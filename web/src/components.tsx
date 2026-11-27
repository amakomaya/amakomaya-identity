import { ReactNode, useEffect, useMemo, useRef, useState } from "react";
import { Link, NavLink, useLocation, useNavigate } from "react-router-dom";
import { GROUPS, PAGES, asset, copyText } from "./site";

/* ------------------------------------------------------------------ brand mark */
export function Symbol({ size = 28, outer = "var(--logo-outer)", inner = "var(--logo-inner)" }: { size?: number; outer?: string; inner?: string }) {
  return (
    <svg width={size} height={(size * 54.67) / 53} viewBox="0 0 53 54.67" aria-hidden="true">
      <g transform="translate(-5.5 -4.83)" fill="none" strokeWidth={7} strokeLinecap="round" strokeLinejoin="round">
        <path d="M10 55L27.6 14.4Q32 4.25 36.4 14.4L54 55" stroke={outer} />
        <path d="M23.4 55L28.4 43.47Q32 35.16 35.6 43.47L40.6 55" stroke={inner} />
      </g>
    </svg>
  );
}

/* ------------------------------------------------------------------ layout */
export function Layout({ children }: { children: ReactNode }) {
  const [open, setOpen] = useState(false);
  const [search, setSearch] = useState(false);
  const loc = useLocation();
  useEffect(() => setOpen(false), [loc.pathname]);
  useEffect(() => {
    const onKey = (e: KeyboardEvent) => {
      if ((e.metaKey || e.ctrlKey) && e.key.toLowerCase() === "k") { e.preventDefault(); setSearch(true); }
      if (e.key === "/" && !(e.target instanceof HTMLInputElement || e.target instanceof HTMLTextAreaElement)) { e.preventDefault(); setSearch(true); }
    };
    window.addEventListener("keydown", onKey);
    return () => window.removeEventListener("keydown", onKey);
  }, []);
  useEffect(() => {
    const id = loc.hash.replace("#", "");
    if (id) requestAnimationFrame(() => document.getElementById(id)?.scrollIntoView({ block: "start" }));
    else window.scrollTo(0, 0);
  }, [loc.pathname, loc.hash]);

  return (
    <div className="shell">
      <a className="skip" href="#main">Skip to content</a>
      <header className="topbar">
        <button className="icon-btn menu-btn" aria-label="Open navigation" aria-expanded={open} onClick={() => setOpen(!open)}>
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><path d="M4 7h16M4 12h16M4 17h16" /></svg>
        </button>
        <Link to="/" className="brand" aria-label="Amakomaya Brand Book home">
          <img src={asset("brand/logos/primary/amakomaya-logo-primary-color.svg")} className="brand-light" alt="Amakomaya" height={28} />
          <img src={asset("brand/logos/primary/amakomaya-logo-primary-reversed.svg")} className="brand-dark" alt="" height={28} />
          <span className="brand-tag">Brand Book</span>
        </Link>
        <button className="search-btn" onClick={() => setSearch(true)} aria-label="Search guidelines">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round"><circle cx="11" cy="11" r="7" /><path d="M20 20l-3.5-3.5" /></svg>
          <span>Search guidelines</span><kbd>⌘K</kbd>
        </button>
        <ThemeToggle />
      </header>
      <aside className={`sidebar ${open ? "open" : ""}`} aria-label="Guidelines">
        <nav>
          {GROUPS.map((g) => (
            <div key={g} className="nav-group">
              <div className="nav-label">{g}</div>
              {PAGES.filter((p) => p.group === g).map((p) => (
                <NavLink key={p.path} to={p.path} end className={({ isActive }) => `nav-link ${isActive ? "active" : ""}`}>{p.title}</NavLink>
              ))}
            </div>
          ))}
          <div className="nav-foot">v1.0 · Proposed identity<br />Pending formal adoption</div>
        </nav>
      </aside>
      {open && <div className="scrim" onClick={() => setOpen(false)} />}
      <main id="main" className="main">
        {children}
        <PrevNext />
        <footer className="site-foot">
          <Symbol size={22} />
          <span>Amakomaya Brand Book · Brand assets © Amakomaya · Code MIT · Fonts SIL OFL 1.1</span>
        </footer>
      </main>
      {search && <SearchDialog onClose={() => setSearch(false)} />}
    </div>
  );
}

function ThemeToggle() {
  const [theme, setTheme] = useState<string>(() => document.documentElement.dataset.theme ||
    (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light"));
  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    try { localStorage.setItem("am-theme", theme); } catch { /* storage unavailable */ }
  }, [theme]);
  const dark = theme === "dark";
  return (
    <button className="icon-btn" aria-label={dark ? "Switch to light mode" : "Switch to dark mode"} onClick={() => setTheme(dark ? "light" : "dark")}>
      {dark
        ? <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.75" strokeLinecap="round"><circle cx="12" cy="12" r="4" /><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4" /></svg>
        : <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.75" strokeLinecap="round" strokeLinejoin="round"><path d="M20 14.5A8 8 0 0 1 9.5 4 8 8 0 1 0 20 14.5z" /></svg>}
    </button>
  );
}

function SearchDialog({ onClose }: { onClose: () => void }) {
  const [q, setQ] = useState("");
  const [sel, setSel] = useState(0);
  const nav = useNavigate();
  const input = useRef<HTMLInputElement>(null);
  useEffect(() => input.current?.focus(), []);
  const results = useMemo(() => {
    const items = PAGES.flatMap((p) => [
      { to: p.path, title: p.title, sub: p.summary, text: `${p.title} ${p.summary}` },
      ...p.sections.map((s) => ({ to: `${p.path}#${s.id}`, title: s.title, sub: p.title, text: `${s.title} ${s.keywords ?? ""} ${p.title}` })),
    ]);
    const terms = q.toLowerCase().split(/\s+/).filter(Boolean);
    if (!terms.length) return items.filter((i) => !i.to.includes("#"));
    return items.filter((i) => terms.every((t) => i.text.toLowerCase().includes(t))).slice(0, 12);
  }, [q]);
  const go = (to: string) => { nav(to); onClose(); };
  return (
    <div className="dialog-scrim" onClick={onClose}>
      <div className="dialog" role="dialog" aria-modal="true" aria-label="Search guidelines" onClick={(e) => e.stopPropagation()}>
        <input ref={input} value={q} placeholder="Search: logo, navy, Nepali, favicon, certificate…" aria-label="Search"
          onChange={(e) => { setQ(e.target.value); setSel(0); }}
          onKeyDown={(e) => {
            if (e.key === "Escape") onClose();
            if (e.key === "ArrowDown") { e.preventDefault(); setSel((s) => Math.min(s + 1, results.length - 1)); }
            if (e.key === "ArrowUp") { e.preventDefault(); setSel((s) => Math.max(s - 1, 0)); }
            if (e.key === "Enter" && results[sel]) go(results[sel].to);
          }} />
        <ul className="results" role="listbox" aria-label="Results">
          {results.map((r, i) => (
            <li key={r.to} role="option" aria-selected={i === sel}>
              <button className={i === sel ? "sel" : ""} onMouseEnter={() => setSel(i)} onClick={() => go(r.to)}>
                <strong>{r.title}</strong><span>{r.sub}</span>
              </button>
            </li>
          ))}
          {!results.length && <li className="empty">No results for “{q}”</li>}
        </ul>
        <div className="dialog-foot"><kbd>↑</kbd><kbd>↓</kbd> move · <kbd>Enter</kbd> open · <kbd>Esc</kbd> close</div>
      </div>
    </div>
  );
}

function PrevNext() {
  const loc = useLocation();
  const i = PAGES.findIndex((p) => p.path === loc.pathname);
  if (i < 0) return null;
  const prev = PAGES[i - 1], next = PAGES[i + 1];
  return (
    <nav className="prevnext" aria-label="Pages">
      {prev ? <Link to={prev.path}><small>Previous</small>{prev.title}</Link> : <span />}
      {next ? <Link to={next.path} className="next"><small>Next</small>{next.title}</Link> : <span />}
    </nav>
  );
}

/* ------------------------------------------------------------------ content blocks */
export function PageHeader({ eyebrow, title, lead }: { eyebrow: string; title: string; lead: ReactNode }) {
  return (
    <header className="page-head">
      <div className="eyebrow">{eyebrow}</div>
      <h1>{title}</h1>
      <p className="lead">{lead}</p>
    </header>
  );
}

export function Section({ id, title, intro, children }: { id: string; title: string; intro?: ReactNode; children?: ReactNode }) {
  return (
    <section id={id} className="section">
      <h2><a href={`#${id}`} className="anchor" aria-hidden="true" tabIndex={-1}>#</a>{title}</h2>
      {intro && <p className="intro">{intro}</p>}
      {children}
    </section>
  );
}

export function CopyButton({ value, label }: { value: string; label?: string }) {
  const [done, setDone] = useState(false);
  return (
    <button className="copy" onClick={async () => { if (await copyText(value)) { setDone(true); setTimeout(() => setDone(false), 1400); } }}
      aria-label={`Copy ${value}`}>
      {done ? "Copied ✓" : label ?? value}
    </button>
  );
}

export function Swatch({ name, hex, rgb, cmyk, note, dark }: { name: string; hex: string; rgb?: string; cmyk?: string; note?: string; dark?: boolean }) {
  return (
    <div className="swatch">
      <div className="chip" style={{ background: hex, color: dark ? "#fff" : "#1A1F33" }}><span>{name}</span></div>
      <div className="swatch-body">
        <div className="swatch-row"><span>HEX</span><CopyButton value={hex} /></div>
        {rgb && <div className="swatch-row"><span>RGB</span><CopyButton value={rgb} /></div>}
        {cmyk && <div className="swatch-row"><span>CMYK</span><CopyButton value={cmyk} /></div>}
        {note && <p className="swatch-note">{note}</p>}
      </div>
    </div>
  );
}

export type FileLink = { label: string; href: string };

export function Downloads({ files }: { files: FileLink[] }) {
  return (
    <div className="downloads">
      {files.map((f) => (
        <a key={f.href} href={asset(f.href)} download className="dl">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"><path d="M12 4v11M7 10l5 5 5-5M5 20h14" /></svg>
          {f.label}
        </a>
      ))}
    </div>
  );
}

export function LogoCard({ src, bg, title, note, files, height = 64 }: { src: string; bg: string; title: string; note?: string; files?: FileLink[]; height?: number }) {
  return (
    <figure className="logo-card">
      <div className="logo-stage" style={{ background: bg }}>
        <img src={asset(src)} alt={title} style={{ height }} />
      </div>
      <figcaption>
        <strong>{title}</strong>
        {note && <span>{note}</span>}
        {files && <Downloads files={files} />}
      </figcaption>
    </figure>
  );
}

export function Figure({ src, alt, caption, bg, files }: { src: string; alt: string; caption?: ReactNode; bg?: string; files?: FileLink[] }) {
  return (
    <figure className="figure">
      <div className="figure-img" style={bg ? { background: bg } : undefined}>
        <img src={asset(src)} alt={alt} loading="lazy" />
      </div>
      {(caption || files) && <figcaption>{caption && <span>{caption}</span>}{files && <Downloads files={files} />}</figcaption>}
    </figure>
  );
}

export function DoDont({ kind, children, caption }: { kind: "do" | "dont"; children: ReactNode; caption: string }) {
  return (
    <figure className={`dodont ${kind}`}>
      <div className="dodont-stage">{children}</div>
      <figcaption><span className="badge">{kind === "do" ? "✓ Do" : "✕ Don't"}</span>{caption}</figcaption>
    </figure>
  );
}

export function Code({ children }: { children: string }) {
  return (
    <div className="code">
      <pre><code>{children}</code></pre>
      <CopyButton value={children} label="Copy" />
    </div>
  );
}

export function Grid({ cols = 3, children }: { cols?: number; children: ReactNode }) {
  return <div className={`grid grid-${cols}`}>{children}</div>;
}

export function Table({ head, rows }: { head: string[]; rows: ReactNode[][] }) {
  return (
    <div className="table-wrap">
      <table>
        <thead><tr>{head.map((h) => <th key={h}>{h}</th>)}</tr></thead>
        <tbody>{rows.map((r, i) => <tr key={i}>{r.map((c, j) => <td key={j}>{c}</td>)}</tr>)}</tbody>
      </table>
    </div>
  );
}
