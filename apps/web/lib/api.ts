import { modules } from "@esg/shared/src/demo-data";
import type { ModulePageData } from "@esg/shared/src/types";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api";
export const DEMO_TENANT_ID = "tenant-belgium-001";

async function fetchJson<T>(path: string): Promise<T> {
  const response = await fetch(`${API_BASE}${path}`, { cache: "no-store" });
  if (!response.ok) {
    throw new Error(`Request failed for ${path}`);
  }
  return response.json();
}

export async function getDashboardData() {
  return fetchJson<{
    tenant: { id: string; name: string; slug: string; deployment_mode: string };
    readiness: Array<{ topic: string; value: number; status: string }>;
    kpi_trends: Array<{ label: string; current: string; change: string }>;
    approval_bottlenecks: Array<{ stage: string; count: number }>;
    timeline: Array<{ milestone: string; date: string; status: string }>;
  }>(`/tenants/${DEMO_TENANT_ID}/dashboard`);
}

export async function getMetricRegistry() {
  return fetchJson<{ items: Array<{ id: string; name: string; unit: string; description: string; quality_threshold: number }> }>(
    "/metric-registry"
  );
}

export async function getEvidenceData() {
  return fetchJson<{
    files: Array<Record<string, string>>;
    chunks: Array<Record<string, string>>;
  }>(`/tenants/${DEMO_TENANT_ID}/evidence`);
}

export async function getDisclosureData() {
  return fetchJson<{
    requirements: Array<{ id: string; code: string; title: string; support_status: string }>;
    drafts: Array<{
      id: string;
      requirement_code: string;
      text: string;
      confidence: number;
      approval_state: string;
      citations: Array<{ type: string; id: string; source: string; page_anchor: string }>;
    }>;
    approvals: Array<{ id: string; target_id: string; state: string; reviewer: string }>;
    seed_example: {
      text: string;
      confidence: number;
      approval_state: string;
      citations: Array<{ type: string; id: string; source: string; page_anchor: string }>;
    };
  }>(`/tenants/${DEMO_TENANT_ID}/disclosures`);
}

export async function getQuestionnaireData() {
  return fetchJson<{
    questionnaires: Array<{ id: string; name: string; respondent_type: string; status: string }>;
    answers: Array<{
      id: string;
      question: string;
      answer: string;
      confidence: number;
      approval_state: string;
      citations: Array<{ chunk_id: string; source: string; page_anchor: string }>;
    }>;
    approvals: Array<{ id: string; target_id: string; state: string; reviewer: string }>;
  }>(`/tenants/${DEMO_TENANT_ID}/questionnaires`);
}

export async function getWorkflowData() {
  return fetchJson<{
    tasks: Array<{ id: string; title: string; owner: string; due_date: string; status: string; blocker?: string }>;
    approvals: Array<{ id: string; target_type: string; target_id: string; state: string; reviewer: string; comment?: string }>;
  }>("/workflows");
}

export async function getAuditLogData() {
  return fetchJson<{
    items: Array<{ id: string; event_type: string; resource_type: string; resource_id: string; created_at: string }>;
  }>(`/tenants/${DEMO_TENANT_ID}/audit-logs`);
}

function extractLiveItems(endpoint: string, data: any): string[] {
  switch (endpoint) {
    case "dashboard":
      return (data.readiness ?? []).map((item: any) => `${item.topic}: ${item.value}%`);
    case "regulations":
      return (data.items ?? []).map((item: any) => `${item.name} · ${item.region}`);
    case "reporting-periods":
      return (data.items ?? []).map((item: any) => `${item.label} · ${item.status}`);
    case "data-requests":
      return (data.items ?? []).map((item: any) => `${item.title} · ${item.status}`);
    case "metric-registry":
      return (data.items ?? []).map((item: any) => `${item.name} · threshold ${item.quality_threshold}`);
    case "emissions":
      return Object.entries(data.scopes ?? {}).map(([key, value]) => `${key}: ${value}`);
    case "materiality":
      return (data.topics ?? []).map((item: any) => `${item.topic} · score inputs ${item.severity}/${item.financial_materiality}`);
    case "disclosures":
      return (data.requirements ?? []).map((item: any) => `${item.code} · ${item.support_status}`);
    case "evidence":
      return (data.files ?? []).map((item: any) => `${item.filename} · ${item.status}`);
    case "questionnaires":
      return (data.questionnaires ?? []).map((item: any) => `${item.name} · ${item.status}`);
    case "workflows":
      return (data.tasks ?? []).map((item: any) => `${item.title} · ${item.status}`);
    case "audit-logs":
      return (data.items ?? []).map((item: any) => `${item.event_type} · ${item.created_at}`);
    case "security-settings":
      return (data.allowed_file_types ?? []).map((item: any) => `Allowed file type: ${item}`);
    default:
      return [];
  }
}

export async function getModuleData(moduleKey: keyof typeof modules, endpoint: string): Promise<ModulePageData> {
  const fallback = modules[moduleKey];
  try {
    const response = await fetch(`${API_BASE}/${endpoint}`, { cache: "no-store" });
    if (!response.ok) {
      return fallback;
    }
    const data = await response.json();
    const liveItems = extractLiveItems(endpoint, data);
    if (!liveItems.length) {
      return fallback;
    }
    return {
      ...fallback,
      panels: [
        {
          title: "Live API snapshot",
          items: liveItems.slice(0, 6),
          description: "Rendered from the FastAPI demo endpoint when available."
        },
        ...fallback.panels
      ]
    };
  } catch {
    return fallback;
  }
}
