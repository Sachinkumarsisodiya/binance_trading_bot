# Binance Futures Testnet Trading Bot CLI

A production-quality, modular, and highly robust command-line interface (CLI) application to place `MARKET` and `LIMIT` orders on the Binance Futures USDT-M Testnet using the `python-binance` library.

---

## Features

- **Binance Futures Testnet**: Configured explicitly for USDT-M Futures Testnet operations (`https://testnet.binancefuture.com/fapi`).
- **MARKET & LIMIT Orders**: Standard, production-ready order placement.
- **Robust Validation**: Enforces symbols, quantities, correct order types, and validates the strict necessity of the `--price` argument for limit orders.
- **Exceptional Error Handling**: Gracefully handles network timeouts, offline connection errors, client-side anomalies, and raw Binance API exceptions.
- **Dual Logger**:
  - Detailed logs (requests, responses, and call traces) are stored in `bot.log` under `DEBUG` mode.
  - Streamlined actions and milestones are displayed on the console under `INFO` mode.
- **Zero-Dependency CLI Option**: Allows overriding API keys directly from the terminal arguments (`--api-key` and `--api-secret`) or environment variables, avoiding hardcoding sensitive keys.

---

## Project Structure

```
trading_bot/
│
├── bot/
│   ├── __init__.py          # Package initializer
│   ├── client.py            # Client builder and API key verification
│   ├── logging_config.py    # Log configurations (console & bot.log file)
│   ├── orders.py            # API trade execution and error catchers
│   └── validators.py        # Input param boundary check and sanitizer
│
├── cli.py                   # CLI Argument parser & Presentation layer
├── requirements.txt         # Package dependencies
└── README.md                # Documentation and tutorials (this file)
```

---

## Installation & Setup

