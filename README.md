# Algorithmic Trading Dashboard 📈

A full-stack web application designed to fetch real-time financial market data, process it through custom algorithmic trading logic, and provide backtesting insights via an interactive dashboard. 

## 🚀 Overview
This project removes emotional decision-making from trading by relying entirely on historical data and mathematical indicators. It utilizes a **RESTful API** built with Flask to fetch live asset data (Cryptocurrencies, Stocks) from Yahoo Finance, processes the data using Pandas to calculate Simple Moving Averages (SMA), and feeds the results to a responsive frontend.

The core strategy implemented is the **SMA Crossover (10-Day vs. 20-Day)**, which generates automated "BUY", "SELL", or "HOLD" signals based on momentum shifts.

## 🛠️ Technologies & Stack
* **Backend & API:** Python, Flask, Flask-CORS
* **Data Science & Processing:** Pandas, yFinance
* **Frontend UI:** JavaScript (ES6+), HTML5, CSS3
* **Styling & Charting:** Bootstrap 5, Chart.js

## ⚙️ Features
* **Dynamic Asset Fetching:** Users can query any valid ticker symbol (e.g., `BTC-USD`, `AAPL`, `NVDA`) via the custom text input interface.
* **Live RESTful API:** A Python Flask server that handles GET requests and serves sanitized, structured JSON data.
* **Algorithmic Signal Generation:** Real-time mathematical crossovers determining market trends.
* **Interactive Data Visualization:** Dynamic line charts rendering price action and moving average indicators seamlessly using Chart.js.

## 💻 How to Run Locally

1. Clone this repository to your local machine.
2. Install the required Python dependencies:
   ```bash
   pip install flask flask-cors yfinance pandas
   ```
   (Note: It is recommended to use a virtual environment).

3. Start the Python Flask API server:
   ```bash
   python trading_engine.py
   ```
   (The terminal should indicate that the server is running on ```http://127.0.0.1:5000```).

4. Open the 'dashboard.html' file using a local web server (e.g., Live Server extension in VS Code).
  (Opening the HTML file directly by double-clicking will cause CORS errors since it needs to communicate with the local API).
5. Enter a ticker symbol in the search bar and click "Analiz Et" to see real-time algorithmic processing!
