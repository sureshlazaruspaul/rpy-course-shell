# type: ignore
# filename: create_limit_buy.py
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

# Logger setup
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

logger = logging.getLogger(__name__)


# Function Args: trading_client, Symbol, Qty, price, bid, TimeInForce
# Returns: response - List or Dict

# sample args for testing
ticker: str = "AAPL"
amount: float = 1.0
prx: float = 350.0
tif: TimeInForce = TimeInForce.DAY

# simple, limit order, fractional qty
order = LimitOrderRequest(
    symbol = ticker.upper(),
    qty = amount,
    limit_price = prx,
    side = OrderSide.BUY,
    type = OrderType.LIMIT,
    time_in_force = tif,
)

res = trading_client.submit_order(order)