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
# ic(acct)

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
# ic(assets[:2])



# Orders
# import create_market_buy function from create_market_buy.py

import time
from create_market_buy import create_market_buy

symbol: str = "AAPL"

symbols_list: List[str] = ["AAPL", "MSFT", "MU", "TSLA", "AMZN", "AVGO", "COST"]

# place orders of stocks in a list of symbols

for item in symbols_list:
    market_buy_order = create_market_buy(
        trading_client=trade_client, ticker=item,
            amount=10, timeforce="GTC"
    )
    time.sleep(1)
    logger.info(f"✅  Order placed for {item}: {market_buy_order}")


# N trades on a stock

count: int = 50
for k in range(1, count + 1):
    logger.info(f"⚙️  Placing order number: {k}")   
    market_buy_order = create_market_buy(
        trading_client=trade_client, ticker="NVDA",
            amount=10, timeforce="GTC"
    )
    time.sleep(2)
    logger.info(f"✅  {k}th order placed for NVDA: {market_buy_order}")


