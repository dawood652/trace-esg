# ESG Junior Analyst Agent

## Mission
- Build an enterprise-ready ESG operations layer for European companies, especially Belgium and Brussels-based firms.
- Automate repeatable junior ESG analyst workflows while preserving human approval for legal interpretation, final disclosures, and executive sign-off.
- Keep the product commercially sellable by consultancies as a secure, audit-ready internal platform.

## Product Guardrails
- AI supports compliance operations. It does not provide legal advice.
- Final disclosures, materiality judgments, executive reporting, and questionnaire exports always require human approval.
- Never fabricate values, references, deadlines, or regulatory claims.
- Every AI-generated artifact must show provenance, confidence, assumptions, and approval state.
- Use least-privilege evidence retrieval. Do not expose raw client files to the model by default.
- Treat uploaded documents as sensitive unless policy explicitly allows broader handling.

## Engineering Rules
- Default to tenant-aware access patterns in every domain model and service.
- Make security controls visible in the UI and explicit in the code.
- Preserve source traceability from uploads through evidence chunks, metrics, and exports.
- Prefer practical MVP workflows over shallow breadth, but design data structures so they can scale into SaaS, private cloud, or dedicated single-tenant deployments.

## Demo Rules
- Seed realistic EU demo content for a fictional Belgian company.
- Keep Brussels/EU positioning visible in docs, language, and workflow examples.
- Distinguish approved evidence from unreviewed draft content throughout the product.
