"use client";
import { useState } from "react";
import Header from "@/components/Header";
import api from "../lib/api";

export default function UploadSelf() {
  const [file, setFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState<any>(null);

  const submit = async () => {
    if (!file) return alert("Upload Apple Health XML");

    setLoading(true);
    const form = new FormData();
    form.append("file", file);

    try {
      const res = await api.post("/api/analyze-xml", form);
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
        <h1>📊 Analyze Yourself</h1>
        <p>Upload Apple Health XML to compare with your own baseline</p>

        <input
          type="file"
          onChange={(e) => setFile(e.target.files?.[0] || null)}
        />

        <br />
        <br />

        <button className="primary-btn" onClick={submit}>
          {loading ? "Analyzing..." : "Upload & Analyze"}
        </button>

        {loading && <p>⏳ AI is analyzing your health...</p>}
      </div>

      {result && (
        <div className="card" style={{ marginTop: 20 }}>
          <h2>🧠 AI Insights</h2>

          <p>
            <b>Status:</b> {result.current_state}
          </p>

          <ul>
            {result.key_observations.map((o: string, i: number) => (
              <li key={i}>✅ {o}</li>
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
