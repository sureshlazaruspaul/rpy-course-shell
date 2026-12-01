# type: ignore
# filename: create_limit_sell.py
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


# Function Args: trading_client, Symbol, Qty, TimeInForce
# Returns: response - List or Dict

def create_limit_sell(
        trading_client: TradingClient,
        ticker: str,
        amount: float,
        prx: float, # <- add this
        ask: Optional[float], # <- add this
        timeforce: str = "GTC") -> Any:
    
    # Place the Limit sell Order 
    logger.info(f"⚙️  Placing a limit sell order for {ticker} - quantity: {amount}, limit price: {prx}, Time in force: {timeforce}")

    # Validation steps

    # 1. check if ticker is a string
    if not isinstance(ticker, str):
        logger.info(f"❌  Invalid symbol entered: {ticker}")
        return None
    if not ticker.strip():
        logger.info(f"❌  Empty string entered: {ticker}")
        return None

    # 2. amount must be a valid number
    if not isinstance(amount, (int, float)) and amount <= 0:
        logger.info(f"❌  Invalid order quantity entered: {amount}")
        return None

    # 3. check valid TimeInForce
    valid_tif: List[str] = ["DAY", "GTC", "FOK", "IOC", "OPG", "CLS"]
    if not timeforce.upper() in valid_tif:
        logger.info(f"❌  Invalid time in force entered: {timeforce}")
        return None

    # 4. misc checks
    if not isinstance(amount, int) and timeforce.upper() != "DAY":
        logger.info("❌  Fractional trading only allowed with Time in Force DAY")
        return None

    # 5. limit price must be a valid number
    if not isinstance(prx, (int, float)) and prx <= 0:
        logger.info(f"❌  Invalid limit price entered: {prx}")
        return None

    # catch stray limit prices: too far from the ask price.
    if ask is not None and abs(prx - ask) / ask > 0.05: # 5% threshold
        logger.info(f"❌  Limit price {prx} is too far from the ask price {ask}.")
        return None

    # set Time in Force
    # valid_tif: List[str] = ["DAY", "GTC", "FOK", "IOC", "OPG", "CLS"]
    if timeforce.upper() == "DAY":
        tif = TimeInForce.DAY
    elif timeforce.upper() == "GTC":
        tif = TimeInForce.GTC
    elif timeforce.upper() == "FOK":
        tik = TimeInForce.FOK 
    elif timeforce.upper() == "IOC":
        tik = TimeInForce.IOC 
    elif timeforce.upper() == "OPG":
        tik = TimeInForce.OPG
    elif timeforce.upper() == "CLS":
        tik = TimeInForce.CLS
    else:
        logger.info(f"⚠️  Unknown Time in Force entered: {timeforce}. Defaulting to GTC.")
        tif = TimeInForce.GTC

    # simple, limit order, fractional qty
    order = LimitOrderRequest(
        symbol = ticker.upper(),
        qty = amount,
        limit_price = prx,
        side = OrderSide.SELL,
        type = OrderType.LIMIT,
        time_in_force = tif,
    )

    res = trading_client.submit_order(order)

    # order check
    if not res:
        logger.info(f"❌  Order error: {res}")
        return None

    logger.info(f"✅  Order placed. Order status: {res.status}, Order ID: {res.id}")
    logger.info(f"✅  Full order response: {res}")
    return res

