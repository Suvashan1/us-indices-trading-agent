"""
Technical Analysis Module
Analyzes price action and generates trading signals
"""

from typing import Dict, List
from enum import Enum


class Signal(Enum):
    STRONG_BUY = 5
    BUY = 4
    HOLD = 3
    SELL = 2
    STRONG_SELL = 1


class TechnicalAnalyzer:
    """Analyze technical indicators and generate signals"""
    
    def __init__(self):
        self.signal_weights = {
            "trend": 0.30,
            "rsi": 0.25,
            "macd": 0.25,
            "bollinger": 0.20,
        }
    
    def analyze(self, technical_data: Dict) -> Dict:
        """
        Comprehensive technical analysis
        Returns weighted signal score
        """
        if "error" in technical_data:
            return {"error": technical_data["error"], "signal": Signal.HOLD.name}
        
        scores = {}
        
        # Trend analysis (SMA)
        scores["trend"] = self._analyze_trend(technical_data)
        
        # RSI analysis
        scores["rsi"] = self._analyze_rsi(technical_data.get("rsi", 50))
        
        # MACD analysis
        scores["macd"] = self._analyze_macd(technical_data)
        
        # Bollinger Bands analysis
        scores["bollinger"] = self._analyze_bollinger(technical_data)
        
        # Calculate weighted signal
        weighted_score = sum(scores[key] * self.signal_weights[key] 
                           for key in scores.keys())
        
        signal = self._score_to_signal(weighted_score)
        
        return {
            "symbol": technical_data.get("symbol"),
            "weighted_score": float(weighted_score),
            "signal": signal.name,
            "signal_value": signal.value,
            "component_scores": scores,
            "confidence": float(abs(weighted_score - 3) / 2),  # 0-1 scale
            "analysis": {
                "trend": technical_data.get("trend"),
                "rsi_status": technical_data.get("rsi_signal"),
                "macd_trend": technical_data.get("macd_trend"),
                "bb_position": technical_data.get("bb_position"),
            }
        }
    
    @staticmethod
    def _analyze_trend(data: Dict) -> float:
        """
        Analyze price vs moving averages
        Returns score 1-5
        """
        current = data.get("current_price", 0)
        sma_20 = data.get("sma_20", current)
        sma_50 = data.get("sma_50", current)
        sma_200 = data.get("sma_200", current)
        
        trend_score = 3  # Neutral default
        
        if current > sma_20 > sma_50 > sma_200:
            trend_score = 5  # Strong uptrend
        elif current > sma_20 and current > sma_50:
            trend_score = 4  # Uptrend
        elif current < sma_20 < sma_50 < sma_200:
            trend_score = 1  # Strong downtrend
        elif current < sma_20 and current < sma_50:
            trend_score = 2  # Downtrend
        
        return float(trend_score)
    
    @staticmethod
    def _analyze_rsi(rsi: float) -> float:
        """
        Analyze RSI
        Returns score 1-5
        """
        if rsi > 70:
            return 1.0 if rsi > 80 else 2.0  # Overbought
        elif rsi < 30:
            return 5.0 if rsi < 20 else 4.0  # Oversold
        else:
            return 3.0  # Neutral
    
    @staticmethod
    def _analyze_macd(data: Dict) -> float:
        """
        Analyze MACD
        Returns score 1-5
        """
        histogram = data.get("macd_histogram", 0)
        macd = data.get("macd", 0)
        signal = data.get("macd_signal", 0)
        
        if histogram > 0 and macd > signal:
            return 4.0 if histogram > 0.01 else 3.5  # Bullish
        elif histogram < 0 and macd < signal:
            return 2.0 if histogram < -0.01 else 2.5  # Bearish
        else:
            return 3.0  # Neutral
    
    @staticmethod
    def _analyze_bollinger(data: Dict) -> float:
        """
        Analyze Bollinger Bands
        Returns score 1-5
        """
        bb_position = data.get("bb_position", "MIDDLE")
        
        if bb_position == "AT_UPPER_BAND":
            return 2.0  # Potential reversal down
        elif bb_position == "AT_LOWER_BAND":
            return 4.0  # Potential reversal up
        else:
            return 3.0  # Neutral
    
    @staticmethod
    def _score_to_signal(score: float) -> Signal:
        """Convert score to trading signal"""
        if score >= 4.5:
            return Signal.STRONG_BUY
        elif score >= 3.5:
            return Signal.BUY
        elif score >= 2.5:
            return Signal.HOLD
        elif score >= 1.5:
            return Signal.SELL
        else:
            return Signal.STRONG_SELL