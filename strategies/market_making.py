import pandas as pd
from .base import BaseStrategy

class MarketMakingStrategy(BaseStrategy):
    def __init__(self, spread_bps: float = 5, quote_size: int = 1, **kwargs):
        super().__init__(**kwargs)
        self.spread_bps = spread_bps
        self.quote_size = quote_size

    def on_tick(self, row: pd.Series, position: int):
        # Place a buy at bid and sell at ask respecting max_position
        orders = []
        # buy quote
        if position < self.max_position:
            orders.append({'side':'buy','type':'limit','price':row['bid'],'qty':min(self.quote_size, self.max_position-position),'tag':'mm bid'})
        # sell quote
        if position > -self.max_position:
            orders.append({'side':'sell','type':'limit','price':row['ask'],'qty':min(self.quote_size, self.max_position+position),'tag':'mm ask'})
        return orders
