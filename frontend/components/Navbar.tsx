
import {  UserCircle } from "lucide-react";

export default function Topbar() {
  return (
    <header className="flex h-20 items-center justify-between border-b border-slate-200 bg-[#F8FAFC]  px-8">

      {/* Page title */}
      

      {/* top section */}
      <div className="flex justify-end items-center gap-5 w-full">
    
        {/* Profile */}
        <button aria-label="User profile">
          <UserCircle size={28} className="text-slate-600" />
        </button>

      </div>
    </header>
  );
}
