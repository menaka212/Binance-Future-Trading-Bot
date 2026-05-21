# Binance Futures Trading Bot

A Python-based trading bot built using Django, Django REST Framework, and Binance Futures Testnet integration.

This application supports:

- MARKET orders
- LIMIT orders
- BUY and SELL operations
- CLI-based trading
- REST API support
- Frontend trading dashboard
- Logging system
- Validation and exception handling

---

# Features

## Core Features

- Place MARKET orders
- Place LIMIT orders
- BUY / SELL support
- Command Line Interface (CLI)
- Structured project architecture
- Logging to file
- Exception handling
- Input validation

---

# Additional Features

- Frontend trading dashboard
- Trading logs page
- REST API support
- Professional UI using Bootstrap
- Mock fallback mode for testnet restrictions

---

# Technologies Used

- Python 3.x
- Django
- Django REST Framework
- SQLite
- Bootstrap 5
- python-binance
- argparse

---
# Screenshots

- To Place Trade
  <img width="1907" height="894" alt="image" src="https://github.com/user-attachments/assets/6aa12477-4435-4875-805a-a2e81a21052a" />

- Execution of the Trade
  <img width="1873" height="914" alt="image" src="https://github.com/user-attachments/assets/49ec5b65-fdce-4a5f-bc10-15293f4e6ed1" />

- Order Type LIMIT
  <img width="1904" height="925" alt="image" src="https://github.com/user-attachments/assets/3f831e63-8f9b-4a69-a8b7-46682cc18f20" />

- Order Side SELL
  <img width="1900" height="911" alt="image" src="https://github.com/user-attachments/assets/0e56b479-1e44-4dac-a85c-5b13c9d45623" />



# Project Structure

```plaintext
trading_bot/
│
├── bot/
│   ├── templates/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   ├── views.py
│   ├── urls.py
│   └── serializers.py
│
├── core/
├── logs/
│   └── trading.log
│
├── cli.py
├── manage.py
├── requirements.txt
├── README.md
└── .env
