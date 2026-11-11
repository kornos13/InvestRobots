import logging
import math
from dataclasses import dataclass

from .tools import fetch_data

logger = logging.getLogger(__name__)

BUY_SIGNAL = "BUY"
SELL_SIGNAL = "SELL"


@dataclass(slots=True)
class TradeSignal:
    ticker: str
    signal: str
    price: float | None
    pct_change: float


class TradingBot:
    def __init__(
        self,
        bot_name: str,
        stocks_watch_list: list[str],
        pct_change_period: int = 1,
        threshold_buy: float = -5.0,
        threshold_sell: float = 5.0,
    ):
        if pct_change_period <= 0:
            raise ValueError("pct_change_period must be greater than zero")

        if threshold_buy >= 0:
            raise ValueError("threshold_buy must be negative")

        if threshold_sell <= 0:
            raise ValueError("threshold_sell must be positive")

        self.bot_name = bot_name
        self.stocks_watch_list = stocks_watch_list
        self.pct_change_period = pct_change_period
        self.threshold_buy = threshold_buy
        self.threshold_sell = threshold_sell

    def signal(self):
        signals = []
        for ticker in self.stocks_watch_list:
            logger.info("Checking %s", ticker)

            try:
                df = fetch_data(
                    ticker,
                    interval="1d",
                    period="2d",
                )

                if df.empty:
                    logger.warning("No daily data for %s", ticker)
                    continue

                close_series = df[("Close", ticker)]

                pct_change = (
                    float(
                        close_series.pct_change(
                            periods=self.pct_change_period
                        ).iloc[-1]
                    )
                    * 100
                )

                if not math.isfinite(pct_change):
                    logger.warning(
                        "Insufficient data for %s",
                        ticker,
                    )
                    continue

                close_price = float(close_series.iloc[-1])

                logger.info(
                    "%s close=%s change=%.2f%%",
                    ticker,
                    close_price,
                    pct_change,
                )

                signal_type = None

                if pct_change <= self.threshold_buy:
                    signal_type = BUY_SIGNAL

                elif pct_change >= self.threshold_sell:
                    signal_type = SELL_SIGNAL

                if signal_type is None:
                    continue

                intraday_df = fetch_data(
                    ticker,
                    interval="1m",
                    period="1d",
                )

                signals.append(
                    TradeSignal(
                        ticker=ticker,
                        signal=signal_type,
                        price=close_price,
                        pct_change=pct_change,
                    )
                )

            except Exception:
                logger.exception(
                    "Error processing %s",
                    ticker,
                )

        return signals