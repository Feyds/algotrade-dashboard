from flask import Flask, request, jsonify
from flask_cors import CORS
import yfinance as yf
import pandas as pd
from datetime import datetime

app = Flask(__name__)
CORS(app) 

@app.route('/api/analyze', methods=['GET'])
def analyze_ticker():
    ticker_symbol = request.args.get('ticker', 'BTC-USD')
    period = "3mo"
    
    print(f"[{ticker_symbol}] için web sayfasından analiz isteği alındı...")

    ticker = yf.Ticker(ticker_symbol)
    df = ticker.history(period=period)

    if df.empty:
        return jsonify({"error": "Veri bulunamadı. Lütfen sembolü kontrol edin."}), 404

    df = df[['Open', 'High', 'Low', 'Close', 'Volume']]
    df.index = df.index.strftime('%d/%m/%Y')

    df['SMA_10'] = df['Close'].rolling(window=10).mean()
    df['SMA_20'] = df['Close'].rolling(window=20).mean()
    df = df.dropna()

    export_data = {
        "ticker": ticker_symbol,
        "last_updated": datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
        "data": []
    }

    for date, row in df.iterrows():
        signal = "HOLD"
        if row['SMA_10'] > row['SMA_20']:
            signal = "BUY"
        elif row['SMA_10'] < row['SMA_20']:
            signal = "SELL"

        export_data["data"].append({
            "date": date,
            "close": round(row['Close'], 2),
            "sma_10": round(row['SMA_10'], 2),
            "sma_20": round(row['SMA_20'], 2),
            "signal": signal
        })

    return jsonify(export_data)

if __name__ == '__main__':
    print("🚀 AlgoTrade API Sunucusu Başlatılıyor...")
    print("Web sayfasından gelecek istekler bekleniyor...")
    app.run(debug=True, port=5000)