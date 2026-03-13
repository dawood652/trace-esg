# Security Overview

## Core controls
- strict tenant isolation in model and access-layer design
- role-based permissions scoped by tenant, entity, topic, document class, and approval authority
- evidence retrieval limited to least-privilege chunks
- raw file access controlled separately from AI retrieval rights
- configurable classification, indexing, retention, and export policies

## Sensitive-data handling
- PII and sensitive keyword detection at upload and indexing time
- masking and indexing restriction workflow for confidential or restricted content
- admin override with audit trail

## Auditability
- audit logs for uploads, reads, edits, AI generations, approvals, exports, permission changes, login events, job runs, and deletions
- logs are queryable inside the application

## Deployment options
- standard multi-tenant SaaS
- private cloud
- dedicated single-tenant deployment
