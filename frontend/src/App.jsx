import { BrowserRouter, Routes, Route, Navigate } from "react-router-dom";
import { SignedIn, SignedOut } from "@clerk/clerk-react";
import { Toaster } from "react-hot-toast";
import Landing from "./pages/Landing";
import AuthPage from "./pages/AuthPage";
import Dashboard from "./pages/Dashboard";
import ReviewFlow from "./pages/ReviewFlow";
import ReviewDetail from "./pages/ReviewDetail";
import Settings from "./pages/Settings";
import { useState, useEffect } from "react";

export default function App() {
  const [dark, setDark] = useState(true);
  useEffect(() => { document.documentElement.classList.toggle("dark", dark); }, [dark]);

  return (
    <BrowserRouter>
      <Toaster position="top-right" toastOptions={{
        style: { background: "#1e293b", color: "#fff", border: "1px solid rgba(255,255,255,0.1)" }
      }} />
      <Routes>
        <Route path="/" element={<Landing dark={dark} setDark={setDark} />} />
        <Route path="/auth" element={<AuthPage />} />
        <Route path="/dashboard" element={<SignedIn><Dashboard dark={dark} setDark={setDark} /></SignedIn>} />
        <Route path="/review" element={<SignedIn><ReviewFlow /></SignedIn>} />
        <Route path="/review/:id" element={<SignedIn><ReviewDetail /></SignedIn>} />
        <Route path="/settings" element={<SignedIn><Settings /></SignedIn>} />
        <Route path="*" element={
          <><SignedOut><Navigate to="/" /></SignedOut><SignedIn><Navigate to="/dashboard" /></SignedIn></>
        } />
      </Routes>
    </BrowserRouter>
  );
}