### 1. Prerequisites
- **Python 3.8+** installed.
- Binance Futures Testnet API Key and Secret. If you don't have them:
  1. Visit the [Binance Futures Testnet Portal](https://testnet.binancefuture.com).
  2. Log in (or create an account using Github/Email).
  3. Generate your Mock API Key and Secret Key.

### 2. Clone/Open Project
Ensure you are in the workspace root directory:
```powershell
cd c:\Users\Lenovo\Desktop\trading_bot
```

### 3. Create a Virtual Environment (Recommended)
Create and activate a virtual environment to manage dependencies locally:

**On Windows (PowerShell):**
```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

**On Windows (CMD):**
```cmd
python -m venv venv
call venv\Scripts\activate.bat
```

**On macOS/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 4. Install Dependencies
Install all package requirements defined in the manifest:
```bash
pip install -r requirements.txt
```

---

## Configuring API Keys

The application supports three secure methods for setting up your Testnet API credentials.

### Option A: Hardcode inside `client.py` (Easiest)
Open [bot/client.py](file:///c:/Users/Lenovo/Desktop/trading_bot/bot/client.py) and update the credentials placeholder variables directly:
```python
API_KEY = "YOUR_ACTUAL_TESTNET_API_KEY"
API_SECRET = "YOUR_ACTUAL_TESTNET_API_SECRET"
```

### Option B: Use Environment Variables (Secure)
Set standard environment variables in your terminal before running:
```powershell
# PowerShell
$env:BINANCE_API_KEY="your_api_key_here"
$env:BINANCE_API_SECRET="your_api_secret_here"
```

### Option C: Pass keys via CLI arguments (Dynamic)
Provide your keys dynamically at runtime using command parameters:
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.005 --api-key "YOUR_KEY" --api-secret "YOUR_SECRET"
```

---

## How to Use the CLI

To view usage instructions and argument options, run:
```bash
python cli.py --help
```

### Arguments

| Parameter | Shorthand | Required? | Type | Description |
| :--- | :--- | :--- | :--- | :--- |
| `--symbol` | `-s` | **Yes** | String | The target pair (e.g. `BTCUSDT`, `ETHUSDT`). |
| `--side` | `-d` | **Yes** | String | Trade direction: `BUY` (Long) or `SELL` (Short). |
| `--type` | `-t` | **Yes** | String | Order type: `LIMIT` or `MARKET`. |
| `--qty` | `-q` | **Yes** | Float | Asset quantity (e.g. `0.002`). |
| `--price` | `-p` | Optional* | Float | Required for `LIMIT` orders. Ignored for `MARKET`. |
| `--api-key` | | No | String | Temporary API key override. |
| `--api-secret`| | No | String | Temporary API secret override. |

---

## Execution Examples

### 1. Placing a MARKET Order
Market orders execute immediately at the current market price. No price parameter is required.

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --qty 0.002
```

**Clean Console Output:**
```text
[16:55:02] INFO: Initializing trading bot execution layer...
[16:55:03] INFO: Dispatching Futures BUY MARKET order for 0.002 BTCUSDT...
[16:55:04] INFO: Order processed successfully by Testnet engine. Order ID: 285491740

============================================================
🎉 SUCCESS: Order placed on Binance Futures Testnet!
============================================================
  Symbol:               BTCUSDT
  Side:                 BUY
  Order Type:           MARKET
  Quantity:             0.002
------------------------------------------------------------
  Order ID:             285491740
  Execution Status:     NEW
  Executed Quantity:    0.0
  Avg Execution Price:  0.0
============================================================
Detailed logs recorded in bot.log
```

---

### 2. Placing a LIMIT Order
Limit orders execute only if the asset reaches your defined entry price (or better). The `--price` parameter is strictly validated.

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.005 --price 60500.50
```

**Clean Console Output:**
```text
[16:56:10] INFO: Initializing trading bot execution layer...
[16:56:11] INFO: Dispatching Futures BUY LIMIT order for 0.005 BTCUSDT...
[16:56:12] INFO: Order processed successfully by Testnet engine. Order ID: 285491952

============================================================
🎉 SUCCESS: Order placed on Binance Futures Testnet!
============================================================
  Symbol:               BTCUSDT
  Side:                 BUY
  Order Type:           LIMIT
  Quantity:             0.005
  Limit Price:          60500.5
------------------------------------------------------------
  Order ID:             285491952
  Execution Status:     NEW
  Executed Quantity:    0.0
  Avg Execution Price:  60500.5
============================================================
Detailed logs recorded in bot.log
```

---

### 3. Argument Validation Failure
```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --qty 0.005
```
**Output:**
```text
[16:57:15] INFO: Initializing trading bot execution layer...
[16:57:15] ERROR: Command line input validation failed: Price is strictly required for 'LIMIT' orders.

❌ Validation Error: Price is strictly required for 'LIMIT' orders.
```

---

## Log Management (`bot.log`)
The bot saves verbose network diagnostics to a local `bot.log` file. If an order fails, inspect this file for details.

A typical debug block stored inside `bot.log` contains:
```text
2026-05-18 16:56:10,210 [DEBUG] trading_bot (validators.py:65) - Validation passed. Sanitized parameters: symbol=BTCUSDT, side=BUY, type=LIMIT, qty=0.005, price=60500.5
2026-05-18 16:56:11,040 [DEBUG] trading_bot (client.py:84) - Client successfully initialized. base_url=https://testnet.binancefuture.com/fapi
2026-05-18 16:56:11,042 [DEBUG] trading_bot (orders.py:44) - Request Payload details sent to Binance Futures: {'symbol': 'BTCUSDT', 'side': 'BUY', 'type': 'LIMIT', 'quantity': 0.005, 'price': 60500.5, 'timeInForce': 'GTC'}
2026-05-18 16:56:12,120 [DEBUG] trading_bot (orders.py:49) - Response Payload received from Binance Futures: {'orderId': 285491952, 'symbol': 'BTCUSDT', 'status': 'NEW', 'clientOrderId': 'x-3r8nC1n5', 'price': '60500.50', 'avgPrice': '0.00', 'origQty': '0.005', 'executedQty': '0.000', 'cumQty': '0.000', 'cumQuote': '0.00000', 'timeInForce': 'GTC', 'type': 'LIMIT', 'reduceOnly': False, 'closePosition': False, 'side': 'BUY', 'positionSide': 'BOTH', 'stopPrice': '0.00', 'workingType': 'CONTRACT_PRICE', 'priceProtect': False, 'origType': 'LIMIT', 'updateTime': 1779213372115}
```
