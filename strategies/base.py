from abc import ABC, abstractmethod
from typing import TypedDict, List, Optional
import pandas as pd

class OrderDict(TypedDict, total=False):
    side: str          # 'buy' | 'sell'
    type: str          # 'limit' | 'market'
    price: Optional[float]
    qty: int
    tag: str


class BaseStrategy(ABC):
    """
    Strategy interface producing target orders from order book ticks.

    Implementations should be stateless across sessions or store state in `self.state`.

    Contract:
      - on_tick(row: pd.Series, position: int) -> list[OrderDict]
        Returns a list of order dicts with keys:
        {
            'side': 'buy' | 'sell',
            'type': 'limit' | 'market',
            'price': float | None,  # for limit orders
            'qty': int,
            'tag': str  # optional description
        }
    """

    def __init__(self, lookback:int=20, threshold:float=0.5, max_position:int=100, **kwargs):
        self.lookback = lookback
        self.threshold = threshold
        self.max_position = max_position
        self.state: dict = {}

    @abstractmethod
    def on_tick(self, row: pd.Series, position: int) -> List[OrderDict]:
        pass
