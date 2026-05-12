"""
Data fetching module for US Indices
Handles retrieving price data, technical indicators, and market sentiment
"""

import yfinance as yf
import pandas as pd
from datetime import datetime, timedelta
from typing import Dict, List, Tuple
import requests
import json


class DataFetcher:
    """Fetch financial data for US indices"""
    
    def __init__(self):
        self.indices = {
            "^DJI": "DOW Jones Industrial Average (US30)",
            "^IXIC": "NASDAQ Composite (NAS100)",
        }
    
    def get_index_data(self, symbol: str) -> Dict:
        """Fetch current price data for an index"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period="5y")
            
            if hist.empty:
                return {"error": f"No data found for {symbol}"}
            
            current_price = hist['Close'].iloc[-1]
            prev_close = hist['Close'].iloc[-2] if len(hist) > 1 else current_price
            
            # Calculate changes
            day_change = current_price - prev_close
            day_change_pct = (day_change / prev_close * 100) if prev_close != 0 else 0
            
            # 52-week metrics
            week_52_high = hist['Close'].tail(252).max()  # ~252 trading days
            week_52_low = hist['Close'].tail(252).min()
            
            # YTD change
            year_start = hist[hist.index.year == datetime.now().year]
            ytd_change = 0
            if not year_start.empty:
                ytd_change = ((current_price - year_start['Close'].iloc[0]) / 
                             year_start['Close'].iloc[0] * 100)
            
            return {
                "symbol": symbol,
                "name": self.indices.get(symbol, symbol),
                "current_price": float(current_price),
                "prev_close": float(prev_close),
                "day_change": float(day_change),
                "day_change_percent": float(day_change_pct),
                "52_week_high": float(week_52_high),
                "52_week_low": float(week_52_low),
                "ytd_change_percent": float(ytd_change),
                "volume": int(hist['Volume'].iloc[-1]) if 'Volume' in hist.columns else 0,
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            return {"error": str(e), "symbol": symbol}
    
    def get_technical_indicators(self, symbol: str, period: str = "1y") -> Dict:
        """Calculate technical indicators for an index"""
        try:
            ticker = yf.Ticker(symbol)
            hist = ticker.history(period=period)
            
            if hist.empty:
                return {"error": f"No data found for {symbol}"}
            
            close_prices = hist['Close']
            current_price = close_prices.iloc[-1]
            
            # Simple Moving Averages
            sma_20 = close_prices.rolling(window=20).mean().iloc[-1]
            sma_50 = close_prices.rolling(window=50).mean().iloc[-1] if len(close_prices) >= 50 else None
            sma_200 = close_prices.rolling(window=200).mean().iloc[-1] if len(close_prices) >= 200 else None
            
            # Exponential Moving Averages
            ema_12 = close_prices.ewm(span=12, adjust=False).mean().iloc[-1]
            ema_26 = close_prices.ewm(span=26, adjust=False).mean().iloc[-1]
            
            # RSI (Relative Strength Index)
            delta = close_prices.diff()
            gain = (delta.where(delta > 0, 0)).rolling(window=14).mean()
            loss = (-delta.where(delta < 0, 0)).rolling(window=14).mean()
            rs = gain / loss if loss.iloc[-1] != 0 else 0
            rsi = 100 - (100 / (1 + rs.iloc[-1]))
            
            # MACD
            exp1 = close_prices.ewm(span=12, adjust=False).mean()
            exp2 = close_prices.ewm(span=26, adjust=False).mean()
            macd = exp1 - exp2
            signal = macd.ewm(span=9, adjust=False).mean()
            histogram = macd - signal
            
            # Bollinger Bands
            bb_sma = close_prices.rolling(window=20).mean()
            bb_std = close_prices.rolling(window=20).std()
            bb_upper = bb_sma + (bb_std * 2)
            bb_lower = bb_sma - (bb_std * 2)
            
            # Trend determination
            trend = "UPTREND" if current_price > sma_200 else "DOWNTREND" if sma_200 else "NEUTRAL"
            
            return {
                "symbol": symbol,
                "current_price": float(current_price),
                "sma_20": float(sma_20) if sma_20 else None,
                "sma_50": float(sma_50) if sma_50 else None,
                "sma_200": float(sma_200) if sma_200 else None,
                "ema_12": float(ema_12),
                "ema_26": float(ema_26),
                "rsi": float(rsi),
                "rsi_signal": self._interpret_rsi(rsi),
                "macd": float(macd.iloc[-1]),
                "macd_signal": float(signal.iloc[-1]),
                "macd_histogram": float(histogram.iloc[-1]),
                "macd_trend": "Bullish" if histogram.iloc[-1] > 0 else "Bearish",
                "bb_upper": float(bb_upper.iloc[-1]),
                "bb_middle": float(bb_sma.iloc[-1]),
                "bb_lower": float(bb_lower.iloc[-1]),
                "bb_position": self._interpret_bb_position(current_price, bb_upper.iloc[-1], bb_lower.iloc[-1]),
                "trend": trend,
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            return {"error": str(e), "symbol": symbol}
    
    def get_constituents_performance(self, symbol: str) -> Dict:
        """Get top movers from index constituents"""
        try:
            if symbol == "^DJI":
                constituents = ["AAPL", "MSFT", "JPM", "JNJ", "V", "PG", "KO", "DIS", "MCD", "AXP"]
                index_name = "DOW Jones Industrial Average"
            elif symbol == "^IXIC":
                constituents = ["AAPL", "MSFT", "NVDA", "AMZN", "META", "TSLA", "GOOGL", "NFLX", "ASML", "AVGO"]
                index_name = "NASDAQ Composite"
            else:
                return {"error": f"Unknown index: {symbol}"}
            
            performance_data = []
            for ticker in constituents:
                try:
                    stock = yf.Ticker(ticker)
                    hist = stock.history(period="1y")
                    
                    if hist.empty:
                        continue
                    
                    current = hist['Close'].iloc[-1]
                    prev_close = hist['Close'].iloc[-2] if len(hist) > 1 else current
                    day_change_pct = ((current - prev_close) / prev_close * 100) if prev_close != 0 else 0
                    
                    # YTD change
                    year_start = hist[hist.index.year == datetime.now().year]
                    ytd_change = 0
                    if not year_start.empty:
                        ytd_change = ((current - year_start['Close'].iloc[0]) / 
                                     year_start['Close'].iloc[0] * 100)
                    
                    performance_data.append({
                        "ticker": ticker,
                        "price": float(current),
                        "day_change_pct": float(day_change_pct),
                        "ytd_change_pct": float(ytd_change),
                    })
                except:
                    continue
            
            # Sort by YTD performance
            performance_data.sort(key=lambda x: x['ytd_change_pct'], reverse=True)
            
            avg_performance = (sum(p['ytd_change_pct'] for p in performance_data) / 
                             len(performance_data) if performance_data else 0)
            
            return {
                "index_name": index_name,
                "symbol": symbol,
                "average_ytd_performance": float(avg_performance),
                "market_sentiment": "BULLISH" if avg_performance > 0 else "BEARISH",
                "top_performers": performance_data[:3],
                "worst_performers": performance_data[-3:],
                "total_constituents_analyzed": len(performance_data),
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            return {"error": str(e), "symbol": symbol}
    
    def get_market_breadth(self, symbol: str) -> Dict:
        """Analyze market breadth (advance/decline ratios)"""
        try:
            if symbol == "^DJI":
                constituents = ["AAPL", "MSFT", "JPM", "JNJ", "V", "PG", "KO", "DIS", "MCD", "AXP"]
            elif symbol == "^IXIC":
                constituents = ["AAPL", "MSFT", "NVDA", "AMZN", "META", "TSLA", "GOOGL", "NFLX", "ASML", "AVGO"]
            else:
                return {"error": f"Unknown index: {symbol}"}
            
            advances = 0
            declines = 0
            
            for ticker in constituents:
                try:
                    stock = yf.Ticker(ticker)
                    hist = stock.history(period="1mo")
                    
                    if not hist.empty and len(hist) > 1:
                        if hist['Close'].iloc[-1] > hist['Close'].iloc[0]:
                            advances += 1
                        else:
                            declines += 1
                except:
                    continue
            
            total = advances + declines
            advance_decline_ratio = advances / declines if declines > 0 else advances / 1
            breadth_pct = (advances / total * 100) if total > 0 else 0
            
            return {
                "symbol": symbol,
                "advances": advances,
                "declines": declines,
                "advance_decline_ratio": float(advance_decline_ratio),
                "breadth_percent": float(breadth_pct),
                "breadth_signal": "STRONG UPTREND" if breadth_pct > 70 else "UPTREND" if breadth_pct > 50 else "DOWNTREND",
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            return {"error": str(e), "symbol": symbol}
    
    def get_vix_sentiment(self) -> Dict:
        """Get VIX and overall market sentiment"""
        try:
            # VIX (Volatility Index)
            vix = yf.Ticker("^VIX")
            vix_hist = vix.history(period="1y")
            current_vix = vix_hist['Close'].iloc[-1]
            vix_20d_avg = vix_hist['Close'].tail(20).mean()
            
            # S&P 500 for overall market direction
            sp500 = yf.Ticker("^GSPC")
            sp500_hist = sp500.history(period="3mo")
            sp500_momentum = ((sp500_hist['Close'].iloc[-1] - sp500_hist['Close'].iloc[0]) / 
                            sp500_hist['Close'].iloc[0] * 100) if len(sp500_hist) > 1 else 0
            
            return {
                "vix_level": float(current_vix),
                "vix_20d_avg": float(vix_20d_avg),
                "vix_signal": self._interpret_vix(current_vix),
                "sp500_momentum_3m": float(sp500_momentum),
                "market_sentiment": "RISK-ON" if sp500_momentum > 0 else "RISK-OFF",
                "volatility_regime": "HIGH" if current_vix > 25 else "NORMAL" if current_vix > 15 else "LOW",
                "timestamp": datetime.now().isoformat(),
            }
        except Exception as e:
            return {"error": str(e)}
    
    # Helper methods
    
    @staticmethod
    def _interpret_rsi(rsi: float) -> str:
        """Interpret RSI value"""
        if rsi > 70:
            return "OVERBOUGHT"
        elif rsi < 30:
            return "OVERSOLD"
        else:
            return "NEUTRAL"
    
    @staticmethod
    def _interpret_bb_position(price: float, upper: float, lower: float) -> str:
        """Interpret Bollinger Band position"""
        if price > upper * 0.98:
            return "AT_UPPER_BAND"
        elif price < lower * 1.02:
            return "AT_LOWER_BAND"
        else:
            return "MIDDLE"
    
    @staticmethod
    def _interpret_vix(vix: float) -> str:
        """Interpret VIX level"""
        if vix > 30:
            return "EXTREME_FEAR"
        elif vix > 20:
            return "HIGH_VOLATILITY"
        elif vix < 12:
            return "COMPLACENCY"
        else:
            return "NORMAL"