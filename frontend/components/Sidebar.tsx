
import {
  LayoutDashboard,
  Building2,
  Bot,
  FileText,
  History,
  Settings,
  ChartNoAxesCombined,
} from "lucide-react";

export default function Sidebar() {
  return (
    <aside className="flex min-h-screen w-60 flex-col bg-[#173C31] p-5 text-white">

      {/* Logo */}
      <div className="mb-10 flex items-center gap-2">
        <ChartNoAxesCombined size={25} className="text-emerald-400" />
        <h1 className="text-xl font-bold">
         FinSight<span className="text-emerald-400">AI</span>
        </h1>
      </div>

      {/* Navigation */}
      <nav className="flex flex-col gap-2">

        <button className="flex items-center gap-3 rounded-lg bg-emerald-600 px-4 py-3 text-left">
          <LayoutDashboard size={19} />
          Dashboard
        </button>

        <button className="flex items-center gap-3 rounded-lg px-4 py-3 text-slate-300 hover:bg-white/10">
          <Building2 size={19} />
          Companies
        </button>

        <button className="flex items-center gap-3 rounded-lg px-4 py-3 text-slate-300 hover:bg-white/10">
          <Bot size={19} />
          AI Research
        </button>

        <button className="flex items-center gap-3 rounded-lg px-4 py-3 text-slate-300 hover:bg-white/10">
          <FileText size={19} />
          Saved Reports
        </button>

        <button className="flex items-center gap-3 rounded-lg px-4 py-3 text-slate-300 hover:bg-white/10">
          <History size={19} />
          Research History
        </button>

      </nav>

      {/* Bottom settings */}
      {/* top line */}
      <div className="mt-auto border-t border-white/15 pt-5">
        <button className="flex items-center gap-2 px-4 py-2 text-slate-300 hover:text-white">
          <Settings size={19} />
          Settings
        </button>
      </div>

    </aside>
  );
}
