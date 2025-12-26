// components/Sidebar.tsx
"use client";

import Link from "next/link";

export default function Sidebar() {
  return (
    <aside style={styles.sidebar}>
      <h2 style={styles.logo}>HealthAI</h2>

      <nav>
        <Link href="/dashboard">Dashboard</Link>
        <Link href="/upload">Compare (Self)</Link>
        <Link href="/upload-normal">Compare (Normal)</Link>
        <Link href="/history">History</Link>
      </nav>
    </aside>
  );
}

const styles = {
  sidebar: {
    width: 220,
    background: "#111827",
    color: "#fff",
    minHeight: "100vh",
    padding: 20,
  },
  logo: {
    fontSize: 22,
    fontWeight: 700,
    marginBottom: 30,
  },
};
