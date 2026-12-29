import type {
    ChartResponse,
    ChartItem,
    ChartPoint,
    FinancialValue
} from "@/app/types/finance";

export function getChartData(
    response:ChartResponse
):ChartPoint[]{
    
    const query = response?.user_query?.toLowerCase() ?? "";
    const fundamental = response?.fundamental_data;
    const technical = response?.technical_data;
     
    //convert object or array into array
    const toArray = (data:unknown): ChartItem[]=>{
        if(Array.isArray(data)){
            return data;
        }

        if(data && typeof data === "object"){
            return Object.values(data)
        }

        return[];
    }

    //revenue
    if(query.includes("revenue")){

        const income = toArray(fundamental?.income_statement)

        return income.map((item)=>({
            year:String(item.report_date).slice(0,4), //2025-01-01 to 2025
            value: Number(item.operating_revenue) /10000000

        })).reverse(); 
    }


    //profit
    else if(query.includes("profit")){
        
        const income = toArray(fundamental?.income_statement);
        return income.map((item)=>({
            year:item.report_date.slice(0,4),
            value: Number(item.net_income)/10000000
        })).reverse()
    }

    //assets

    else if(query.includes("asset")){

          const balance= toArray(fundamental?.balance_sheet);
        return balance
              .filter((item) => item.total_assets !== 'None')
              .map((item)=>({
                 year: item.report_date.slice(0,4),
                 value:Number(item.total_assets)/10000000 //convert in cr format
              })).reverse();
    }

    else if (query.includes("cash flow")){

        const cash_flow= toArray(fundamental?.cash_flow);
        return cash_flow
             .filter((item)=> item.operating_cash_flow !== "None")
             .map((item)=>({
                 year:item.report_date.slice(0,4),
                 value:Number(item.operating_cash_flow)/10000000
             })).reverse();
    }

    else if(
        query.includes("stock") || query.includes("price") || query.includes("ohlcv")
    ){
        const stockData = toArray(technical?.stock_data);
        return stockData.map((item)=>({
             year:item.report_date,
             value:Number(item.close),
             open:Number(item.open),
             high:Number(item.high),
             low:Number(item.low),
             close:Number(item.close),
             volume:Number(item.volume)
        })).reverse();
    }

    return [];

}