import Link from "next/link";

export default function WelcomePage() {
  return (
    <main className="min-h-screen bg-[#0B1018] text-white">

      <div className="flex min-h-screen flex-col
                      items-center justify-center
                      px-7 text-center">

        <div className="mb-6 rounded-full border
                        border-green-700 bg-green-950
                        px-4 py-2 text-sm text-green-400">
          AI-Powered Finance Research & Analysis System
        </div>

        <h1 className="max-w-4xl text-5xl font-bold
                       leading-tight md:text-7xl">
          FinSight
          <span className="text-green-400"> AI</span>
        </h1>

        <p className="mt-6 max-w-xl text-lg text-gray-400">
          Explore company financials, analyze stock
          performance, and generate intelligent
          research reports using AI agents.
        </p>

        <Link
          href="/dashboard"
          className="mt-8 rounded-xl bg-green-600
                     px-8 py-4 text-lg font-semibold
                     transition hover:bg-green-700"
        >
          Get Started →
        </Link>

      </div>
    </main>
  );
}