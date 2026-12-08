# type: ignore
# filename: api_python_basics.py
# add emoticons to logging messages for quick diagnosis
# Example usage: success: ✅, warning: ⚠️, error: ❌, processing: ⚙️

import logging
from icecream import ic
from typing import List, Optional, Any 

# import alpaca package after pip install
import alpaca

from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

from alpaca.trading.client import TradingClient
from alpaca.data.timeframe import TimeFrame, TimeFrameUnit
from alpaca.data.historical.corporate_actions import CorporateActionsClient
from alpaca.data.historical.stock import StockHistoricalDataClient
from alpaca.trading.stream import TradingStream
from alpaca.data.live.stock import StockDataStream

from alpaca.data.requests import (
    CorporateActionsRequest,
    StockBarsRequest,
    StockQuotesRequest,
    StockTradesRequest,
)
from alpaca.trading.requests import (
    ClosePositionRequest,
    GetAssetsRequest,
    GetOrdersRequest,
    LimitOrderRequest,
    MarketOrderRequest,
    StopLimitOrderRequest,
    StopLossRequest,
    StopOrderRequest,
    TakeProfitRequest,
    TrailingStopOrderRequest,
)
from alpaca.trading.enums import (
    AssetExchange,
    AssetStatus,
    OrderClass,
    OrderSide,
    OrderType,
    QueryOrderStatus,
    TimeInForce,
)


logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)
logger = logging.getLogger(__name__)

# Please change the following to your own PAPER api key and secret
# or set them as environment variables (ALPACA_API_KEY, ALPACA_SECRET_KEY).
# You can get them from https://alpaca.markets/

api_key = None
secret_key = None

#### We use paper environment for this example ####
paper = True # Please do not modify this. This example is for paper trading only.
####

# Below are the variables for development this documents
# Please do not change these variables
trade_api_url = None
trade_api_wss = None
data_api_url = None
stream_data_wss = None

# Trading Client
# setup clients
trade_client = TradingClient(
    api_key=api_key, 
    secret_key=secret_key, 
    paper=paper, 
    url_override=trade_api_url
)

# check trading account
# You can check definition of each field in the following documents
# ref. https://docs.alpaca.markets/docs/account-plans
# ref. https://docs.alpaca.markets/reference/getaccount-1
acct = trade_client.get_account()
ic(acct)
# acct_id: str = acct.id
# logger.info(f"⚙️  Account Id: {acct_id}")

# getattr()
account_id: str = getattr(acct, 'id', 'N/A')
logger.info(f"⚙️  Account Id: {account_id}")

available_cash: str = getattr(acct, 'cash', '0.0')
logger.info(f"⚙️  Cash balance: {float(available_cash)}")

trading_status: str = getattr(acct, 'status', 'N/A')
logger.info(f"⚙️  Trading Status: {trading_status}")

# validation steps

import sys

if not acct or account_id == 'N/A' or not trading_status == 'ACTIVE':
    logger.info(f"❌  Problem with the account: {acct}, {account_id}, {trading_status}")
    sys.exit(1)

logger.info("✅  No problem with your account.")

MIN_CASH_BALANCE: float = 50000.0

if float(available_cash) <= MIN_CASH_BALANCE:
    logger.info(f"❌  Not enough money to trade: {available_cash=}, {MIN_CASH_BALANCE=}")
    sys.exit(1)

logger.info("✅  Enough money to trade.")

# check account configuration
# ref. https://docs.alpaca.markets/reference/getaccountconfig-1
acct_config = trade_client.get_account_configurations()
# ic(acct_config)

# set account configuration
# ref. https://docs.alpaca.markets/reference/patchaccountconfig-1
req = acct_config
if not req.fractional_trading:
    req.fractional_trading = not req.fractional_trading # toggle fractional trading
acct_config_new = trade_client.set_account_configurations(req)
# ic(acct_config_new)

# get list of assets which are us_equity (default), active, and in NASDAQ
# ref. https://docs.alpaca.markets/reference/get-v2-assets-1
req = GetAssetsRequest(
  # asset_class=AssetClass.US_EQUITY,  # default asset_class is us_equity
  status=AssetStatus.ACTIVE,
  exchange=AssetExchange.NASDAQ,
)

assets = trade_client.get_all_assets(req)
ic(assets[:2])

# symbols list

symbols_list: List[str] = []

# select only tickers starting with a particular string
starting_letter: str = 'M'

for item in assets:
    symbol: str = getattr(item, 'symbol', None)
    # logger.info(f"⚙️  extracted symbol: {symbol}")

    if symbol.startswith(starting_letter) and (
        not symbol.endswith('USD') and 
        not symbol.endswith('USDC') and 
        not symbol.endswith('USDT')
        ):

    # add item to list
    symbols_list.append(symbol)

# ic(symbols_list)

from create_market_buy import create_market_buy
from plyer import notification
import time
import random

# number of trades

number_of_trades: int = 100

for count in range(1, number_of_trades + 1):

    logger.info(f"⚙️  Placing trade number: {count}")

    # pick a random ticker from list

    trading_symbol: str = random.choice(symbols_list)
    logger.info(f"⚙️  Placing trade for symbol: {trading_symbol}")

    # place market order
    market_buy_order = create_market_buy(
            trading_client=trade_client,
            ticker = trading_symbol,
            amount = 1,
            timeforce = "GTC")

    # ic(market_buy_order)

    market_buy_order_id: str = getattr(market_buy_order, 'id', None)
    market_buy_order_status: str = getattr(market_buy_order, 'status', None)

    notification.notify(
        title=f"✅  Placing a market order for '{trading_symbol}'.",
        message=f"id: {market_buy_order_id}, status: {market_buy_order_status}"
    )

    time.sleep(3)


logger.info("✅ Finished placing all trades.")