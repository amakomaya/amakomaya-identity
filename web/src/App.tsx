import { HashRouter, Link, Route, Routes } from "react-router-dom";
import { Layout, PageHeader } from "./components";
import { Digital, DownloadsPage, Print, Templates } from "./pages/Applications";
import { Colors, Graphics, Icons, Imagery, Typography } from "./pages/Foundations";
import { Logo, LogoUsage, LogoVariations } from "./pages/LogoPages";
import Overview from "./pages/Overview";

// Hash routing keeps every page linkable on any static host without server rewrites.
export default function App() {
  return (
    <HashRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Overview />} />
          <Route path="/logo" element={<Logo />} />
          <Route path="/logo-variations" element={<LogoVariations />} />
          <Route path="/logo-usage" element={<LogoUsage />} />
          <Route path="/colors" element={<Colors />} />
          <Route path="/typography" element={<Typography />} />
          <Route path="/graphics" element={<Graphics />} />
          <Route path="/icons" element={<Icons />} />
          <Route path="/imagery" element={<Imagery />} />
          <Route path="/digital" element={<Digital />} />
          <Route path="/print" element={<Print />} />
          <Route path="/templates" element={<Templates />} />
          <Route path="/downloads" element={<DownloadsPage />} />
          <Route path="*" element={<><PageHeader eyebrow="404" title="Page not found" lead="This page doesn’t exist." /><Link to="/" className="btn primary">Back to overview</Link></>} />
        </Routes>
      </Layout>
    </HashRouter>
  );
}
