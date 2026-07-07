import { useEffect, useState } from "react";
import { useAuth } from "@clerk/clerk-react";
import { useNavigate } from "react-router-dom";
import toast from "react-hot-toast";
import Layout from "../components/Layout";
import { Card, Button, Badge, Skeleton } from "../components/UI";
import { authFetch } from "../api";
import { Upload, FileText } from "lucide-react";

export default function Dashboard({ dark, setDark }) {
  const { getToken } = useAuth();
  const nav = useNavigate();
  const [reviews, setReviews] = useState(null);
  const [usage, setUsage] = useState(null);
  const [query, setQuery] = useState("");

  useEffect(() => {
    (async () => {
      try {
        const token = await getToken();
        const api = authFetch(token);
        const [r1, r2] = await Promise.all([api.get("/reviews"), api.get("/usage")]);
        setReviews(r1.data);
        setUsage(r2.data);
      } catch { toast.error("Failed to load dashboard"); }
    })();
  }, [getToken]);

  const filtered = reviews?.filter(r => r.filename.toLowerCase().includes(query.toLowerCase()));

  return (
    <Layout dark={dark} setDark={setDark}>
      <div className="flex justify-between items-center mb-8 flex-wrap gap-4">
        <div>
          <h1 className="text-2xl font-bold">Your Reviews</h1>
          {usage && <p className="text-slate-400 text-sm mt-1">{usage.used}/{usage.limit} reviews used this month</p>}
        </div>
        <Button onClick={() => nav("/review")}><Upload className="w-4 h-4 inline mr-2" />New review</Button>
      </div>

      {usage && (
        <div className="w-full h-2 bg-white/10 rounded-full mb-8 overflow-hidden">
          <div className="h-full bg-indigo-500 transition-all" style={{ width: `${Math.min(100, (usage.used/usage.limit)*100)}%` }} />
        </div>
      )}

      <input value={query} onChange={e => setQuery(e.target.value)} placeholder="Search by filename..."
        aria-label="Search reviews"
        className="w-full mb-6 px-4 py-2 rounded-lg bg-white/5 border border-white/10 focus:outline-none focus:ring-2 focus:ring-indigo-400 text-sm" />

      {!reviews && (
        <div className="grid md:grid-cols-2 gap-4">
          {[1,2,3,4].map(i => <Skeleton key={i} className="h-24" />)}
        </div>
      )}

      {reviews && filtered.length === 0 && (
        <Card className="text-center py-16">
          <FileText className="w-10 h-10 text-slate-500 mx-auto mb-3" />
          <p className="text-slate-400">No reviews yet. Upload your first contract to get started.</p>
        </Card>
      )}

      {reviews && filtered.length > 0 && (
        <div className="grid md:grid-cols-2 gap-4">
          {filtered.map(r => (
            <Card key={r.id} className="cursor-pointer hover:border-indigo-400/50 transition" >
              <div onClick={() => nav(`/review/${r.id}`)}>
                <div className="flex justify-between items-start">
                  <h3 className="font-medium">{r.filename}</h3>
                  {r.high_risk_count > 0 && <Badge tone="red">{r.high_risk_count} high risk</Badge>}
                </div>
                <p className="text-slate-400 text-xs mt-2">{r.clause_count} clauses · {new Date(r.created_at).toLocaleDateString()}</p>
              </div>
            </Card>
          ))}
        </div>
      )}
    </Layout>
  );
}