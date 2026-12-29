import yfinance as yf

ticker = yf.Ticker("TCS.NS")

print("Company Information:")
print(ticker.info.get("longName"))

print("\nIncome Statement:")
print(ticker.income_stmt)

print("\nBalance Sheet:")
print(ticker.balance_sheet)

print("\nCash Flow:")
print(ticker.cashflow)