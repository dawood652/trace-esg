#!/usr/bin/env python3

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
demo_file = ROOT / "seed" / "demo_tenant.json"

with demo_file.open("r", encoding="utf-8") as handle:
    data = json.load(handle)

print("Seed summary")
print(f"Tenant: {data['tenant']['name']}")
print(f"Users: {len(data['users'])}")
print(f"Regulations: {len(data['regulations'])}")
print(f"Metrics: {len(data['metric_definitions'])}")
print(f"Evidence files: {len(data['evidence_files'])}")
