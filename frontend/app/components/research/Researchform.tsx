"use client";

import { useState } from "react";
import { Search, Sparkles } from "lucide-react";

export default function ResearchForm() {

  const [company, setCompany] = useState("");
  const [question, setQuestion] = useState("");

  function handleSubmit() {

    console.log({
      ticker: company,
      user_query: question,
    });

  }

  return (
    <div className="rounded-xl border border-slate-800 bg-[#111827] p-6">

      <h2 className="text-xl font-semibold text-white">
        Company Research
      </h2>

      <p className="mt-2 text-sm text-slate-400">
        Select a company and ask your financial question.
      </p>

      {/* Company input */}
      <div className="mt-6">

        <label className="mb-2 block text-sm text-slate-300">
          Company Name / Ticker
        </label>

        <div className="flex items-center gap-3 rounded-lg border border-slate-700 bg-[#0B1018] px-4">

          <Search size={20} className="text-slate-500" />

          <input
            type="text"
            placeholder="Search company (e.g. TCS.NS)"
            value={company}
            onChange={(e) => setCompany(e.target.value)}
            className="w-full bg-transparent py-3 text-white outline-none placeholder:text-slate-500"
          />

        </div>

      </div>

      {/* Question input */}
      <div className="mt-5">

        <label className="mb-2 block text-sm text-slate-300">
          Ask your question
        </label>

        <textarea
          placeholder="Example: Analyze the revenue and profitability of TCS..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          className="h-32 w-full resize-none rounded-lg border border-slate-700 bg-[#0B1018] p-4 text-white outline-none placeholder:text-slate-500 focus:border-green-500"
        />

      </div>

      {/* Generate button */}
      <button
        onClick={handleSubmit}
        disabled={!company.trim() || !question.trim()}
        className="mt-5 flex items-center gap-2 rounded-lg bg-green-600 px-6 py-3 font-medium text-white transition hover:bg-green-700 disabled:cursor-not-allowed disabled:opacity-50"
      >
        <Sparkles size={18} />
        Generate Analysis
      </button>

    </div>
  );
}