"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { navigation } from "@esg/shared/src/demo-data";
import type { ReactNode } from "react";

export function AppShell({ children }: { children: ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <p className="muted">TraceESG</p>
          <h1>Evidence-backed reporting for EU sustainability teams</h1>
          <p>Controlled workflows, source evidence, reviewer sign-off, and a visible audit trail.</p>
        </div>
        <nav className="nav">
          {navigation.map((item) => (
            <Link key={item.href} href={item.href} className={pathname === item.href ? "active" : ""}>
              {item.label}
            </Link>
          ))}
        </nav>
      </aside>
      <main className="main">{children}</main>
    </div>
  );
}
