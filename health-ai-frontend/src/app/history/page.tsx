"use client";
import { useEffect, useState } from "react";
import Header from "@/components/Header";
import api from "../lib/api";

export default function HistoryPage() {
  const [history, setHistory] = useState<any[]>([]);

  useEffect(() => {
    api.get("/api/history").then(res => {
      setHistory(res.data.history || []);
    });
  }, []);

  return (
    <div className="container">
      <Header />

      <h1>📜 Analysis History</h1>

      {history.length === 0 && <p>No analysis found</p>}

      <div style={{ marginTop: 20 }}>
        {history.map(item => (
          <div key={item.analysis_id} className="card" style={{ marginBottom: 16 }}>
            <p>
              <b>{item.comparison_type === "user_vs_self" ? "👤 Self" : "🧍 Normal"}</b>
              {" · "}
              {new Date(item.created_at).toLocaleString()}
            </p>

            <p>{item.ai_response.current_state}</p>

            <details>
              <summary>View details</summary>
              <ul>
                {item.ai_response.key_observations.map((o: string, i: number) => (
                  <li key={i}>{o}</li>
                ))}
              </ul>
            </details>
          </div>
        ))}
      </div>
    </div>
  );
}
