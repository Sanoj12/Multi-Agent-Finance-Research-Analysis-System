"use client";

import { useState } from "react";
//import { useRouter } from "next/router";
import { useRouter } from "next/navigation";

import { Search, Sparkles } from "lucide-react";

export default function ResearchForm() {

  const [company, setCompany] = useState("");
  const [question, setQuestion] = useState("");
  const [loading,setLoading] = useState(false);
  const [result,setResult] = useState<any>(null);
  const [error,setError] = useState("");

  const router = useRouter();
 


  async function handleSubmit() {

  console.log("Company:", company);
  console.log("Question:", question);

  console.log(
    "API URL:",
    process.env.NEXT_PUBLIC_API_URL
  );

  setLoading(true);
  setError("");
  setResult(null);

  try {
    const response = await fetch(
      `${process.env.NEXT_PUBLIC_API_URL}/api/analyze`,
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({
          user_query: question,
          ticker: company
        })
      }
    );

    console.log("Response status:", response.status);

    const result = await response.json();

  

    console.log("Backend response:", result);

    if (!response.ok) {
      throw new Error(
        result.detail || `API error: ${response.status}`
      );
    }

    //store the result
    sessionStorage.setItem(
      "financeResult",
      JSON.stringify({data:result.data,ticker:company,query:question})
      
    );


    setResult(result.data);
    console.log(result)

    //navigate to result dashboard
    router.push("/results")

  } catch (err) {
    console.error("API Error:", err);

    if (err instanceof Error) {
      setError(err.message);
    }
  } finally {
    setLoading(false);
  }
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
          Company Ticker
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
        disabled={!company.trim() || !question.trim() || loading}
        className="mt-5 flex items-center gap-2 rounded-lg bg-green-600 px-6 py-3 font-medium text-white transition hover:bg-green-700 disabled:cursor-not-allowed disabled:opacity-50"
      >
        <Sparkles size={18} />
           {loading ? "Analyzing..." : "Generate Analysis"}
      </button>

      {error && (
        <p className="mt-4 text-sm text-red-400">
          {error}
        </p>
      )}
      

    </div>
  );
}