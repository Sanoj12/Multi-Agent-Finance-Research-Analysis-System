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


export default function FinancialChart({ response }:any){
    
     const chartData = getChartData(response);
     console.log("chart data:",chartData)

     return(
        <div className="w-full h-[350px]">
            <ResponsiveContainer width="100%" height="100%">
                <LineChart data={chartData}>
                     <CartesianGrid strokeDasharray="3 3" />

                      <XAxis dataKey="year" />

                      <YAxis />

                      <Tooltip/>

                      <Line
                         type="monotone"
                         dataKey="value"
                         stroke="#2563eb"
                         strokeWidth={3}
                      
                      />

                </LineChart>

            </ResponsiveContainer>


        </div>
     )

}