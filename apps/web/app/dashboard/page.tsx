import { AppShell } from "@/components/app-shell";
import { MutationForm } from "@/components/mutation-form";
import { getAuditLogData, getDashboardData, getMetricRegistry } from "@/lib/api";

export default async function Page() {
  const [dashboard, registry, auditLogs] = await Promise.all([
    getDashboardData(),
    getMetricRegistry(),
    getAuditLogData()
  ]);

  return (
    <AppShell>
      <section className="hero">
        <div className="hero-card">
          <p className="muted">TraceESG reporting control center</p>
          <h2>Reporting Overview</h2>
          <p>
            Keep reporting readiness, data quality, and control activity visible as metric values move into reporting output.
          </p>
          <div className="hero-stat">{dashboard.readiness[0]?.value ?? 0}%</div>
          <div className="muted">{dashboard.readiness[0]?.topic ?? "Climate"} readiness for the active reporting cycle</div>
          <div className="badge-row">
            <span className="badge">tenant scoped</span>
            <span className="badge success">Data quality visible</span>
            <span className="badge warning">Reviewer sign-off remains active downstream</span>
          </div>
        </div>
        <div className="citation-panel">
          <h3>Next action</h3>
          <p className="form-helper">Submit the energy value, calculate the KPI, then continue to Report Drafting.</p>
          <ul>
            {dashboard.kpi_trends.slice(0, 6).map((item) => (
              <li key={`${item.label}-${item.current}`}>
                {item.label} · {item.current} · {item.change}
              </li>
            ))}
          </ul>
        </div>
      </section>
      <section className="panel-grid">
        <MutationForm
          title="Submit metric value"
          actionPath="/api/metrics/submit"
          submitLabel="Submit metric"
          successMessage="Metric submission stored."
          helperText="Capture a reporting value with reporting period, business unit context, and data quality inputs."
          nextStepText="Next action: calculate the KPI to update reporting readiness and audit trail activity."
        >
          <label>
            Metric
            <select name="metric_id" defaultValue="metric-energy-total">
              {registry.items.map((metric) => (
                <option key={metric.id} value={metric.id}>
                  {metric.name}
                </option>
              ))}
            </select>
          </label>
          <label>
            Value
            <input name="value" type="number" step="0.01" defaultValue="323400" required />
          </label>
          <label>
            Unit
            <input name="unit" defaultValue="kwh" required />
          </label>
          <label>
            Reporting period
            <input name="reporting_period" defaultValue="FY2025" required />
          </label>
          <label>
            Owner
            <input name="owner" defaultValue="Luc Janssen" required />
          </label>
          <label>
            Completeness
            <input name="completeness" type="number" step="0.01" defaultValue="0.96" required />
          </label>
          <label>
            Evidence count
            <input name="evidence_count" type="number" defaultValue="2" required />
          </label>
        </MutationForm>
        <MutationForm
          title="Calculate KPI"
          actionPath="/api/kpis/calculate"
          submitLabel="Calculate KPI"
          successMessage="KPI calculated and added to dashboard state."
          helperText="This creates a KPI record with lineage, review state, and downstream reporting reuse."
          nextStepText="Next action: open Report Drafting to create evidence-backed narrative output."
        >
          <label>
            Metric
            <select name="metric_id" defaultValue="metric-energy-total">
              {registry.items.map((metric) => (
                <option key={metric.id} value={metric.id}>
                  {metric.name}
                </option>
              ))}
            </select>
          </label>
          <label>
            Reporting period
            <input name="reporting_period" defaultValue="FY2025" required />
          </label>
        </MutationForm>
        <article className="panel">
          <h3>Reporting readiness</h3>
          <ul>
            {dashboard.readiness.map((item) => (
              <li key={item.topic}>
                {item.topic} · {item.value}% · {item.status}
              </li>
            ))}
          </ul>
        </article>
        <article className="panel">
          <h3>Audit trail updates</h3>
          <ul>
            {auditLogs.items.slice(0, 8).map((item) => (
              <li key={item.id}>
                {item.event_type} · {item.resource_type} · {item.created_at}
              </li>
            ))}
          </ul>
        </article>
      </section>
    </AppShell>
  );
}
