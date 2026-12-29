"use client";

import {
    LineChart,
    Line,
    XAxis,
    YAxis,
    CartesianGrid,
    Tooltip,
    ResponsiveContainer
} from "recharts";

import { getChartData } from "@/app/utils/chartData";

import type { ChartResponse } from "@/app/types/finance";

export default function FinancialChart({
    response
}: {
    response: ChartResponse;
}) {

    const chartData = getChartData(response);

    if (chartData.length === 0) {
        return (
            <p className="text-slate-400">
                No chart data available for this query.
            </p>
        );
    }

    return (
        <div className="h-[350px] w-full">

            <ResponsiveContainer width="100%" height="100%">

                <LineChart data={chartData}>

                    <CartesianGrid strokeDasharray="3 3" />

                    <XAxis dataKey="year" />

                    <YAxis />

                    <Tooltip />

                    <Line
                        type="monotone"
                        dataKey="value"
                        stroke="#2563eb"
                        strokeWidth={3}
                    />

                </LineChart>

            </ResponsiveContainer>

        </div>
    );
}