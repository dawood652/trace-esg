import { AppShell } from "@/components/app-shell";
import { MutationForm } from "@/components/mutation-form";
import { getQuestionnaireData } from "@/lib/api";

export default async function Page() {
  const data = await getQuestionnaireData();

  return (
    <AppShell>
      <section className="hero">
        <div className="hero-card">
          <p className="muted">TraceESG response drafting</p>
          <h2>ESG Responses</h2>
          <p>
            Prepare recurring investor and customer responses from approved source evidence only, with confidence,
            missing information, and reviewer sign-off visible before release.
          </p>
          <div className="hero-stat">{data.questionnaires.length}</div>
          <div className="muted">Questionnaire packs in scope</div>
          <div className="badge-row">
            <span className="badge">Confidence shown</span>
            <span className="badge success">Source evidence</span>
            <span className="badge warning">Approved output required for export</span>
          </div>
        </div>
        <MutationForm
          title="Create questionnaire draft-answer"
          actionPath="/api/questionnaires/draft-answer"
          submitLabel="Draft answer"
          successMessage="Questionnaire answer draft created."
          helperText="This response uses approved source evidence and moves directly into reviewer sign-off."
          nextStepText="Next action: open Reviews & Sign-off and approve the new response."
        >
          <label>
            Questionnaire
            <select name="questionnaire_id" defaultValue={data.questionnaires[0]?.id ?? "q-001"}>
              {data.questionnaires.map((item) => (
                <option key={item.id} value={item.id}>
                  {item.name}
                </option>
              ))}
            </select>
          </label>
          <label>
            Question
            <textarea
              name="question"
              rows={4}
              defaultValue="Describe how the company tracks energy and emissions data."
              required
            />
          </label>
        </MutationForm>
      </section>
      <section className="panel-grid">
        <article className="panel">
          <h3>Draft output</h3>
          <ul>
            {data.answers.length ? data.answers.map((answer) => (
              <li key={answer.id}>
                confidence {answer.confidence} · {answer.approval_state} · {answer.question}
              </li>
            )) : <li>No live questionnaire answers yet.</li>}
          </ul>
        </article>
        <article className="panel">
          <h3>Source evidence</h3>
          <ul>
            {(data.answers[0]?.citations ?? []).map((citation) => (
              <li key={citation.chunk_id}>
                {citation.source} · {citation.page_anchor}
              </li>
            ))}
          </ul>
        </article>
      </section>
    </AppShell>
  );
}
