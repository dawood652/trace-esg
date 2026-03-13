import { NextResponse } from "next/server";
import { DEMO_TENANT_ID } from "@/lib/api";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api";

export async function POST(request: Request) {
  const payload = await request.json();
  if (payload.value) {
    payload.value = Number(payload.value);
  }
  if (payload.completeness) {
    payload.completeness = Number(payload.completeness);
  }
  if (payload.evidence_count) {
    payload.evidence_count = Number(payload.evidence_count);
  }
  payload.anomaly_flag = payload.anomaly_flag === "true";
  const response = await fetch(`${API_BASE}/tenants/${DEMO_TENANT_ID}/metric-submissions`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const result = await response.json();
  return NextResponse.json(result, { status: response.status });
}
