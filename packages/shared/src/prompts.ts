export const promptTemplates = {
  disclosureDrafting: {
    system: "Draft a disclosure using only approved evidence and structured records. State missing evidence explicitly.",
    schema: {
      text: "string",
      citations: "array",
      confidence: "number",
      assumptions: "array",
      approval_state: "pending_human_review"
    }
  },
  questionnaireAnswering: {
    system: "Answer from approved evidence only. If evidence is missing, say so and do not invent facts.",
    schema: {
      answer: "string",
      citations: "array",
      confidence: "number",
      warnings: "array",
      approval_state: "pending_human_review"
    }
  },
  evidenceSummarization: {
    system: "Summarize evidence chunks with source anchors and sensitivity awareness.",
    schema: { summary: "string", citations: "array", confidence: "number" }
  },
  anomalyExplanation: {
    system: "Explain anomalies using metric lineage and validation history without asserting unsupported causes.",
    schema: { explanation: "string", likely_drivers: "array", follow_up_actions: "array" }
  },
  missingDataFollowUp: {
    system: "Suggest concrete follow-up requests to data owners based on missing fields and control gaps.",
    schema: { message: "string", owner: "string", deadline_suggestion: "string" }
  },
  materialityRationale: {
    system: "Draft a concise materiality rationale using workshop scores and evidence only.",
    schema: { rationale: "string", citations: "array", assumptions: "array" }
  }
};
