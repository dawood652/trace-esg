import Link from "next/link";

export default function HomePage() {
  return (
    <div className="login-wrap">
      <section className="home-shell">
        <div className="home-hero">
          <div className="hero-card home-card">
            <p className="eyebrow">TraceESG</p>
            <h1>Evidence-backed reporting for Brussels and EU sustainability teams.</h1>
            <p className="home-lede">
              TraceESG helps companies collect source evidence, manage reporting readiness, draft output with confidence,
              and keep reviewer sign-off and audit trail controls visible across the reporting process.
            </p>
            <div className="badge-row">
              <span className="badge">Evidence-backed reporting</span>
              <span className="badge success">Reviewer sign-off</span>
              <span className="badge warning">Audit trail</span>
            </div>
            <div className="cta-row">
              <Link className="cta-button primary" href="/dashboard">
                Open Reporting Overview
              </Link>
              <Link className="cta-button secondary" href="/evidence-library">
                Open Evidence Hub
              </Link>
            </div>
          </div>
          <div className="hero-card home-card">
            <p className="eyebrow">How TraceESG works</p>
            <div className="step-list">
              <div className="step-item">
                <strong>1. Collect source evidence</strong>
                <p>Upload controlled TXT or CSV evidence and keep business unit and reporting period context attached.</p>
              </div>
              <div className="step-item">
                <strong>2. Calculate reporting metrics</strong>
                <p>Capture values with data quality context and refresh reporting readiness in a controlled workflow.</p>
              </div>
              <div className="step-item">
                <strong>3. Produce draft output</strong>
                <p>Generate disclosure and ESG response drafts grounded in source evidence with visible confidence.</p>
              </div>
              <div className="step-item">
                <strong>4. Complete reviewer sign-off</strong>
                <p>Move from draft output to approved output only after review actions are logged in the audit trail.</p>
              </div>
            </div>
          </div>
        </div>

        <section className="panel-grid">
          <article className="panel">
            <h3>Governance you can show in the first meeting</h3>
            <ul>
              <li>Source evidence stays visible alongside reporting content.</li>
              <li>Confidence labels and missing information are surfaced in the workflow.</li>
              <li>Reviewer sign-off is explicit before approved output exists.</li>
              <li>Every major action is reflected in the audit trail.</li>
            </ul>
          </article>
          <article className="panel">
            <h3>Designed for EU reporting operations</h3>
            <ul>
              <li>Reporting period and business unit context remain attached to evidence and KPI activity.</li>
              <li>Enterprise-ready navigation and control language fit Brussels and wider EU sustainability buyers.</li>
              <li>Safe, controlled, audit-ready presentation is front and center throughout the experience.</li>
            </ul>
          </article>
        </section>

        <section className="home-trust">
          <div className="mini-card">
            <strong>Source evidence</strong>
            <p>Evidence is structured into traceable records and surfaced where reporting teams need it most.</p>
          </div>
          <div className="mini-card">
            <strong>Confidence and missing information</strong>
            <p>Draft output highlights confidence and makes missing information explicit instead of hiding uncertainty.</p>
          </div>
          <div className="mini-card">
            <strong>Reviewer sign-off</strong>
            <p>Approval remains human-controlled, with clear separation between draft output and approved output.</p>
          </div>
          <div className="mini-card">
            <strong>Audit trail</strong>
            <p>Uploads, calculations, drafts, and review actions remain visible as a running control record.</p>
          </div>
        </section>
      </section>
    </div>
  );
}
