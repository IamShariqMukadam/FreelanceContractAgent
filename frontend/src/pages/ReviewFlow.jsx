import { useState } from "react";
import { useAuth } from "@clerk/clerk-react";
import { useNavigate } from "react-router-dom";
import toast from "react-hot-toast";
import Layout from "../components/Layout";
import { Card, Button, Badge, Skeleton } from "../components/UI";
import { API, authFetch } from "../api";
import { Upload, MessageSquare, Loader2 } from "lucide-react";
import axios from "axios";

const toneMap = { High: "red", Medium: "amber", Low: "emerald" };

export default function ReviewFlow() {
  const { getToken } = useAuth();
  const nav = useNavigate();
  const [file, setFile] = useState(null);
  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [negotiating, setNegotiating] = useState(null);

  const handleUpload = async (e) => {
    const f = e.target.files[0];
    if (!f) return;
    setFile(f); setLoading(true); setResults([]);
    const formData = new FormData();
    formData.append("file", f);
    try {
      const res = await axios.post(`${API}/review`, formData);
      const data = res.data.results;
      for (let i = 0; i < data.length; i++) {
        await new Promise(r => setTimeout(r, 150));
        setResults(prev => [...prev, data[i]]);
      }
      const token = await getToken();
      await authFetch(token).post("/reviews", { filename: f.name, results: data });
      toast.success("Review saved to dashboard");
    } catch (err) {
      toast.error(err.response?.data?.detail || "Upload failed");
    }
    setLoading(false);
  };

  const negotiate = async (clause, riskType, idx) => {
    setNegotiating(idx);
    try {
      const res = await axios.post(`${API}/negotiate`, { clause, risk_type: riskType });
      setResults(prev => prev.map((r, i) => i === idx ? { ...r, counterproposal: res.data.counterproposal } : r));
    } catch { toast.error("Negotiation failed"); }
    setNegotiating(null);
  };

  return (
    <Layout>
      <h1 className="text-2xl font-bold mb-6">New Contract Review</h1>

      {!file && (
        <label className="flex flex-col items-center justify-center border-2 border-dashed border-indigo-400/30 rounded-2xl py-20 cursor-pointer hover:border-indigo-400 hover:bg-white/5 transition">
          <Upload className="w-8 h-8 text-indigo-400 mb-3" />
          <span className="font-medium">Upload a contract PDF</span>
          <input type="file" accept=".pdf" className="hidden" onChange={handleUpload} aria-label="Upload contract" />
        </label>
      )}

      {file && (
        <div className="space-y-4">
          <div className="flex justify-between items-center">
            <h2 className="font-medium">{file.name}</h2>
            <Button variant="ghost" onClick={() => nav("/dashboard")}>← Back to dashboard</Button>
          </div>

          {loading && results.length === 0 && [1,2,3].map(i => <Skeleton key={i} className="h-20" />)}

          {results.map((r, idx) => (
            <Card key={idx}>
              <div className="flex justify-between gap-4">
                <p className="text-sm text-slate-300 flex-1">{r.clause}</p>
                <Badge tone={toneMap[r.risk.risk_level] || "slate"}>{r.risk.risk_level}</Badge>
              </div>
              <p className="text-xs text-slate-500 mt-2">Confidence {(r.risk.classifier_confidence*100).toFixed(0)}% · {r.risk.matched_risk_type}</p>
              {r.risk.risk_level === "High" && !r.counterproposal && (
                <Button variant="ghost" className="mt-3" onClick={() => negotiate(r.clause, r.risk.matched_risk_type, idx)} disabled={negotiating === idx}>
                  {negotiating === idx ? <Loader2 className="w-4 h-4 animate-spin inline mr-2" /> : <MessageSquare className="w-4 h-4 inline mr-2" />}
                  Generate counter-proposal
                </Button>
              )}
              {r.counterproposal && (
                <div className="mt-3 bg-indigo-500/10 border border-indigo-400/20 rounded-lg p-3 text-sm">{r.counterproposal}</div>
              )}
            </Card>
          ))}
        </div>
      )}
    </Layout>
  );
}