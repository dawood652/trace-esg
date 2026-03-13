import { evidenceCitations } from "@esg/shared/src/demo-data";
import type { ModulePageData, PanelCard } from "@esg/shared/src/types";

function toneClass(tone?: PanelCard["tone"]) {
  if (!tone || tone === "neutral") {
    return "badge";
  }
  if (tone === "success") {
    return "badge success";
  }
  if (tone === "warning") {
    return "badge warning";
  }
  return "badge danger";
}

export function ModulePage({ data }: { data: ModulePageData }) {
  return (
    <>
      <section className="hero">
        <div className="hero-card">
          <p className="muted">Secure ESG operations workspace</p>
          <h2>{data.title}</h2>
          <p>{data.subtitle}</p>
          <div className="hero-stat">{data.heroStat}</div>
          <div className="muted">{data.heroLabel}</div>
          <div className="badge-row">
            {data.confidenceLabel ? <span className="badge">{data.confidenceLabel}</span> : null}
            {data.reviewState ? <span className="badge warning">{data.reviewState}</span> : null}
          </div>
        </div>
        <div className="citation-panel">
          <h3>Evidence and control signals</h3>
          <ul>
            {evidenceCitations.map((citation) => (
              <li key={citation.id}>
                {citation.source} · {citation.anchor} · {citation.note}
              </li>
            ))}
          </ul>
          <p className="layout-note">
            AI outputs are grounded only in approved evidence, curated regulation summaries, and structured records.
          </p>
        </div>
      </section>
      <section className="panel-grid">
        {data.panels.map((panel) => (
          <article className="panel" key={panel.title}>
            <div className={toneClass(panel.tone)}>{panel.title}</div>
            {panel.value ? <div className="hero-stat" style={{ fontSize: "2rem", marginTop: "16px" }}>{panel.value}</div> : null}
            {panel.description ? <p>{panel.description}</p> : null}
            {panel.items ? (
              <ul>
                {panel.items.map((item) => (
                  <li key={item}>{item}</li>
                ))}
              </ul>
            ) : null}
          </article>
        ))}
      </section>
      <p className="layout-note">
        Draft output remains visibly labeled until reviewer sign-off is complete. Source evidence, confidence, and audit trail remain attached to each workflow.
      </p>
      <p className="layout-note">
        Certain advanced actions on this page are presented as product views while the live end-to-end workflow is centered on Reporting Overview, Evidence Hub, Report Drafting, ESG Responses, and Reviews &amp; Sign-off.
      </p>
    </>
  );
}
