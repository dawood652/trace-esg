from __future__ import annotations

import json
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[4]
DEMO_FILE = ROOT / "seed" / "demo_tenant.json"


def load_demo_data() -> dict[str, Any]:
    with DEMO_FILE.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def get_dashboard() -> dict[str, Any]:
    demo = load_demo_data()
    return {
        "tenant": demo["tenant"],
        "readiness": demo["dashboard"]["readiness"],
        "kpi_trends": demo["dashboard"]["kpi_trends"],
        "approval_bottlenecks": demo["dashboard"]["approval_bottlenecks"],
        "timeline": demo["dashboard"]["timeline"],
    }


def list_module(module_name: str) -> list[dict[str, Any]]:
    demo = load_demo_data()
    return demo.get(module_name, [])


def get_security_settings() -> dict[str, Any]:
    demo = load_demo_data()
    return demo["security_settings"]
