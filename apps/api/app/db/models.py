"""SQLAlchemy models for the production data model.

These models are intentionally broad to cover the required MVP entities.
"""

from sqlalchemy import JSON, Boolean, Date, DateTime, Float, ForeignKey, Integer, String, Text
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class TenantScoped:
    tenant_id: Mapped[str] = mapped_column(String(64), index=True)


class Timestamped:
    created_at: Mapped[str] = mapped_column(DateTime)
    updated_at: Mapped[str] = mapped_column(DateTime)


class Tenant(Base, Timestamped):
    __tablename__ = "tenants"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    slug: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    deployment_mode: Mapped[str] = mapped_column(String(64))


class Company(Base, TenantScoped, Timestamped):
    __tablename__ = "companies"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    legal_name: Mapped[str] = mapped_column(String(255))
    country: Mapped[str] = mapped_column(String(64), index=True)
    city: Mapped[str] = mapped_column(String(128))
    industry: Mapped[str] = mapped_column(String(128))


class BusinessUnit(Base, TenantScoped, Timestamped):
    __tablename__ = "business_units"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id"), index=True)
    parent_unit_id: Mapped[str | None] = mapped_column(String(64), nullable=True)
    name: Mapped[str] = mapped_column(String(255))


class Role(Base, Timestamped):
    __tablename__ = "roles"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(128), unique=True)
    description: Mapped[str] = mapped_column(Text)


class User(Base, TenantScoped, Timestamped):
    __tablename__ = "users"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True)
    full_name: Mapped[str] = mapped_column(String(255))
    role_id: Mapped[str] = mapped_column(ForeignKey("roles.id"), index=True)
    business_unit_id: Mapped[str | None] = mapped_column(ForeignKey("business_units.id"), nullable=True)
    is_active: Mapped[bool] = mapped_column(Boolean, default=True)


class Permission(Base, Timestamped):
    __tablename__ = "permissions"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    role_id: Mapped[str] = mapped_column(ForeignKey("roles.id"), index=True)
    resource: Mapped[str] = mapped_column(String(128))
    action: Mapped[str] = mapped_column(String(64))
    constraint_json: Mapped[dict] = mapped_column(JSON)


class Regulation(Base, TenantScoped, Timestamped):
    __tablename__ = "regulations"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255), index=True)
    region: Mapped[str] = mapped_column(String(64))
    applicability_tags: Mapped[list] = mapped_column(JSON)
    summary: Mapped[str] = mapped_column(Text)
    obligations: Mapped[list] = mapped_column(JSON)
    reporting_implications: Mapped[str] = mapped_column(Text)
    deadlines_json: Mapped[list] = mapped_column(JSON)
    version: Mapped[str] = mapped_column(String(32))
    change_log: Mapped[list] = mapped_column(JSON)
    source_metadata: Mapped[dict] = mapped_column(JSON)


class Obligation(Base, TenantScoped, Timestamped):
    __tablename__ = "obligations"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    regulation_id: Mapped[str] = mapped_column(ForeignKey("regulations.id"), index=True)
    title: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    due_date: Mapped[str] = mapped_column(Date)


class ReportingPeriod(Base, TenantScoped, Timestamped):
    __tablename__ = "reporting_periods"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    label: Mapped[str] = mapped_column(String(128))
    start_date: Mapped[str] = mapped_column(Date)
    end_date: Mapped[str] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(64), index=True)


class ESGTopic(Base, TenantScoped, Timestamped):
    __tablename__ = "esg_topics"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    pillar: Mapped[str] = mapped_column(String(32), index=True)


class Stakeholder(Base, TenantScoped, Timestamped):
    __tablename__ = "stakeholders"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    category: Mapped[str] = mapped_column(String(128))
    geography: Mapped[str] = mapped_column(String(128))


class ImpactRiskOpportunity(Base, TenantScoped, Timestamped):
    __tablename__ = "impacts_risks_opportunities"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    topic_id: Mapped[str] = mapped_column(ForeignKey("esg_topics.id"), index=True)
    kind: Mapped[str] = mapped_column(String(32))
    title: Mapped[str] = mapped_column(String(255))
    rationale: Mapped[str] = mapped_column(Text)


class MaterialityAssessment(Base, TenantScoped, Timestamped):
    __tablename__ = "materiality_assessments"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    reporting_period_id: Mapped[str] = mapped_column(ForeignKey("reporting_periods.id"), index=True)
    status: Mapped[str] = mapped_column(String(64))


class MaterialityScore(Base, TenantScoped, Timestamped):
    __tablename__ = "materiality_scores"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    assessment_id: Mapped[str] = mapped_column(ForeignKey("materiality_assessments.id"), index=True)
    iro_id: Mapped[str] = mapped_column(ForeignKey("impacts_risks_opportunities.id"), index=True)
    severity: Mapped[float] = mapped_column(Float)
    likelihood: Mapped[float] = mapped_column(Float)
    financial_materiality: Mapped[float] = mapped_column(Float)
    assumptions: Mapped[dict] = mapped_column(JSON)


