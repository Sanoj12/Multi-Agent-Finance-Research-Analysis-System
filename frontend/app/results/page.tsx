
"use client";

import Sidebar from "../components/Sidebar";
import Navbar from "../components/Navbar";

import { useEffect, useState } from "react";
import FinancialChart from "../components/charts/FinancialChart";
import type {
  FinancialValue,
  ChartResponse
} from "@/app/types/finance";


type AnalysisResponse = ChartResponse & {
   fundamental_analysis?:ChartResponse["fundamental_data"]
   technical_analysis?:ChartResponse["technical_data"];
   report?:{
    summary?:string
   };
   sumaary?:string;
}

type Saved = {
  data?: AnalysisResponse;
  ticker: string;
  query: string;
};

const card =
  "rounded-xl border border-slate-800 bg-[#111827] p-6";

export default function DashboardPage() {
  const [saved, setSaved] = useState<Saved | null>(null);
  const [loading, setLoading] = useState(true);
  

  useEffect(() => {
  const timer = setTimeout(() => {
    try {
      const storedData = sessionStorage.getItem("financeResult");

      if (storedData) {
        setSaved(JSON.parse(storedData));
      }
    } catch (error) {
      console.error("Error loading financial data:", error);
    } finally {
      setLoading(false);
    }
  }, 0);

  return () => clearTimeout(timer);
}, []);
 

  // Loading state
  if (loading) {
    return (
      <div className="min-h-screen bg-[#0B1018] flex items-center justify-center text-slate-400">
        Loading financial dashboard...
      </div>
    );
  }

  // No data state
  if (!saved?.data) {
    return (
      <div className="min-h-screen bg-[#0B1018] flex items-center justify-center text-slate-400">
        No financial data available
      </div>
    );
  }

  const { ticker, query } = saved;

  // Extract complete API response
  const response = saved.data;

  // Fundamental data
  const fundamental =
    response.fundamental_data ??
    response.fundamental_analysis ??
    null;

  const fundamental_company = fundamental?.company_info;

  // Technical data
  const technical =
    response.technical_data ??
    response.technical_analysis ??
    null;

  const technical_company = technical?.company_info;

  // Stock records (support both backend field names)
  const stockRecords =
    technical?.stock_data ??
    technical?.stock_prices ??
    [];

  // Chart input
  const chartInput = {
    user_query: response.user_query ?? query,
    fundamental_data: fundamental,
    technical_data: technical,
  };

  // Fundamental metrics
  const fundamentalMetrics = [
    {
      label: "Total Assets",
      value: fundamental?.balance_sheet?.[0]?.total_assets,
    },
    {
      label: "Total Revenue",
      value: fundamental?.income_statement?.[0]?.operating_revenue,
    },
    {
      label: "Net Income",
      value: fundamental?.income_statement?.[0]?.net_income,
    },
  ];

  // Latest technical stock record
  const latestStock =
    stockRecords.length > 0
      ? stockRecords[stockRecords.length - 1]
      : null;

  // Technical metrics
  const technicalMetrics = [
    {
      label: "Open",
      value: latestStock?.open,
    },
    {
      label: "High",
      value: latestStock?.high,
    },
    {
      label: "Low",
      value: latestStock?.low,
    },
    {
      label: "Close",
      value: latestStock?.close,
    },
    {
      label: "Volume",
      value: latestStock?.volume,
    },
  ];

  // Financial value formatter
  const formatCrores = (value?: FinancialValue) => {
    if (value == null || !Number.isFinite(Number(value))) {
      return "N/A";
    }

    return `₹${(
      Number(value) / 10000000
    ).toLocaleString("en-IN", {
      maximumFractionDigits: 2,
    })} Cr`;
  };

  // Technical value formatter
  const formatTechnicalValue = (value?: FinancialValue) => {
    if (value == null || !Number.isFinite(Number(value))) {
      return "N/A";
    }

    return Number(value).toLocaleString("en-IN", {
      maximumFractionDigits: 2,
    });
  };

  // AI summary
  const summary =
    response.report?.summary ??
    response.report?.summary ??
    saved.data?.report?.summary ??
    "No summary returned";

  return (
    <div className="min-h-screen bg-[#0B1018] text-white">

      {/* SIDEBAR */}

      <aside className="fixed left-0 top-0 z-50 hidden h-screen w-64 border-r border-slate-800 bg-[#111827] md:block">
        <Sidebar />
      </aside>

      <div className="min-h-screen md:ml-64">

        {/* TOP NAVBAR */}

        <header className="sticky top-0 z-40 h-16 border-b border-slate-800 bg-[#111827]">
          <Navbar />
        </header>

        {/* DASHBOARD CONTENT */}

        <main className="space-y-8 p-4 sm:p-6 lg:p-8">

          {/* COMPANY INFORMATION */}

          <section className={card}>

            <h1 className="text-3xl font-bold text-white">
              {fundamental_company?.longName ??
                technical_company?.longName ??
                ticker ??
                "Company"}
            </h1>

            <p className="mt-2 text-slate-400">
              {ticker?.toUpperCase() ?? "N/A"} ·{" "}
              {fundamental_company?.sector ??
                technical_company?.sector ??
                "Sector N/A"}
            </p>

            <p className="mt-2 text-slate-400">
              {fundamental_company?.industry ??
                technical_company?.industry ??
                "N/A"}
            </p>

            <p className="mt-3 text-slate-300">
              Query: {query ?? "N/A"}
            </p>

          </section>

          {/* FUNDAMENTAL METRICS */}

          {fundamental && fundamentalMetrics.length > 0 && (
            <section>

              <h2 className="mb-4 text-xl font-semibold text-white">
                Fundamental Metrics
              </h2>

              <div className="grid gap-5 md:grid-cols-3">

                {fundamentalMetrics.map((metric) => (

                  <div key={metric.label} className={card}>

                    <p className="text-sm text-slate-400">
                      {metric.label}
                    </p>

                    <p className="mt-2 text-2xl font-semibold text-emerald-400">
                      {formatCrores(metric.value)}
                    </p>

                  </div>

                ))}

              </div>

            </section>
          )}

          {/* TECHNICAL METRICS */}

          {technical && technicalMetrics.length > 0 && (
            <section>

              <h2 className="mb-4 text-xl font-semibold text-white">
                Technical Metrics (OHLCV)
              </h2>

              <div className="grid grid-cols-2 gap-5 md:grid-cols-3 xl:grid-cols-5">

                {technicalMetrics.map((metric) => (

                  <div key={metric.label} className={card}>

                    <p className="text-sm text-slate-400">
                      {metric.label}
                    </p>

                    <p className="mt-2 break-words text-xl font-semibold text-white">
                      {formatTechnicalValue(metric.value)}
                    </p>

                  </div>

                ))}

              </div>

              <p className="mt-3 text-sm text-slate-500">
                Latest available stock record:{" "}
                {latestStock?.report_date ?? "N/A"}
              </p>

            </section>
          )}

          {/* FINANCIAL CHART */}

          <section className={card}>

            <h2 className="mb-4 text-xl font-semibold text-white">
              Financial Trend
            </h2>

            {fundamental || technical ? (

              <FinancialChart response={chartInput} />

            ) : (

              <p className="text-slate-400">
                No financial data for this query
              </p>

            )}

          </section>

          {/* AI SUMMARY */}

          <section className={card}>

            <h2 className="mb-3 text-xl font-semibold text-white">
              AI Summary
            </h2>

            <p className="whitespace-pre-wrap leading-7 text-slate-300">
              {summary}
            </p>

          </section>

        </main>

      </div>

    </div>
  );
}
