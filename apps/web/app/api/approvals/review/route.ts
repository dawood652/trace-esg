import { NextResponse } from "next/server";
import { DEMO_TENANT_ID } from "@/lib/api";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api";

export async function POST(request: Request) {
  const payload = await request.json();
  const approvalId = payload.approval_id;
  delete payload.approval_id;
  const response = await fetch(`${API_BASE}/tenants/${DEMO_TENANT_ID}/approvals/${approvalId}/review`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload)
  });
  const result = await response.json();
  return NextResponse.json(result, { status: response.status });
}
