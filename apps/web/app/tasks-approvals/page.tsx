import { AppShell } from "@/components/app-shell";
import { MutationForm } from "@/components/mutation-form";
import { getAuditLogData, getWorkflowData } from "@/lib/api";

export default async function Page() {
  const [workflow, auditLogs] = await Promise.all([getWorkflowData(), getAuditLogData()]);
  const pendingApproval = workflow.approvals.find((item) => item.state === "pending_human_review");

  return (
    <AppShell>
      <section className="hero">
        <div className="hero-card">
          <p className="muted">TraceESG release control</p>
          <h2>Reviews &amp; Sign-off</h2>
          <p>
            Keep approved output separate from draft output until a reviewer records sign-off, comments,
            and a visible audit trail entry.
          </p>
          <div className="hero-stat">{workflow.approvals.filter((item) => item.state === "pending_human_review").length}</div>
          <div className="muted">Pending approval items</div>
          <div className="badge-row">
            <span className="badge warning">Reviewer sign-off</span>
            <span className="badge success">Approved output control</span>
            <span className="badge">Audit trail</span>
          </div>
        </div>
        <MutationForm
          title="Review approval"
          actionPath="/api/approvals/review"
          submitLabel="Submit review"
          successMessage="Approval decision recorded."
          helperText="Select the newest pending item to complete reviewer sign-off for the working flow."
          nextStepText="The updated approval state appears below immediately and is written to the audit trail."
        >
          <label>
            Approval
            <select name="approval_id" defaultValue={pendingApproval?.id}>
              {workflow.approvals.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.id} · {item.target_type} · {item.state}
                </option>
              ))}
            </select>
          </label>
          <label>
            Reviewer
            <input name="reviewer" defaultValue="Anouk Peeters" required />
          </label>
          <label>
            Decision
            <select name="decision" defaultValue="approve">
              <option value="approve">Approve</option>
              <option value="reject">Reject</option>
            </select>
          </label>
          <label>
            Comment
            <textarea name="comment" rows={4} defaultValue="Grounding and wording checked." />
          </label>
        </MutationForm>
      </section>
      <section className="panel-grid">
        <article className="panel">
          <h3>Reviewer sign-off register</h3>
          <ul>
            {workflow.approvals.map((item) => (
              <li key={item.id}>
                {item.id} · {item.target_type} · {item.state} · {item.reviewer}
              </li>
            ))}
          </ul>
        </article>
        <article className="panel">
          <h3>Related workflow queue</h3>
          <ul>
            {workflow.tasks.map((task) => (
              <li key={task.id}>
                {task.title} · {task.status} · due {task.due_date}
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