class Unit(Base, Timestamped):
    __tablename__ = "units"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    code: Mapped[str] = mapped_column(String(32), unique=True)
    label: Mapped[str] = mapped_column(String(128))
    dimension: Mapped[str] = mapped_column(String(64))


class MetricDefinition(Base, TenantScoped, Timestamped):
    __tablename__ = "metric_definitions"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    description: Mapped[str] = mapped_column(Text)
    formula: Mapped[str] = mapped_column(Text)
    unit_id: Mapped[str] = mapped_column(ForeignKey("units.id"), index=True)
    topic_id: Mapped[str] = mapped_column(ForeignKey("esg_topics.id"), index=True)
    quality_threshold: Mapped[float] = mapped_column(Float)
    source_hierarchy: Mapped[list] = mapped_column(JSON)
    calculation_logic: Mapped[dict] = mapped_column(JSON)


class MetricSubmission(Base, TenantScoped, Timestamped):
    __tablename__ = "metric_submissions"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    metric_definition_id: Mapped[str] = mapped_column(ForeignKey("metric_definitions.id"), index=True)
    reporting_period_id: Mapped[str] = mapped_column(ForeignKey("reporting_periods.id"), index=True)
    business_unit_id: Mapped[str] = mapped_column(ForeignKey("business_units.id"), index=True)
    owner_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True)
    status: Mapped[str] = mapped_column(String(64), index=True)
    value_json: Mapped[dict] = mapped_column(JSON)
    evidence_file_id: Mapped[str | None] = mapped_column(ForeignKey("evidence_files.id"), nullable=True)


class MetricValue(Base, TenantScoped, Timestamped):
    __tablename__ = "metric_values"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    metric_definition_id: Mapped[str] = mapped_column(ForeignKey("metric_definitions.id"), index=True)
    reporting_period_id: Mapped[str] = mapped_column(ForeignKey("reporting_periods.id"), index=True)
    version: Mapped[int] = mapped_column(Integer)
    value: Mapped[float] = mapped_column(Float)
    quality_score: Mapped[float] = mapped_column(Float)
    lineage_json: Mapped[dict] = mapped_column(JSON)


class EmissionFactor(Base, TenantScoped, Timestamped):
    __tablename__ = "emission_factors"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    scope: Mapped[str] = mapped_column(String(32))
    category: Mapped[str] = mapped_column(String(128))
    factor_value: Mapped[float] = mapped_column(Float)
    factor_unit: Mapped[str] = mapped_column(String(64))
    source_name: Mapped[str] = mapped_column(String(255))
    uncertainty_note: Mapped[str] = mapped_column(Text)


class EvidenceFile(Base, TenantScoped, Timestamped):
    __tablename__ = "evidence_files"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    filename: Mapped[str] = mapped_column(String(255))
    file_type: Mapped[str] = mapped_column(String(32), index=True)
    topic_id: Mapped[str | None] = mapped_column(ForeignKey("esg_topics.id"), nullable=True)
    business_unit_id: Mapped[str | None] = mapped_column(ForeignKey("business_units.id"), nullable=True)
    sensitivity: Mapped[str] = mapped_column(String(32), index=True)
    reporting_period_id: Mapped[str] = mapped_column(ForeignKey("reporting_periods.id"), index=True)
    indexing_status: Mapped[str] = mapped_column(String(64))


class EvidenceVersion(Base, TenantScoped, Timestamped):
    __tablename__ = "evidence_versions"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    evidence_file_id: Mapped[str] = mapped_column(ForeignKey("evidence_files.id"), index=True)
    version_number: Mapped[int] = mapped_column(Integer)
    storage_path: Mapped[str] = mapped_column(String(255))
    checksum: Mapped[str] = mapped_column(String(255))


class EvidenceChunk(Base, TenantScoped, Timestamped):
    __tablename__ = "evidence_chunks"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    evidence_version_id: Mapped[str] = mapped_column(ForeignKey("evidence_versions.id"), index=True)
    page_anchor: Mapped[str] = mapped_column(String(128))
    chunk_text: Mapped[str] = mapped_column(Text)
    metadata_json: Mapped[dict] = mapped_column(JSON)
    approval_state: Mapped[str] = mapped_column(String(64), index=True)


class EvidenceLink(Base, TenantScoped, Timestamped):
    __tablename__ = "evidence_links"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    evidence_chunk_id: Mapped[str] = mapped_column(ForeignKey("evidence_chunks.id"), index=True)
    target_type: Mapped[str] = mapped_column(String(64))
    target_id: Mapped[str] = mapped_column(String(64), index=True)


class DisclosureRequirement(Base, TenantScoped, Timestamped):
    __tablename__ = "disclosure_requirements"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    regulation_id: Mapped[str] = mapped_column(ForeignKey("regulations.id"), index=True)
    code: Mapped[str] = mapped_column(String(64), index=True)
    title: Mapped[str] = mapped_column(String(255))
    requirement_text: Mapped[str] = mapped_column(Text)


