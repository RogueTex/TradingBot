from abc import ABC, abstractmethod
from typing import Optional, Dict, Any
import pandas as pd

class DataSourceInterface(ABC):
    """Abstract interface for market data sources."""
    
    def __init__(self, **config):
        self.config = config
    
    @abstractmethod
    def fetch_data(self, symbol: str, start_date: str = None, end_date: str = None, **kwargs) -> pd.DataFrame:
        """
        Fetch historical tick/orderbook data.
        
        Returns DataFrame with columns:
        - timestamp (datetime)
        - bid, ask (float) 
        - bid_size, ask_size (int)
        - Optional: last, last_size, volume
        """
        pass
    
    @abstractmethod
    def validate_data(self, df: pd.DataFrame) -> bool:
        """Validate data format and completeness."""
        pass
