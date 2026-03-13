import { NextResponse } from "next/server";
import { DEMO_TENANT_ID } from "@/lib/api";

const API_BASE = process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api";

export async function POST(request: Request) {
  const formData = await request.formData();
  const response = await fetch(`${API_BASE}/tenants/${DEMO_TENANT_ID}/evidence/upload`, {
    method: "POST",
    body: formData
  });
  const payload = await response.json();
  return NextResponse.json(payload, { status: response.status });
}
