export const Button = ({ children, variant = "primary", className = "", ...props }) => {
  const styles = {
    primary: "bg-indigo-600 hover:bg-indigo-500 text-white",
    ghost: "bg-transparent hover:bg-white/10 text-slate-300",
    danger: "bg-red-600 hover:bg-red-500 text-white"
  };
  return (
    <button {...props}
      className={`px-4 py-2 rounded-lg text-sm font-medium transition focus:outline-none focus:ring-2 focus:ring-indigo-400 disabled:opacity-50 ${styles[variant]} ${className}`}>
      {children}
    </button>
  );
};

export const Card = ({ children, className = "" }) => (
  <div className={`rounded-xl border border-white/10 bg-white/5 backdrop-blur p-5 ${className}`}>{children}</div>
);

export const Badge = ({ children, tone = "slate" }) => {
  const tones = { red: "bg-red-500/20 text-red-300", amber: "bg-amber-500/20 text-amber-300",
    emerald: "bg-emerald-500/20 text-emerald-300", slate: "bg-slate-500/20 text-slate-300" };
  return <span className={`text-xs font-semibold px-2.5 py-1 rounded-full ${tones[tone]}`}>{children}</span>;
};

export const Skeleton = ({ className = "" }) => (
  <div className={`animate-pulse bg-white/10 rounded-lg ${className}`} />
);