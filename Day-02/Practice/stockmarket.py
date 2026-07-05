import requests
API_KEY = "QRHE86JT0WVBQLHI"   #step 1 get API Key

api_url = "https://www.alphavantage.co/"  # step 2 find a base URL

symbol = "IBM"
interval = "5min"

query = f"query?function=TIME_SERIES_DAILY&symbol={symbol}&apikey={API_KEY}"

print(api_url+query)

def get_stock_market_data():

    response = requests.get(url=api_url+query)
    for key,value in response.json().items():
        if key == "Time Series (Daily)":
            continue
        else:
            print(key,value)
    # print(response.json())

symbol = input("Enter the symbol you want for the stock market API eg. (AMZ,Google,IBM etc)")

get_stock_market_data()
