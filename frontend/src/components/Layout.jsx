import { useNavigate, useLocation } from "react-router-dom";
import { UserButton } from "@clerk/clerk-react";
import { FileText, LayoutDashboard, Settings as SettingsIcon, Sun, Moon } from "lucide-react";

export default function Layout({ children, dark, setDark }) {
  const nav = useNavigate();
  const loc = useLocation();
  const links = [
    { to: "/dashboard", label: "Dashboard", icon: LayoutDashboard },
    { to: "/settings", label: "Settings", icon: SettingsIcon }
  ];
  return (
    <div className="min-h-screen bg-slate-950 text-white flex flex-col md:flex-row">
      <aside className="md:w-56 border-b md:border-b-0 md:border-r border-white/10 p-4 flex md:flex-col justify-between">
        <div>
          <div className="font-bold flex items-center gap-2 mb-6 px-2"><FileText className="w-5 h-5 text-indigo-400" />FCA</div>
          <nav className="flex md:flex-col gap-1">
            {links.map(l => (
              <button key={l.to} onClick={() => nav(l.to)}
                className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm transition ${loc.pathname === l.to ? "bg-indigo-600" : "hover:bg-white/10"}`}>
                <l.icon className="w-4 h-4" />{l.label}
              </button>
            ))}
          </nav>
        </div>
        <div className="flex items-center gap-3">
          <button onClick={() => setDark(!dark)} aria-label="Toggle theme" className="p-2 rounded-lg hover:bg-white/10">
            {dark ? <Sun className="w-4 h-4" /> : <Moon className="w-4 h-4" />}
          </button>
          <UserButton />
        </div>
      </aside>
      <main className="flex-1 p-6 md:p-10">{children}</main>
    </div>
  );
}