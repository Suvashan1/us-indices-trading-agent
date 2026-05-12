"""
Fundamental Analysis Module
Analyzes market sentiment and economic factors
"""

from typing import Dict


class FundamentalAnalyzer:
    """Analyze fundamental and sentiment factors"""
    
    def analyze_market_sentiment(self, vix_data: Dict, breadth_data: Dict, 
                                constituents_data: Dict) -> Dict:
        """
        Analyze overall market sentiment
        Combines VIX, market breadth, and constituent performance
        """
        if any("error" in d for d in [vix_data, breadth_data, constituents_data]):
            return {"error": "Insufficient data for sentiment analysis"}
        
        # VIX component (inverse relationship with sentiment)
        vix_level = vix_data.get("vix_level", 20)
        if vix_level > 30:
            vix_score = 1  # Extreme fear
        elif vix_level > 20:
            vix_score = 2
        elif vix_level < 12:
            vix_score = 5  # Complacency
        else:
            vix_score = 3  # Neutral
        
        # Breadth component
        breadth_pct = breadth_data.get("breadth_percent", 50)
        if breadth_pct > 70:
            breadth_score = 5  # Strong uptrend
        elif breadth_pct > 50:
            breadth_score = 4
        elif breadth_pct > 30:
            breadth_score = 2
        else:
            breadth_score = 1  # Strong downtrend
        
        # Constituent performance
        avg_performance = constituents_data.get("average_ytd_performance", 0)
        if avg_performance > 5:
            constituent_score = 5
        elif avg_performance > 0:
            constituent_score = 4
        elif avg_performance > -5:
            constituent_score = 2
        else:
            constituent_score = 1
        
        # Weighted sentiment score
        sentiment_score = (vix_score * 0.3 + breadth_score * 0.35 + 
                          constituent_score * 0.35)
        
        sentiment = self._score_to_sentiment(sentiment_score)
        
        return {
            "sentiment_score": float(sentiment_score),
            "sentiment": sentiment,
            "components": {
                "vix_score": vix_score,
                "breadth_score": breadth_score,
                "constituent_score": constituent_score,
            },
            "vix_regime": vix_data.get("volatility_regime"),
            "market_breadth": breadth_data.get("breadth_signal"),
            "constituent_trend": constituents_data.get("market_sentiment"),
            "risk_level": self._determine_risk_level(vix_level, breadth_pct),
        }
    
    def analyze_index_health(self, index_data: Dict, technical_data: Dict) -> Dict:
        """
        Analyze overall index health
        Combines price action with technical health indicators
        """
        if "error" in index_data or "error" in technical_data:
            return {"error": "Insufficient data"}
        
        health_score = 0
        
        # Price momentum (YTD)
        ytd = index_data.get("ytd_change_percent", 0)
        if ytd > 10:
            health_score += 3
        elif ytd > 0:
            health_score += 2
        elif ytd > -5:
            health_score += 1
        
        # Trend strength
        trend = technical_data.get("trend", "NEUTRAL")
        if trend == "UPTREND":
            health_score += 3
        elif trend == "DOWNTREND":
            health_score -= 2
        
        # RSI extremes
        rsi = technical_data.get("rsi", 50)
        if 40 < rsi < 60:
            health_score += 1  # Balanced
        
        # MACD trend
        macd_trend = technical_data.get("macd_trend", "Neutral")
        if macd_trend == "Bullish":
            health_score += 2
        elif macd_trend == "Bearish":
            health_score -= 2
        
        health_rating = self._score_to_health_rating(health_score)
        
        return {
            "health_score": health_score,
            "health_rating": health_rating,
            "description": f"Index is in {health_rating} condition",
            "momentum": "POSITIVE" if ytd > 0 else "NEGATIVE",
            "structural_trend": trend,
        }
    
    @staticmethod
    def _score_to_sentiment(score: float) -> str:
        """Convert sentiment score to label"""
        if score >= 4.5:
            return "VERY_BULLISH"
        elif score >= 3.5:
            return "BULLISH"
        elif score >= 2.5:
            return "NEUTRAL"
        elif score >= 1.5:
            return "BEARISH"
        else:
            return "VERY_BEARISH"
    
    @staticmethod
    def _determine_risk_level(vix: float, breadth: float) -> str:
        """Determine overall risk level"""
        if vix > 25 and breadth < 40:
            return "EXTREME"
        elif vix > 20 and breadth < 50:
            return "HIGH"
        elif vix > 15 or breadth < 45:
            return "MODERATE"
        else:
            return "LOW"
    
    @staticmethod
    def _score_to_health_rating(score: int) -> str:
        """Convert health score to rating"""
        if score >= 8:
            return "EXCELLENT"
        elif score >= 4:
            return "GOOD"
        elif score >= 0:
            return "FAIR"
        elif score >= -4:
            return "POOR"
        else:
            return "CRITICAL"