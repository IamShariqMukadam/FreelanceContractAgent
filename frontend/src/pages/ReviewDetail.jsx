import { useEffect, useState } from "react";
import { useParams, useNavigate } from "react-router-dom";
import { useAuth } from "@clerk/clerk-react";
import toast from "react-hot-toast";
import Layout from "../components/Layout";
import { Card, Button, Badge, Skeleton } from "../components/UI";
import { authFetch, API } from "../api";
import { Download } from "lucide-react";

const toneMap = { High: "red", Medium: "amber", Low: "emerald" };

export default function ReviewDetail() {
  const { id } = useParams();
  const { getToken } = useAuth();
  const nav = useNavigate();
  const [review, setReview] = useState(null);

  useEffect(() => {
    (async () => {
      try {
        const token = await getToken();
        const res = await authFetch(token).get(`/reviews/${id}`);
        setReview(res.data);
      } catch { toast.error("Failed to load review"); }
    })();
  }, [id, getToken]);

  const exportPdf = async () => {
    const token = await getToken();
    window.open(`${API}/reviews/${id}/export?token=${token}`, "_blank");
    toast.success("Preparing PDF...");
  };

  if (!review) return <Layout><Skeleton className="h-64" /></Layout>;

  return (
    <Layout>
      <div className="flex justify-between items-center mb-6">
        <Button variant="ghost" onClick={() => nav("/dashboard")}>← Back</Button>
        <Button onClick={exportPdf}><Download className="w-4 h-4 inline mr-2" />Export PDF</Button>
      </div>
      <h1 className="text-xl font-bold mb-6">{review.filename}</h1>
      <div className="space-y-4">
        {review.results.map((r, idx) => (
          <Card key={idx}>
            <div className="flex justify-between gap-4">
              <p className="text-sm text-slate-300 flex-1">{r.clause}</p>
              <Badge tone={toneMap[r.risk.risk_level] || "slate"}>{r.risk.risk_level}</Badge>
            </div>
            {r.counterproposal && <div className="mt-3 bg-indigo-500/10 border border-indigo-400/20 rounded-lg p-3 text-sm">{r.counterproposal}</div>}
          </Card>
        ))}
      </div>
    </Layout>
  );
}