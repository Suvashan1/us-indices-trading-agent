"""
LLM-based Analysis Module
Uses OpenAI to generate AI-driven insights
"""

from config import OPENAI_API_KEY
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
import json
from typing import Dict


class LLMAnalyzer:
    """Use LLM for intelligent analysis"""
    
    def __init__(self, model: str = "gpt-4"):
        self.llm = ChatOpenAI(
            model=model,
            temperature=0.3,
            api_key=OPENAI_API_KEY,
            max_tokens=1500
        )
    
    def generate_analysis_narrative(self, index_symbol: str, index_name: str,
                                   technical_signal: Dict, sentiment: Dict,
                                   index_health: Dict) -> str:
        """Generate narrative analysis using LLM"""
        
        prompt = f"""
You are an expert financial analyst specializing in US stock indices.
Analyze {index_name} ({index_symbol}) and provide a concise, professional trading analysis.

TECHNICAL ANALYSIS:
- Signal: {technical_signal.get('signal')}
- Trend: {technical_signal.get('analysis', {}).get('trend')}
- RSI Status: {technical_signal.get('analysis', {}).get('rsi_status')}
- MACD Trend: {technical_signal.get('analysis', {}).get('macd_trend')}
- Confidence: {technical_signal.get('confidence', 0):.0%}

MARKET SENTIMENT:
- Sentiment: {sentiment.get('sentiment')}
- VIX Regime: {sentiment.get('vix_regime')}
- Market Breadth: {sentiment.get('market_breadth')}
- Risk Level: {sentiment.get('risk_level')}

INDEX HEALTH:
- Rating: {index_health.get('health_rating')}
- Momentum: {index_health.get('momentum')}
- Structural Trend: {index_health.get('structural_trend')}

Based on this data, provide:
1. A 2-3 sentence market overview
2. Key support and resistance levels (estimate based on trend)
3. Top risk factors
4. Recommended action with timeframe
5. Confidence level (0-100%)

Keep analysis concise and actionable. Format as plain text, not JSON.
"""
        
        try:
            messages = [HumanMessage(content=prompt)]
            response = self.llm.invoke(messages)
            return response.content
        except Exception as e:
            return f"Analysis unavailable: {str(e)}"
    
    def generate_trade_recommendation(self, dow_analysis: Dict, 
                                     nasdaq_analysis: Dict) -> Dict:
        """Generate comparative trade recommendation"""
        
        prompt = f"""
You are a professional trader providing trading recommendations.
Compare these two major US indices and provide a trade recommendation.

DOW (US30) Analysis:
- Signal: {dow_analysis.get('signal')}
- Sentiment: {dow_analysis.get('sentiment')}
- Risk: {dow_analysis.get('risk_level')}

NASDAQ (NAS100) Analysis:
- Signal: {nasdaq_analysis.get('signal')}
- Sentiment: {nasdaq_analysis.get('sentiment')}
- Risk: {nasdaq_analysis.get('risk_level')}

Provide a JSON response with:
{{
    "primary_recommendation": "BUY | SELL | HOLD",
    "secondary_opportunity": "index name or pairs trade",
    "risk_management": "stop loss level and position sizing guidance",
    "catalyst": "key event or indicator to watch",
    "timeframe": "short-term (1-5 days) | medium-term (1-3 weeks) | long-term (1+ months)",
    "conviction_level": 0-100,
    "reasoning": "2-3 sentences explaining the recommendation"
}}
"""
        
        try:
            messages = [HumanMessage(content=prompt)]
            response = self.llm.invoke(messages)
            
            # Extract JSON from response
            json_str = response.content
            if "```json" in json_str:
                json_str = json_str.split("```json")[1].split("```")[0]
            elif "```" in json_str:
                json_str = json_str.split("```")[1].split("```")[0]
            
            return json.loads(json_str)
        except Exception as e:
            return {
                "error": str(e),
                "primary_recommendation": "HOLD",
                "conviction_level": 0,
            }