import "./globals.css";
import type { ReactNode } from "react";

export const metadata = {
  title: "TraceESG",
  description: "Enterprise ESG reporting platform for evidence-backed reporting, reviewer sign-off, and audit-ready workflows."
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
