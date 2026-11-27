import { Link } from "react-router-dom";
import { Figure, Grid, PageHeader, Section, Table } from "../components";
import { asset } from "../site";

export default function Overview() {
  return (
    <>
      <div className="hero">
        <div className="hero-copy">
          <div className="eyebrow">Amakomaya Brand Book · v1.0</div>
          <h1>Shelter that connects.</h1>
          <p className="lead">The official source for the Amakomaya identity — logo, color, type, graphics, templates and downloads for every mother-and-child health product, programme and publication.</p>
          <p className="ne" lang="ne">हरेक आमाको सुरक्षित र खुसी गर्भावस्थाको कामना</p>
          <div className="hero-actions">
            <Link to="/logo" className="btn primary">Explore the logo</Link>
            <Link to="/downloads" className="btn">Download brand kit</Link>
          </div>
        </div>
        <div className="hero-art">
          <img src={asset("brand/graphics/shapes/nested-peaks-navy.svg")} alt="" />
        </div>
      </div>

      <PageHeader eyebrow="Overview" title="Who we are"
        lead={<>Amakomaya — <span lang="ne">आमाको माया</span>, “mother’s love” — is a Nepal-based digital health initiative for reproductive, maternal, newborn and child health. Since 2009 it has combined a Nepali-language app, midwife counselling, SMS reminders, facility tools and interoperable records so that every woman gets timely, trusted care.</>} />

      <div className="callout">
        <strong>Status:</strong> this is a <em>proposed</em> identity built on Amakomaya’s existing navy and rose mark. It becomes official once adopted by Amakomaya leadership. Research and rationale are in <code>BRAND_RESEARCH.md</code>.
      </div>

      <Section id="idea" title="Brand idea"
        intro="A mother’s love made systematic: care that shelters every woman and connects her to people and services.">
        <Grid cols={2}>
          <div className="card"><h3>For mothers and families</h3><p>Warmth, safety and the feeling “this is for me” — in Nepali first.</p></div>
          <div className="card"><h3>For governments and partners</h3><p>Credibility, rigor and technical competence at an international standard.</p></div>
        </Grid>
        <blockquote className="quote">Wishing every mother a happy, healthy, fearless, joyful pregnancy.</blockquote>
      </Section>

      <Section id="personality" title="Personality">
        <Table head={["We are", "We are not"]} rows={[
          ["Warm", "Sentimental or childish"], ["Trustworthy", "Clinical or cold"], ["Grounded in Nepal", "Generic “global health”"],
          ["Quietly modern", "A flashy AI start-up"], ["Inclusive", "Exclusive or full of jargon"]]} />
      </Section>

      <Section id="voice" title="Voice and tone">
        <Grid cols={2}>
          <div className="card"><h3>Sound like</h3><ul><li>A knowledgeable elder sister: calm, clear, kind.</li><li>Mother first, technology second.</li><li>Everyday Nepali rather than Sanskritised terms.</li><li>Honest numbers, always with a source and year.</li></ul></div>
          <div className="card"><h3>Example</h3><p><strong>Write:</strong> “Bleeding during pregnancy is a danger sign. Go to a health facility now.”</p><p><strong>Not:</strong> “Hemorrhage may indicate obstetric complications requiring tertiary care.”</p></div>
        </Grid>
      </Section>

      <Section id="naming" title="Naming">
        <Table head={["Use", "Form"]} rows={[
          ["Brand name", <strong key="a">Amakomaya</strong>], ["In Nepali", <span key="b" lang="ne">आमाको माया</span>],
          ["Legal lines only", "Aamako Maya Apps Pvt. Ltd."], ["Never", "Aamakomaya · AmaKoMaya · Ama Ko Maya · AMAKOMAYA in running text"]]} />
      </Section>

      <Section id="system" title="The system at a glance">
        <Grid cols={3}>
          <Link to="/logo" className="card link-card"><img src={asset("brand/logos/symbol/amakomaya-symbol-color.svg")} alt="" height={44} /><h3>Logo</h3><p>The Two Peaks symbol and bilingual wordmark.</p></Link>
          <Link to="/colors" className="card link-card"><div className="mini-swatches"><i style={{ background: "#002B5C" }} /><i style={{ background: "#B02A5D" }} /><i style={{ background: "#0E7C7B" }} /><i style={{ background: "#F2A33A" }} /></div><h3>Color</h3><p>Ama Navy and Maya Rose with Himal Teal and Marigold.</p></Link>
          <Link to="/typography" className="card link-card"><div className="mini-type">Aa <span lang="ne">अ</span></div><h3>Typography</h3><p>Mukta for Nepali and English; Inter for data.</p></Link>
        </Grid>
        <Figure src="brand/templates/digital/png/website-header-footer.png" alt="Website header, hero and footer in the Amakomaya identity"
          caption="The identity applied: website header, hero and footer." />
      </Section>
    </>
  );
}
