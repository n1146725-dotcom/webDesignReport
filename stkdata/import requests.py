import yfinance as yf
import os

ticker = "2882.TW"          
start_date = "2025-06-01"   
end_date = "2025-11-30"     
folder_name = "stkdata"
csv_filename = ticker[0:4:]+".csv" 

if not os.path.exists(folder_name):
    os.makedirs(folder_name)

try:
    data = yf.download(ticker, start=start_date, end=end_date)
    
    if not data.empty:
        data = data.round(2)
        full_path = os.path.join(folder_name, csv_filename)
        data.to_csv(full_path)
        
        print(f"✅ 已成功處理並存檔：{full_path}")
        print(data.head())
    else:
        print("❌ 抓取失敗，請檢查網路或股票代碼。")
except Exception as e:
    print(f"❌ 錯誤: {e}")