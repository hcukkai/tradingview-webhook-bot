from flask import Flask, request, jsonify
import requests
import os
from datetime import datetime

app = Flask(__name__)

DISCORD_WEBHOOK = os.environ.get('DISCORD_WEBHOOK_URL')
DEFAULT_RISK_PCT = float(os.environ.get('DEFAULT_RISK_PCT', 1.0))

def calculate_position_size(balance, risk_pct, entry, stop_loss):
    risk_amount = balance * (risk_pct / 100)
    stop_distance = abs(entry - stop_loss)
    if stop_distance == 0:
        return 0
    position_size = risk_amount / stop_distance
    return round(position_size, 4)

def send_discord_alert(data, position_size):
    color = 0x00d084 if data.get('action') == 'buy' else 0xff4757
    embed = {
        "title": f"Alert: {data.get('strategy', 'TradingView')}",
        "color": color,
        "fields": [
            {"name": "Symbol", "value": data.get('symbol', 'N/A'), "inline": True},
            {"name": "Action", "value": data.get('action', 'N/A').upper(), "inline": True},
            {"name": "Price", "value": f"${data.get('price', 'N/A')}", "inline": True},
            {"name": "Position Size", "value": f"{position_size} units", "inline": True},
            {"name": "Stop Loss", "value": f"${data.get('stop_loss', 'N/A')}", "inline": True},
            {"name": "Take Profit", "value": f"${data.get('take_profit', 'N/A')}", "inline": True},
        ],
        "timestamp": datetime.utcnow().isoformat() + "Z"
    }
    requests.post(DISCORD_WEBHOOK, json={"embeds": [embed]})

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.get_json()
    balance = float(data.get('balance', 10000))
    risk_pct = float(data.get('risk_pct', DEFAULT_RISK_PCT))
    entry = float(data.get('price', 0))
    stop = float(data.get('stop_loss', 0))
    position_size = calculate_position_size(balance, risk_pct, entry, stop)
    send_discord_alert(data, position_size)
    return jsonify({"status": "ok", "position_size": position_size})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
