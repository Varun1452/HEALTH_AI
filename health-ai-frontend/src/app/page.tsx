"use client";

import { useRouter } from "next/navigation";

export default function HomePage() {
  const router = useRouter();

  return (
    <div style={{ padding: 40 }}>
      <h1>Health AI Analyzer</h1>
      <p>Analyze Apple Health XML using AI</p>

      <button onClick={() => router.push("/login")}>Login</button>
      <button onClick={() => router.push("/signup")} style={{ marginLeft: 10 }}>
        Signup
      </button>
    </div>
  );
}
