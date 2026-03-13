import { AppShell } from "@/components/app-shell";
import { MutationForm } from "@/components/mutation-form";
import { getAuditLogData, getDisclosureData } from "@/lib/api";

export default async function Page() {
  const [disclosures, auditLogs] = await Promise.all([getDisclosureData(), getAuditLogData()]);

  return (
    <AppShell>
      <section className="hero">
        <div className="hero-card">
          <p className="muted">TraceESG reporting output workspace</p>
          <h2>Report Drafting</h2>
          <p>
            Produce draft output grounded in source evidence and KPI records, with confidence, missing information,
            and reviewer sign-off controls visible before release.
          </p>
          <div className="hero-stat">{disclosures.requirements.length}</div>
          <div className="muted">Disclosure requirements in scope for the active reporting entity</div>
          <div className="badge-row">
            <span className="badge success">Source evidence</span>
            <span className="badge">Draft output</span>
            <span className="badge warning">Reviewer sign-off required</span>
          </div>
        </div>
        <MutationForm
          title="Create disclosure draft"
          actionPath="/api/disclosures/draft"
          submitLabel="Draft disclosure"
          successMessage="Disclosure draft created."
          helperText="Use ESRS-E1-1 to show how source evidence and KPI values move into an evidence-backed report draft."
          nextStepText="Next action: continue to ESG Responses or Reviews & Sign-off to show downstream review control."
        >
          <label>
            Requirement
            <select name="requirement_code" defaultValue="ESRS-E1-1">
              {disclosures.requirements.map((item) => (
                <option key={item.code} value={item.code}>
                  {item.code} · {item.title}
                </option>
              ))}
            </select>
          </label>
        </MutationForm>
      </section>
      <section className="panel-grid">
        <article className="panel">
          <h3>Draft output register</h3>
          <ul>
            {disclosures.drafts.length ? disclosures.drafts.map((draft) => (
              <li key={draft.id}>
                {draft.requirement_code} · confidence {draft.confidence} · {draft.approval_state}
              </li>
            )) : <li>No live drafts yet. Create one from the form.</li>}
          </ul>
        </article>
        <article className="panel">
          <h3>Source evidence citations</h3>
          <ul>
            {(disclosures.drafts[0]?.citations ?? disclosures.seed_example.citations).map((citation) => (
              <li key={`${citation.type}-${citation.id}`}>
                {citation.source} · {citation.page_anchor}
              </li>
            ))}
          </ul>
        </article>
        <article className="panel">
          <h3>Reviewer sign-off queue</h3>
          <ul>
            {disclosures.approvals.map((approval) => (
              <li key={approval.id}>
                {approval.id} · {approval.state} · {approval.reviewer}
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
      </section>
    </AppShell>
  );
}