class DisclosureMapping(Base, TenantScoped, Timestamped):
    __tablename__ = "disclosure_mappings"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    requirement_id: Mapped[str] = mapped_column(ForeignKey("disclosure_requirements.id"), index=True)
    metric_definition_id: Mapped[str | None] = mapped_column(ForeignKey("metric_definitions.id"), nullable=True)
    evidence_chunk_id: Mapped[str | None] = mapped_column(ForeignKey("evidence_chunks.id"), nullable=True)
    support_status: Mapped[str] = mapped_column(String(64))


class DisclosureDraft(Base, TenantScoped, Timestamped):
    __tablename__ = "disclosure_drafts"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    requirement_id: Mapped[str] = mapped_column(ForeignKey("disclosure_requirements.id"), index=True)
    draft_text: Mapped[str] = mapped_column(Text)
    citations_json: Mapped[list] = mapped_column(JSON)
    confidence: Mapped[float] = mapped_column(Float)
    approval_state: Mapped[str] = mapped_column(String(64))


class Questionnaire(Base, TenantScoped, Timestamped):
    __tablename__ = "questionnaires"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(255))
    respondent_type: Mapped[str] = mapped_column(String(128))
    status: Mapped[str] = mapped_column(String(64))


class QuestionnaireItem(Base, TenantScoped, Timestamped):
    __tablename__ = "questionnaire_items"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    questionnaire_id: Mapped[str] = mapped_column(ForeignKey("questionnaires.id"), index=True)
    prompt: Mapped[str] = mapped_column(Text)
    topic_id: Mapped[str | None] = mapped_column(ForeignKey("esg_topics.id"), nullable=True)


class QuestionnaireAnswer(Base, TenantScoped, Timestamped):
    __tablename__ = "questionnaire_answers"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    questionnaire_item_id: Mapped[str] = mapped_column(ForeignKey("questionnaire_items.id"), index=True)
    answer_text: Mapped[str] = mapped_column(Text)
    citations_json: Mapped[list] = mapped_column(JSON)
    confidence: Mapped[float] = mapped_column(Float)
    approval_state: Mapped[str] = mapped_column(String(64))


class Task(Base, TenantScoped, Timestamped):
    __tablename__ = "tasks"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    owner_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True)
    due_date: Mapped[str] = mapped_column(Date)
    status: Mapped[str] = mapped_column(String(64), index=True)
    blocker_note: Mapped[str | None] = mapped_column(Text, nullable=True)


class Approval(Base, TenantScoped, Timestamped):
    __tablename__ = "approvals"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    target_type: Mapped[str] = mapped_column(String(64))
    target_id: Mapped[str] = mapped_column(String(64), index=True)
    reviewer_user_id: Mapped[str] = mapped_column(ForeignKey("users.id"), index=True)
    state: Mapped[str] = mapped_column(String(64), index=True)
    comment: Mapped[str] = mapped_column(Text)


class AuditLog(Base, TenantScoped):
    __tablename__ = "audit_logs"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    actor_user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id"), nullable=True)
    event_type: Mapped[str] = mapped_column(String(128), index=True)
    resource_type: Mapped[str] = mapped_column(String(128))
    resource_id: Mapped[str] = mapped_column(String(64), index=True)
    detail_json: Mapped[dict] = mapped_column(JSON)
    created_at: Mapped[str] = mapped_column(DateTime)


class Export(Base, TenantScoped, Timestamped):
    __tablename__ = "exports"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    export_type: Mapped[str] = mapped_column(String(64))
    target_id: Mapped[str] = mapped_column(String(64), index=True)
    approval_state: Mapped[str] = mapped_column(String(64))
    watermark_label: Mapped[str | None] = mapped_column(String(128), nullable=True)


class Alert(Base, TenantScoped, Timestamped):
    __tablename__ = "alerts"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    severity: Mapped[str] = mapped_column(String(32), index=True)
    category: Mapped[str] = mapped_column(String(128))
    message: Mapped[str] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(64))


class JobRun(Base, TenantScoped, Timestamped):
    __tablename__ = "job_runs"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    job_type: Mapped[str] = mapped_column(String(128))
    status: Mapped[str] = mapped_column(String(64))
    detail_json: Mapped[dict] = mapped_column(JSON)


class RetentionPolicy(Base, TenantScoped, Timestamped):
    __tablename__ = "retention_policies"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    document_class: Mapped[str] = mapped_column(String(64), index=True)
    retention_days: Mapped[int] = mapped_column(Integer)
    requires_export_before_delete: Mapped[bool] = mapped_column(Boolean)


class ClassificationRule(Base, TenantScoped, Timestamped):
    __tablename__ = "classification_rules"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    document_class: Mapped[str] = mapped_column(String(64), index=True)
    sensitivity: Mapped[str] = mapped_column(String(32))
    indexing_allowed: Mapped[bool] = mapped_column(Boolean)
    pattern_json: Mapped[dict] = mapped_column(JSON)


class ModelAccessPolicy(Base, TenantScoped, Timestamped):
    __tablename__ = "model_access_policies"
    id: Mapped[str] = mapped_column(String(64), primary_key=True)
    name: Mapped[str] = mapped_column(String(128))
    allowed_classifications: Mapped[list] = mapped_column(JSON)
    require_approved_evidence: Mapped[bool] = mapped_column(Boolean)
    max_chunk_count: Mapped[int] = mapped_column(Integer)
