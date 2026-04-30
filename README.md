# TradingView Webhook Bot

Receives TradingView alert webhooks and forwards them to Discord with automatic position sizing and risk management.

## Features
- **Position Sizing**: Auto-calculates position size based on account balance, risk %, and stop loss distance
- **Discord Embeds**: Rich formatted alerts with color coding (green=buy, red=sell)
- **Risk Management**: Never risk more than your defined % per trade
- **Easy Deploy**: One-click deploy to Railway, Render, or any VPS

## Quick Start

1. Set environment variables:
```bash
export DISCORD_WEBHOOK_URL="your-discord-webhook-url"
export DEFAULT_RISK_PCT=1.0
```

2. Run locally:
```bash
pip install -r requirements.txt
python app.py
```

3. In TradingView, set webhook URL to `http://your-server:5000/webhook`

## TradingView Alert Format
```json
{
  "symbol": "{{ticker}}",
  "price": "{{close}}",
  "strategy": "MyStrategy",
  "action": "buy",
  "stop_loss": "100.00",
  "take_profit": "150.00",
  "balance": "10000",
  "risk_pct": "1.0"
}
```

## Deploy with Docker
```bash
docker build -t webhook-bot .
docker run -p 5000:5000 -e DISCORD_WEBHOOK_URL=... webhook-bot
```
