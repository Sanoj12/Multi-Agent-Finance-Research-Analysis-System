import { UserCircle } from "lucide-react";

export default function Topbar() {
  return (
    <header className="flex h-20 items-center bg-[#0B1018] px-8">

      <div className="flex w-full items-center justify-between">

    
        <div>
          <h1 className="text-lg font-semibold text-white">
            Welcome to FinSight AI
          </h1>

          <p className="mt-1 text-sm text-slate-400">
            Turn Financial Data Into Intelligent Decisions.
          </p>
        </div>

        {/* Profile */}
        <button
          aria-label="User profile"
          className="rounded-full p-2 transition hover:bg-slate-800"
        >
          <UserCircle size={28} className="text-slate-400" />
        </button>

      </div>
    </header>
  );
}