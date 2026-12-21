
import Sidebar from "@/components/Sidebar";
import Navbar from "@/components/Navbar";

export default function Home() {
  return (
    <div className="flex min-h-screen bg-[#F5F7F5] ">

      {/* Left sidebar */}
      <Sidebar />

      {/* Main area */}
      <div className="flex min-w-0 flex-1 flex-col">

        {/* Top navigation */}
        <Navbar />

        {/* Dashboard content */}
        <main className="flex-1 p-8">

          <h1 className="text-2xl font-bold text-slate-800">
            Welcome to FinSight AI
          </h1>

          <p className="mt-2 text-slate-500">
            Your intelligent financial research assistant.
          </p>

          {/* Dashboard placeholder */}
          <div className="mt-8 rounded-xl border border-slate-200 bg-white p-8">
            <h2 className="text-lg font-semibold text-slate-800">
              Start Your Financial Research
            </h2>

            <p className="mt-2 text-sm text-slate-500">
              Search for an Indian company to explore its financial
              performance and generate AI-powered insights.
            </p>
          </div>

        </main>

      </div>
    </div>
  );
}
