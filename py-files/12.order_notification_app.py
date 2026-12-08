# type: ignore
# file: order_notification_app.py
# add emoticons to logging messages for quick diagnosis
# Example usage: success: ✅, warning: ⚠️, error: ❌
# all import statements are in the beginning of this notebook. Please do not modify them.

import logging
from icecream import ic






# check for minimum cash balance before placing trades
TRADE_THRESHOLD_CASH: float = 50000.0





import random

# # items: list[str] = ["AAPL", "MSFT", "NVDA", "GOOGL"]
# # picked: str = random.choice(items)


# immediate placement of a limit order for AAPL with protective cap against thin overnight liquidity

# order = LimitOrderRequest(
#     symbol="AAPL",
#     qty=10,
#     side=OrderSide.BUY,
#     time_in_force=TimeInForce.DAY,
#     limit_price=350,  # Set a protective cap against thin overnight liquidity
#     extended_hours=True  # Required for pre-market, after-hours, and overnight execution
# )

# trade_client.submit_order(order)