"""
US Indices Trading Agent
Main execution file - Analyzes DOW and NASDAQ with multi-layer analysis
"""

from datetime import datetime
import json
from typing import Dict

from data_fetcher import DataFetcher
from technical_analyzer import TechnicalAnalyzer
from fundamental_analyzer import FundamentalAnalyzer
from llm_analyzer import LLMAnalyzer


class USIndicesAgent:
    """Main trading agent for US indices"""
    
    def __init__(self):
        self.data_fetcher = DataFetcher()
        self.technical_analyzer = TechnicalAnalyzer()
        self.fundamental_analyzer = FundamentalAnalyzer()
        self.llm_analyzer = LLMAnalyzer()
        self.analysis_history = {}
    
    def analyze_index(self, symbol: str, index_name: str) -> Dict:
        """
        Comprehensive multi-layer analysis of an index
        
        Layers:
        1. Technical Analysis (price action, indicators)
        2. Fundamental Analysis (sentiment, breadth, health)
        3. LLM Analysis (narrative and reasoning)
        """
        
        print(f"\n{'='*80}")
        print(f"ANALYZING {index_name} ({symbol})")
        print(f"{'='*80}")
        print(f"Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        
        # Layer 1: Gather Data
        print("[1/4] Fetching market data...")
        index_data = self.data_fetcher.get_index_data(symbol)
        technical_data = self.data_fetcher.get_technical_indicators(symbol)
        constituents_data = self.data_fetcher.get_constituents_performance(symbol)
        breadth_data = self.data_fetcher.get_market_breadth(symbol)
        vix_data = self.data_fetcher.get_vix_sentiment()
        print("✓ Data fetched\n")
        
        # Layer 2: Technical Analysis
        print("[2/4] Running technical analysis...")
        technical_signal = self.technical_analyzer.analyze(technical_data)
        print(f"✓ Technical Signal: {technical_signal['signal']}\n")
        
        # Layer 3: Fundamental Analysis
        print("[3/4] Analyzing fundamentals and sentiment...")
        market_sentiment = self.fundamental_analyzer.analyze_market_sentiment(
            vix_data, breadth_data, constituents_data
        )
        index_health = self.fundamental_analyzer.analyze_index_health(
            index_data, technical_data
        )
        print(f"✓ Sentiment: {market_sentiment['sentiment']}")
        print(f"✓ Health: {index_health['health_rating']}\n")
        
        # Layer 4: LLM Analysis
        print("[4/4] Generating AI insights...")
        narrative = self.llm_analyzer.generate_analysis_narrative(
            symbol, index_name, technical_signal, market_sentiment, index_health
        )
        print("✓ Analysis complete\n")
        
        # Compile results
        analysis_result = {
            "timestamp": datetime.now().isoformat(),
            "index": {
                "name": index_name,
                "symbol": symbol,
                "price": index_data.get("current_price"),
                "day_change_percent": index_data.get("day_change_percent"),
                "ytd_change_percent": index_data.get("ytd_change_percent"),
                "52_week_high": index_data.get("52_week_high"),
                "52_week_low": index_data.get("52_week_low"),
            },
            "technical": {
                "signal": technical_signal["signal"],
                "confidence": technical_signal["confidence"],
                "trend": technical_signal["analysis"]["trend"],
                "rsi": technical_data.get("rsi"),
                "macd_histogram": technical_data.get("macd_histogram"),
            },
            "sentiment": {
                "overall": market_sentiment["sentiment"],
                "vix_regime": market_sentiment["vix_regime"],
                "risk_level": market_sentiment["risk_level"],
                "breadth_signal": market_sentiment["market_breadth"],
            },
            "health": {
                "rating": index_health["health_rating"],
                "momentum": index_health["momentum"],
                "structural_trend": index_health["structural_trend"],
            },
            "top_constituents": constituents_data.get("top_performers", []),
            "worst_constituents": constituents_data.get("worst_performers", []),
            "narrative": narrative,
        }
        
        # Display results
        self._display_analysis(analysis_result)
        
        # Store in history
        self.analysis_history[symbol] = analysis_result
        
        return analysis_result
    
    def compare_indices(self) -> Dict:
        """Analyze both DOW and NASDAQ and compare"""
        
        dow_analysis = self.analyze_index("^DJI", "DOW Jones Industrial Average (US30)")
        nasdaq_analysis = self.analyze_index("^IXIC", "NASDAQ Composite (NAS100)")
        
        # Generate comparative recommendation
        print(f"\n{'='*80}")
        print("COMPARATIVE ANALYSIS & TRADING RECOMMENDATION")
        print(f"{'='*80}\n")
        
        recommendation = self.llm_analyzer.generate_trade_recommendation(
            {"signal": dow_analysis["technical"]["signal"],
             "sentiment": dow_analysis["sentiment"]["overall"],
             "risk_level": dow_analysis["sentiment"]["risk_level"]},
            {"signal": nasdaq_analysis["technical"]["signal"],
             "sentiment": nasdaq_analysis["sentiment"]["overall"],
             "risk_level": nasdaq_analysis["sentiment"]["risk_level"]}
        )
        
        print("RECOMMENDATION:")
        print(f"Primary: {recommendation.get('primary_recommendation')}")
        print(f"Secondary: {recommendation.get('secondary_opportunity')}")
        print(f"Timeframe: {recommendation.get('timeframe')}")
        print(f"Conviction: {recommendation.get('conviction_level')}%")
        print(f"\nReasoning:\n{recommendation.get('reasoning')}")
        print(f"\nRisk Management:\n{recommendation.get('risk_management')}")
        
        return {
            "dow": dow_analysis,
            "nasdaq": nasdaq_analysis,
            "recommendation": recommendation,
        }
    
    def _display_analysis(self, analysis: Dict):
        """Pretty print analysis"""
        index = analysis["index"]
        technical = analysis["technical"]
        sentiment = analysis["sentiment"]
        health = analysis["health"]
        
        print("┌─ PRICE DATA " + "─"*60)
        print(f"│ Current Price:  ${index['price']:,.2f}")
        print(f"│ Day Change:     {index['day_change_percent']:+.2f}%")
        print(f"│ YTD Change:     {index['ytd_change_percent']:+.2f}%")
        print(f"│ 52W Range:      ${index['52_week_low']:,.0f} - ${index['52_week_high']:,.0f}")
        
        print("\n┌─ TECHNICAL ANALYSIS " + "─"*51)
        print(f"│ Signal:         {technical['signal']} (Confidence: {technical['confidence']:.0%})")
        print(f"│ Trend:          {technical['trend']}")
        print(f"│ RSI:            {technical['rsi']:.1f}")
        print(f"│ MACD Histogram: {technical['macd_histogram']:+.4f}")
        
        print("\n┌─ SENTIMENT & RISK " + "─"*53)
        print(f"│ Sentiment:      {sentiment['overall']}")
        print(f"│ VIX Regime:     {sentiment['vix_regime']}")
        print(f"│ Risk Level:     {sentiment['risk_level']}")
        print(f"│ Market Breadth: {sentiment['breadth_signal']}")
        
        print("\n┌─ INDEX HEALTH " + "─"*57)
        print(f"│ Rating:         {health['rating']}")
        print(f"│ Momentum:       {health['momentum']}")
        print(f"│ Trend:          {health['structural_trend']}")
        
        print("\n┌─ AI NARRATIVE " + "─"*57)
        for line in analysis["narrative"].split('\n')[:8]:
            print(f"│ {line}")
        
        print("\n" + "└" + "─"*79)
    
    def export_report(self, filename: str = "us_indices_analysis.json"):
        """Export analysis to JSON"""
        with open(filename, 'w') as f:
            json.dump(self.analysis_history, f, indent=2, default=str)
        print(f"\n✓ Report exported to {filename}")


# Main execution
if __name__ == "__main__":
    print("\n" + "="*80)
    print("US INDICES TRADING AGENT")
    print("="*80)
    print("Multi-Layer Analysis: Technical + Fundamental + LLM-Driven Insights")
    print("Analyzing: DOW (US30) & NASDAQ (NAS100)")
    
    agent = USIndicesAgent()
    
    # Run comprehensive comparison
    results = agent.compare_indices()
    
    # Export report
    agent.export_report()
    
    print("\n" + "="*80)
    print("✓ ANALYSIS COMPLETE")
    print("="*80)