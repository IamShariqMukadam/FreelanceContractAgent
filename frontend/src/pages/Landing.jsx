import { useNavigate } from "react-router-dom";
import { FileText, Shield, MessageSquare, Sun, Moon } from "lucide-react";
import { Button } from "../components/UI";

export default function Landing({ dark, setDark }) {
  const nav = useNavigate();
  return (
    <div className="min-h-screen bg-slate-950 text-white">
      <title>FreelanceContractAgent — AI Contract Review for Freelancers</title>
      <meta name="description" content="Upload any freelance contract and get instant AI-powered risk analysis and negotiation help." />

      <nav className="flex justify-between items-center px-8 py-5 border-b border-white/10">
        <span className="font-bold text-lg flex items-center gap-2"><FileText className="w-5 h-5 text-indigo-400" />FreelanceContractAgent</span>
        <div className="flex items-center gap-3">
          <button onClick={() => setDark(!dark)} aria-label="Toggle theme" className="p-2 rounded-lg hover:bg-white/10">
            {dark ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
          </button>
          <Button onClick={() => nav("/auth")}>Sign in</Button>
        </div>
      </nav>

      <header className="max-w-3xl mx-auto text-center py-24 px-6">
        <h1 className="text-4xl md:text-5xl font-bold tracking-tight">Never sign a bad contract again</h1>
        <p className="text-slate-400 mt-4 text-lg">AI-fine-tuned legal analysis, risk scoring, and negotiation help — built for the 56M freelancers with no lawyer.</p>
        <Button onClick={() => nav("/auth")} className="mt-8 text-base px-6 py-3">Get started free →</Button>
      </header>

      <section className="max-w-5xl mx-auto grid md:grid-cols-3 gap-6 px-6 pb-24">
        {[
          { icon: Shield, title: "Risk Scoring", desc: "Fine-tuned legal model flags high-risk clauses with confidence scores." },
          { icon: MessageSquare, title: "Negotiation Help", desc: "Get professional counter-proposals generated instantly." },
          { icon: FileText, title: "Dispute Evidence", desc: "Compile timelines and evidence if things go wrong." }
        ].map((f, i) => (
          <div key={i} className="rounded-xl border border-white/10 p-6 hover:border-indigo-400/50 transition">
            <f.icon className="w-6 h-6 text-indigo-400 mb-3" />
            <h3 className="font-semibold mb-1">{f.title}</h3>
            <p className="text-slate-400 text-sm">{f.desc}</p>
          </div>
        ))}
      </section>
    </div>
  );
}