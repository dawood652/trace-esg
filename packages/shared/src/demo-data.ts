import type { ModulePageData, NavItem } from "./types";

export const navigation: NavItem[] = [
  { href: "/dashboard", label: "Reporting Overview" },
  { href: "/regulations-library", label: "Regulations" },
  { href: "/reporting-periods", label: "Periods" },
  { href: "/data-requests", label: "Requests" },
  { href: "/submissions-inbox", label: "Submissions" },
  { href: "/metric-registry", label: "Metrics" },
  { href: "/kpi-calculations", label: "KPI Engine" },
  { href: "/emissions", label: "Emissions" },
  { href: "/materiality-workspace", label: "Materiality Workspace" },
  { href: "/disclosure-workspace", label: "Report Drafting" },
  { href: "/evidence-library", label: "Evidence Hub" },
  { href: "/questionnaires", label: "ESG Responses" },
  { href: "/tasks-approvals", label: "Reviews & Sign-off" },
  { href: "/audit-logs", label: "Audit Trail" },
  { href: "/admin-security-settings", label: "Admin Controls" }
];

export const modules: Record<string, ModulePageData> = {
  dashboard: {
    title: "Reporting Overview",
    subtitle: "Reporting readiness across climate, workforce, governance, deadlines, and review bottlenecks.",
    heroStat: "82%",
    heroLabel: "Climate readiness",
    confidenceLabel: "data quality high",
    reviewState: "approved output controls active",
    panels: [
      { title: "Disclosure completion", value: "17 / 22", description: "Five requirements remain partially supported.", tone: "warning" },
      { title: "Overdue requests", value: "3", description: "Two supplier requests and one HR validation are late.", tone: "danger" },
      { title: "Evidence coverage", value: "74%", description: "Approved chunk coverage across active ESRS requirements." },
      { title: "Timeline", items: ["ESRS draft complete by 28 Mar 2026", "Executive review on 10 Apr 2026"] }
    ]
  },
  regulations: {
    title: "Regulations Library",
    subtitle: "Curated summaries with obligations, reporting implications, deadlines, version history, and sources.",
    heroStat: "12",
    heroLabel: "Curated EU regulation summaries",
    confidenceLabel: "confidence curated",
    reviewState: "review state: controlled knowledge base",
    panels: [
      { title: "Top frameworks", items: ["CSRD", "ESRS", "EU Taxonomy", "CSDDD tracker"] },
      { title: "Applicability filters", items: ["Belgian entity", "Large company", "Manufacturing", "FY2025"] },
      { title: "Recent change log", description: "Implementation summaries refreshed for Brussels consulting delivery." }
    ]
  },
  periods: {
    title: "Reporting Periods",
    subtitle: "Period control center for active, closed, and next-year reporting cycles.",
    heroStat: "FY2025",
    heroLabel: "Active reporting period",
    reviewState: "review state: in progress",
    panels: [
      { title: "Open periods", items: ["FY2025 active", "Q1 2026 management pack"] },
      { title: "Locked periods", items: ["FY2024 closed and archived"] },
      { title: "Controls", items: ["Period lock", "Recalculation versioning", "Late submission alerts"] }
    ]
  },
  requests: {
    title: "Data Requests",
    subtitle: "Template-driven ESG metric collection from business units, suppliers, and internal owners.",
    heroStat: "26",
    heroLabel: "Active requests",
    reviewState: "review state: operational",
    panels: [
      { title: "Awaiting submission", value: "9", tone: "warning", description: "Electricity, travel, and supplier due diligence requests pending." },
      { title: "Validation flags", value: "4", description: "Unit mismatches and completeness gaps need analyst review.", tone: "danger" },
      { title: "Reminders", items: ["Automatic 7-day reminder", "Escalate to manager at overdue +3 days"] }
    ]
  },
  inbox: {
    title: "Submissions Inbox",
    subtitle: "Central review queue for forms, CSV, XLSX uploads, and evidence attachments.",
    heroStat: "11",
    heroLabel: "Submissions awaiting analyst validation",
    reviewState: "review state: pending_human_review",
    panels: [
      { title: "Current queue", items: ["Antwerp electricity workbook", "HR training hours CSV", "Supplier waste declaration"] },
      { title: "Anomaly flags", description: "Electricity upload is 18% above prior-month run-rate.", tone: "warning" },
      { title: "Validation checks", items: ["Completeness", "Unit normalization", "Evidence attached", "Owner confirmation"] }
    ]
  },
  registry: {
    title: "Metric Registry",
    subtitle: "Configurable definitions, formulas, source hierarchy, ownership, and quality thresholds.",
    heroStat: "34",
    heroLabel: "Configured metrics",
    reviewState: "review state: governed",
    panels: [
      { title: "Environmental", items: ["Energy use", "Scope 1", "Scope 2", "Water withdrawal"] },
      { title: "Social", items: ["Diversity ratio", "Training hours", "Incident rate"] },
      { title: "Governance", items: ["Policy attestation completion", "Whistleblowing investigations closed"] }
    ]
  },
  kpis: {
    title: "KPI Calculations",
    subtitle: "Versioned KPI engine with conversions, lineage, quality scoring, and recalculation on source updates.",
    heroStat: "0.87",
    heroLabel: "Portfolio average data quality score",
    reviewState: "review state: analyst-checked",
    panels: [
      { title: "Recalculation queue", value: "2", description: "Energy use and incident rate recalc triggered by refreshed source files." },
      { title: "Lineage example", items: ["Meter invoices", "ERP production extract", "HR learning export"] },
      { title: "Warnings", items: ["One KPI uses estimated supplier activity data", "Two metrics below quality threshold"], tone: "warning" }
    ]
  },
  emissions: {
    title: "Emissions Module",
    subtitle: "Scope 1, Scope 2, and configurable Scope 3 activity flows with factor traceability and uncertainty notes.",
    heroStat: "1,516.4 tCO2e",
    heroLabel: "Current period total emissions",
    reviewState: "review state: pending reviewer sign-off",
    panels: [
      { title: "Scope split", items: ["Scope 1: 380.5", "Scope 2: 220.1", "Scope 3: 915.8"] },
      { title: "Factor sources", items: ["DEFRA 2025", "Belgian residual electricity mix"] },
      { title: "Uncertainty", description: "Business travel category still uses estimated distance classes.", tone: "warning" }
    ]
  },
  materiality: {
    title: "Double Materiality Workspace",
    subtitle: "Stakeholder scoring, IRO rationale, assumptions, and matrix generation with scoring history.",
    heroStat: "4.56",
    heroLabel: "Top overall topic score",
    reviewState: "review state: workshop draft",
    panels: [
      { title: "Top topics", items: ["Climate transition", "Workforce safety", "Responsible sourcing"] },
      { title: "Stakeholders", items: ["Employees", "Industrial customers", "Regulators", "Lenders"] },
      { title: "Rationale control", description: "Every score stores severity, likelihood, financial materiality, and supporting evidence." }
    ]
  },
  disclosures: {
    title: "Report Drafting",
    subtitle: "Evidence-backed reporting with source evidence, draft output controls, and reviewer sign-off.",
    heroStat: "17 / 22",
    heroLabel: "Requirements supported",
    confidenceLabel: "confidence 0.69",
    reviewState: "draft output pending review",
    panels: [
      { title: "Support status", items: ["Fully supported: 11", "Partially supported: 6", "Unsupported: 5"] },
      { title: "Draft example", description: "Climate transition narrative grounded in approved energy procedure evidence and KPI values." },
      { title: "Missing information", items: ["Supplier logistics emissions coverage", "Legal wording review for financing statement"], tone: "warning" }
    ]
  },
  evidence: {
    title: "Evidence Hub",
    subtitle: "Source evidence, chunk traceability, sensitivity controls, versioning, and audit-ready retrieval.",
    heroStat: "148",
    heroLabel: "Indexed evidence chunks",
    reviewState: "source evidence access controlled",
    panels: [
      { title: "Sensitive uploads", value: "6", description: "Restricted HR or payroll-like files excluded from AI indexing.", tone: "warning" },
      { title: "Linked evidence", items: ["Metrics", "Tasks", "IRO rationale", "Disclosure requirements"] },
      { title: "Formats", items: ["PDF", "CSV", "XLSX", "DOCX", "TXT"] }
    ]
  },
  questionnaires: {
    title: "ESG Responses",
    subtitle: "Recurring investor, customer, and procurement responses grounded only in approved company evidence.",
    heroStat: "1",
    heroLabel: "Active investor DDQ",
    confidenceLabel: "confidence mixed",
    reviewState: "reviewer sign-off required before export",
    panels: [
      { title: "Answer coverage", items: ["Auto-drafted: 14", "Missing evidence: 3", "Needs reviewer edits: 5"] },
      { title: "Grounding policy", description: "Approved evidence only. Pending evidence and raw files are excluded." },
      { title: "Warnings", items: ["One diversity answer blocked by restricted HR extract", "Supply-chain answer lacks approved supplier evidence"], tone: "warning" }
    ]
  },
  workflows: {
    title: "Reviews & Sign-off",
    subtitle: "Reviewer sign-off, blockers, ownership, escalation rules, and approval states.",
    heroStat: "3",
    heroLabel: "Blocked approvals",
    reviewState: "review controls active",
    panels: [
      { title: "Blocked items", items: ["Climate disclosure wording", "Sensitive export request", "Supplier due diligence memo"] },
      { title: "Escalation rules", items: ["Overdue +3 days to manager", "Sensitive export requires reviewer approval"] },
      { title: "Progress", value: "78%", description: "Overall workflow completion for FY2025 cycle." }
    ]
  },
  audit: {
    title: "Audit Trail",
    subtitle: "Queryable evidence of uploads, reads, generations, approvals, exports, policy changes, and deletions.",
    heroStat: "1,284",
    heroLabel: "Logged events this quarter",
    reviewState: "audit trail preserved",
    panels: [
      { title: "Latest events", items: ["Sensitive content detected", "Disclosure draft generated", "Policy override denied"] },
      { title: "Filters", items: ["By tenant", "By user", "By resource", "By event type"] },
      { title: "Export visibility", description: "All exports record timestamp, actor, approval state, and watermark label." }
    ]
  },
  security: {
    title: "Admin Controls",
    subtitle: "Retention, classification, model access, export controls, and tenant preferences.",
    heroStat: "Approved evidence only",
    heroLabel: "Current model access policy",
    reviewState: "policy controls active",
    panels: [
      { title: "Retention", items: ["Internal documents: 7 years", "Restricted records: 10 years"] },
      { title: "Classification rules", items: ["Payroll extracts -> restricted", "Policy documents -> internal"] },
      { title: "Export controls", items: ["Sensitive exports require approval", "Draft outputs are watermarked"] }
    ]
  }
};

export const evidenceCitations = [
  {
    id: "chunk-001",
    source: "2025-energy-procedure.pdf",
    anchor: "p.4",
    note: "Approved chunk used in climate disclosure draft."
  },
  {
    id: "mv-001",
    source: "Total energy use KPI",
    anchor: "FY2025",
    note: "Structured KPI record linked to ESRS-E1-1."
  }
];
