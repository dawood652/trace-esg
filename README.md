# ESG Junior Analyst Agent

AI-powered ESG operations platform for European companies that need structured reporting, evidence management, internal controls, and audit-ready sustainability workflows. The product is designed for consultancy-led deployments in Belgium, Brussels, and broader EU reporting environments.

## Overview
- Europe-first ESG operations layer, not a generic sustainability chatbot
- Automates repeatable junior analyst work across data collection, KPI calculation, evidence linking, disclosure drafting, and questionnaire support
- Keeps human approval for legal interpretation, final disclosures, materiality judgments, and external exports
- Designed for secure multi-tenant SaaS, private cloud, or dedicated tenant deployment

## Monorepo Structure
- `apps/api`: FastAPI backend, domain logic, seeded repositories, and business-logic tests
- `apps/web`: Next.js frontend with enterprise SaaS navigation and required module pages
- `packages/shared`: shared TypeScript types, prompt templates, response schemas, and demo fixtures
- `seed`: realistic demo data for a fictional Belgian company group
- `docs`: consulting and architecture documentation
- `infra`: Dockerfiles and deployment scaffolding

## Architecture Summary
```mermaid
flowchart LR
  User[EU ESG User] --> Web[Next.js Web App]
  Web --> API[FastAPI API]
  API --> PG[(PostgreSQL)]
  API --> Redis[(Redis / Queue)]
  API --> Storage[Evidence Storage]
  API --> Jobs[Background Jobs]
  Jobs --> Storage
  API --> Retrieval[Approved Evidence Retrieval]
  Retrieval --> AI[LLM / Prompt Layer]
  AI --> API
  API --> Exports[Controlled Exports]
  API --> Audit[Audit Log]
```

## Core Working Flows in the MVP
1. ESG data request to KPI
   Analyst issues a request, contributor submits data, validation runs, KPI engine recalculates, and dashboard summaries update.
2. Upload evidence to disclosure
   Evidence is ingested, classified, chunked, reviewed, and then used in disclosure drafts with citations and confidence labels.
3. Materiality workflow
   Stakeholder scoring, rationale capture, matrix generation, and auditable export summaries.
4. Questionnaire autofill
   Proposed answers are grounded only in approved evidence, with missing-data warnings and approval gates before export.
5. Sensitive-data handling
   Upload scanning flags potential PII or payroll-like content, applies masking/restrictions, and records audit events.

## Local Setup
### Backend
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r apps/api/requirements.txt
cd apps/api
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

### Frontend
```bash
npm install
npm run dev:web -- --hostname 127.0.0.1 --port 3000
```

### Run tests
```bash
npm test
```

### Reset demo state
```bash
curl -X POST http://127.0.0.1:8000/api/dev/reset
```

### Verified local demo flow
```bash
Open the browser and use these pages in order:
1. `http://127.0.0.1:3000/`
   Use the landing page to frame the Brussels/EU ESG pilot story, then start the demo
2. `http://127.0.0.1:3000/evidence-library`
   Upload `seed/sample_uploads/energy_invoices_summary.txt`
3. `http://127.0.0.1:3000/dashboard`
   Submit the default metric value, then calculate the KPI
4. `http://127.0.0.1:3000/disclosure-workspace`
   Create the default `ESRS-E1-1` disclosure draft
5. `http://127.0.0.1:3000/questionnaires`
   Draft the default questionnaire answer
6. `http://127.0.0.1:3000/tasks-approvals`
   Approve the newly created pending approval

Each page refreshes from the backend after the mutation and shows the resulting state in-page.
```

## Docker Setup
```bash
cp .env.example .env
docker compose up --build
```

Current blocker on this machine:
- `docker --version` fails with `bad CPU type in executable`
- `/usr/local/bin/docker` is an `x86_64` binary while the host is `arm64`
- the repository Docker files and compose file are present, but Docker could not be executed locally until the host Docker installation is repaired

Services:
- Web: `http://localhost:3000`
- API: `http://localhost:8000`
- Postgres: `localhost:5432`
- Redis: `localhost:6379`

## Environment Variables
Copy `.env.example` and adjust:
- database and Redis connection strings
- secret key
- model access policy
- file-size and file-type limits
- retention defaults

## Demo Data
Seed data lives in `seed/demo_tenant.json` and powers:
- Belgian manufacturing group structure
- multi-role users
- regulations and obligations
- metrics and KPI values
- approved and restricted evidence samples
- disclosure requirements
- questionnaires
- tasks, approvals, audit logs, and alerts

## Demo Walkthrough
1. Log in as `Sustainability Manager`.
2. Open Dashboard to view readiness, overdue requests, bottlenecks, and KPI trends.
3. Visit Data Requests and review a pending electricity submission from Operations.
4. Open Evidence Library to inspect approved evidence chunks and sensitivity flags.
5. Go to Disclosure Workspace to view citation-backed draft text and approval gates.
6. Review Questionnaire Assistant to see grounded answers and missing-data warnings.
7. Open Admin / Security Settings to inspect retention, classification, export, and model-access controls.

## Security Notes
- Tenant-scoped data models and seeded access controls are built into the backend design
- AI retrieval is limited to approved evidence or curated regulation summaries
- Sensitive uploads can be restricted from indexing and surfaced for masking review
- Audit logs track reads, uploads, approvals, generations, exports, and policy changes
- Export artifacts preserve timestamps, approval state, and warnings on draft content

## What Works Now
- Production-minded repository structure
- Real backend business-logic modules and tests for KPI, emissions, permissions, grounding, sensitivity, retention, and approvals
- Live FastAPI server boot verified on `127.0.0.1:8000`
- Live Next.js frontend boot verified on `127.0.0.1:3000`
- Core demo actions verified through the browser-facing frontend routes: evidence upload, chunk creation, metric submission, KPI calculation, disclosure drafting, questionnaire answer creation, approval review, and audit-log generation
- Live mutation pages: `/evidence-library`, `/dashboard`, `/disclosure-workspace`, `/questionnaires`, `/tasks-approvals`
- Read-oriented pages still available for the remaining modules with live API snapshots
- Consulting-facing docs and architecture references

## Limitations In This Environment
- Only the core demo flow pages currently support live browser mutations. The remaining pages are still read-oriented status views.
- TXT and CSV are the practical working ingestion formats in this local MVP. PDF, XLSX, and DOCX dependencies are installed, but the local demo flow is intentionally driven through TXT/CSV.
- Docker Compose could not be run because the host `docker` binary is incompatible with this machine architecture.

## Recommended Next Steps
1. Repair the local Docker installation, then run `docker compose up --build`.
2. Expand the same browser mutation pattern to the remaining operational pages when you want broader UI coverage.
3. Connect the local JSON state store to PostgreSQL migrations via Alembic.
4. Replace placeholder AI orchestration with the target model provider and schema validation runtime.
