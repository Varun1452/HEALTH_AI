"use client";
import Link from "next/link";

export default function Header() {
  return (
    <div style={{
      display: "flex",
      justifyContent: "space-between",
      alignItems: "center",
      marginBottom: 30
    }}>
      <h2>🫀 Health AI</h2>

      <div style={{ display: "flex", gap: 12 }}>
        <Link href="/dashboard">Dashboard</Link>
        <Link href="/upload-self">Analyze Self</Link>
        <Link href="/upload-normal">Analyze Normal</Link>
        <Link href="/history">History</Link>
      </div>
    </div>
  );
}
