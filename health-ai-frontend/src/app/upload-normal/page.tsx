"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import Header from "@/components/Header";
import api from "../lib/api";

export default function UploadNormalPage() {
  const router = useRouter();
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);

  const submit = async () => {
    if (!file) {
      alert("Please upload Apple Health XML file");
      return;
    }

    setLoading(true);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const res = await api.post("/api/compare-normal", formData);
      setResult(res.data.ai_analysis);
    } catch (err: any) {
      if (err.response?.status === 429) {
        alert("⚠️ Daily AI limit reached. Please try again tomorrow.");
      } else {
        alert(
          err.response?.data?.detail ||
            "Analysis failed. Please upload valid Apple Health XML."
        );
      }
    } finally {
      setLoading(false);
    }
  };



  return (
    <div className="container">
      <Header />

      <div className="card">
        <h1>🧍 User vs Normal Comparison</h1>
        <p>
          Upload your Apple Health XML and compare your last 7 days with a
          normal healthy human baseline.
        </p>

        <input
          type="file"
          accept=".xml"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
        />

        <br />
        <br />

        <button className="secondary-btn" onClick={submit} disabled={loading}>
          {loading ? "Comparing..." : "Upload & Compare"}
        </button>

        {loading && (
          <p style={{ marginTop: 10 }}>⏳ AI is comparing your data...</p>
        )}
      </div>

      {result && (
        <div className="card" style={{ marginTop: 20 }}>
          <h2>🧠 AI Insights</h2>

          <p>
            <b>Status:</b> {result.current_state}
          </p>

          <ul>
            {result.key_observations.map((obs: string, i: number) => (
              <li key={i}>✅ {obs}</li>
            ))}
          </ul>

          <p>{result.ai_explanation}</p>

          <p>
            💡 <b>Suggestion:</b> {result.one_suggestion}
          </p>
        </div>
      )}
    </div>
  );
}
