import { AppShell } from "@/components/app-shell";
import { MutationForm } from "@/components/mutation-form";
import { getAuditLogData, getEvidenceData } from "@/lib/api";

export default async function Page() {
  const [evidence, auditLogs] = await Promise.all([getEvidenceData(), getAuditLogData()]);

  return (
    <AppShell>
      <section className="hero">
        <div className="hero-card">
          <p className="muted">TraceESG source evidence controls</p>
          <h2>Evidence Hub</h2>
          <p>
            Collect source evidence in a controlled workspace where reporting period, business unit, review state,
            and audit trail details remain visible from intake through reuse.
          </p>
          <div className="hero-stat">{evidence.files.length}</div>
          <div className="muted">Stored evidence files for Belgian Manufacturing Group</div>
          <div className="badge-row">
            <span className="badge success">audit trail active</span>
            <span className="badge">Source evidence</span>
            <span className="badge warning">Controlled upload path</span>
          </div>
        </div>
        <MutationForm
          title="Upload evidence"
          actionPath="/api/evidence/upload"
          kind="form-data"
          submitLabel="Upload and classify"
          successMessage="Evidence uploaded, classified, and chunked."
          helperText="Use the energy summary file to show controlled ingestion with reporting period and business unit context."
          nextStepText="Next action: open Reporting Overview to submit the related metric and calculate the KPI."
        >
          <label>
            File
            <input name="file" type="file" accept=".txt,.csv" required />
          </label>
          <label>
            Reporting period
            <input name="reporting_period" defaultValue="FY2025" required />
          </label>
          <label>
            Business unit
            <input name="business_unit" defaultValue="Brussels HQ" required />
          </label>
          <label>
            Topic
            <input name="topic" defaultValue="Climate" required />
          </label>
        </MutationForm>
      </section>
      <section className="panel-grid">
        <article className="panel">
          <h3>Source evidence register</h3>
          <ul>
            {evidence.files.map((file: any) => (
              <li key={file.id}>
                {file.filename} · {file.file_type} · {file.sensitivity} · {file.status}
              </li>
            ))}
          </ul>
        </article>
        <article className="panel">
          <h3>Evidence units</h3>
          <ul>
            {evidence.chunks.slice(0, 8).map((chunk: any) => (
              <li key={chunk.id}>
                {chunk.source} · {chunk.page_anchor} · {chunk.approval_state}
              </li>
            ))}
          </ul>
        </article>
        <article className="panel">
          <h3>Audit trail</h3>
          <ul>
            {auditLogs.items.slice(0, 8).map((item) => (
              <li key={item.id}>
                {item.event_type} · {item.resource_type} · {item.created_at}
              </li>
            ))}
          </ul>
        </article>
        <article className="panel">
          <h3>Platform controls</h3>
          <ul>
            <li>Raw-file exposure remains separated from evidence-backed reporting workflows.</li>
            <li>Source evidence remains linked to reporting period and business unit context.</li>
            <li>TXT and CSV are the active upload path for the working browser flow.</li>
          </ul>
        </article>
      </section>
    </AppShell>
  );
}
