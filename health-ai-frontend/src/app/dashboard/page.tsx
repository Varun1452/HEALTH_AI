"use client";

import { useRouter } from "next/navigation";

export default function Dashboard() {
  const router = useRouter();

  const logout = () => {
    localStorage.removeItem("access_token");
    router.push("/login");
  };

  return (
    <div
      style={{
        minHeight: "100vh",
        background: "linear-gradient(135deg, #e0f2fe, #f8fafc)",
        padding: 30,
      }}
    >
      <h1 style={{ textAlign: "center", marginBottom: 30 }}>
        🧠 Health AI Dashboard
      </h1>

      <div
        style={{
          display: "grid",
          gridTemplateColumns: "repeat(auto-fit, minmax(260px, 1fr))",
          gap: 20,
          maxWidth: 900,
          margin: "0 auto",
        }}
      >
        {/* User vs Self */}
        <div style={cardStyle}>
          <h2>📊 User vs Self</h2>
          <p>
            Compare your last 7 days with your own baseline and track personal
            improvements.
          </p>
          <button style={primaryBtn} onClick={() => router.push("/upload-self")}>
            Analyze
          </button>
        </div>

        {/* User vs Normal */}
        <div style={cardStyle}>
          <h2>🧍 User vs Normal</h2>
          <p>
            Compare your health metrics against a normal healthy human baseline.
          </p>
          <button
            style={primaryBtn}
            onClick={() => router.push("/upload-normal")}
          >
            Compare
          </button>
        </div>

        {/* History */}
        <div style={cardStyle}>
          <h2>🕒 History</h2>
          <p>View all your past AI health analyses in one timeline.</p>
          <button style={primaryBtn} onClick={() => router.push("/history")}>
            View History
          </button>
        </div>
      </div>

      <div style={{ textAlign: "center", marginTop: 40 }}>
        <button
          onClick={logout}
          style={{
            background: "#ef4444",
            color: "#fff",
            border: "none",
            padding: "10px 20px",
            borderRadius: 6,
            cursor: "pointer",
          }}
        >
          Logout
        </button>
      </div>
    </div>
  );
}

/* 🔹 Styles */
const cardStyle: React.CSSProperties = {
  background: "#fff",
  padding: 20,
  borderRadius: 12,
  boxShadow: "0 10px 25px rgba(0,0,0,0.08)",
  display: "flex",
  flexDirection: "column",
  justifyContent: "space-between",
};

const primaryBtn: React.CSSProperties = {
  marginTop: 15,
  background: "#2563eb",
  color: "#fff",
  border: "none",
  padding: "10px",
  borderRadius: 6,
  cursor: "pointer",
};
