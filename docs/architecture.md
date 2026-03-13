# Architecture

## System layers
- Next.js frontend for internal SaaS workflows
- FastAPI backend for domain APIs, AI orchestration, RBAC checks, and audit logging
- PostgreSQL for tenant-aware relational data
- Redis plus Celery for background ingestion, indexing, reminders, and export jobs
- object storage abstraction for evidence files and evidence versions

## Trust boundaries
1. User and browser
2. authenticated API boundary
3. tenant-scoped application services
4. controlled retrieval layer for AI generation
5. storage systems for relational data and evidence blobs

## Data flow
1. upload file
2. classify and scan for sensitivity
3. create evidence version
4. extract chunks and metadata
5. link chunks to topics, metrics, and tasks
6. approve evidence for AI use
7. retrieve approved chunks only
8. generate schema-bound draft output with citations
9. route for human approval
10. export with warnings and audit logs

## Mermaid
```mermaid
flowchart TD
  subgraph Browser
    A[Next.js UI]
  end
  subgraph API
    B[Auth + RBAC]
    C[Workflow Services]
    D[Retrieval Guard]
    E[AI Prompt Layer]
  end
  subgraph Data
    F[(PostgreSQL)]
    G[(Redis)]
    H[Object Storage]
  end
  subgraph Jobs
    I[Celery Worker]
  end

  A --> B
  B --> C
  C --> F
  C --> H
  C --> G
  C --> D
  D --> E
  E --> C
  I --> F
  I --> H
  I --> G
```
