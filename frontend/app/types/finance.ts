export type FinancialValue = number | string | null;

export type ChartItem = {
    report_date: string;
    operating_revenue?: FinancialValue;
    net_income?: FinancialValue;
    total_assets?: FinancialValue;
    operating_cash_flow?: FinancialValue;
    open?: FinancialValue;
    high?: FinancialValue;
    low?: FinancialValue;
    close?: FinancialValue;
    volume?: FinancialValue;
};

export type CompanyInfo = {
  longName?: string;
  sector?: string;
  industry?: string;
};
export type ChartData = {
    company_info:CompanyInfo;
    income_statement?: ChartItem[];
    balance_sheet?: ChartItem[];
    cash_flow?: ChartItem[];
    stock_data?: ChartItem[];
    stock_prices?: ChartItem[];
};

export type ChartResponse = {
    user_query?: string;
    fundamental_data?: ChartData | null;
    technical_data?: ChartData | null;
};

export type ChartPoint = {
    year: string;
    value: number;
    open?: number;
    high?: number;
    low?: number;
    close?: number;
    volume?: number;
};