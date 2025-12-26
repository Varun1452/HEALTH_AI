"use client";

import Link from "next/link";

export default function Navbar() {
  return (
    <nav style={{
      padding: "16px 32px",
      borderBottom: "1px solid #e5e7eb",
      display: "flex",
      justifyContent: "space-between",
      background: "#ffffff"
    }}>
      <Link href="/" style={{ fontWeight: 700, color: "#4F46E5" }}>
        HealthAI
      </Link>

      <div style={{ display: "flex", gap: 20 }}>
        <Link href="/analyze">Analyze</Link>
        <Link href="/history">History</Link>
      </div>
    </nav>
  );
}
