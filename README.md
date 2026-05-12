# US Indices Trading Agent 📈

A sophisticated multi-layer trading agent that analyzes the **DOW Jones (US30)** and **NASDAQ Composite (NAS100)** using technical analysis, market sentiment, and AI-driven insights.

## Features ✨

### 🔍 Multi-Layer Analysis
- **Technical Analysis**: SMA, RSI, MACD, Bollinger Bands
- **Fundamental Analysis**: VIX sentiment, market breadth, constituent performance
- **AI-Driven**: GPT-4 powered narrative analysis and recommendations

### 📊 Trading Signals
- STRONG_BUY / BUY / HOLD / SELL / STRONG_SELL
- Confidence scoring (0-100%)
- Risk level assessment

### 🎯 Index Focus
- DOW Jones Industrial Average (^DJI) - US30
- NASDAQ Composite (^IXIC) - NAS100
- Comparative analysis between indices

### 📈 Comprehensive Metrics
- Price data & YTD performance
- Technical indicators & trends
- Market sentiment & volatility regime
- Index health rating
- Top/worst constituent movers
- AI-generated trading narrative

## Quick Start 🚀

### Prerequisites
- Python 3.8+
- OpenAI API key

### Installation

1. **Clone the repository**:
```bash
git clone https://github.com/Suvashan1/us-indices-trading-agent.git
cd us-indices-trading-agent
```

2. **Create virtual environment**:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**:
```bash
cp .env.example .env
# Edit .env and add your OpenAI API key
OPENAI_API_KEY=sk-your-actual-key-here
```

5. **Run the agent**:
```bash
python us_indices_agent.py
```

## Usage Examples 📚

### Basic Analysis
```python
from us_indices_agent import USIndicesAgent

agent = USIndicesAgent()

# Analyze both indices and get recommendation
results = agent.compare_indices()

# Export results to JSON
agent.export_report()
```

### Single Index Analysis
```python
agent = USIndicesAgent()

# Analyze DOW only
dow_analysis = agent.analyze_index("^DJI", "DOW Jones Industrial Average (US30)")

# Analyze NASDAQ only
nasdaq_analysis = agent.analyze_index("^IXIC", "NASDAQ Composite (NAS100)")
```

## Analysis Components 🧩

### Data Fetcher (`data_fetcher.py`)
Fetches real-time market data from Yahoo Finance:
- Index prices and changes
- Technical indicators (SMA, RSI, MACD, BB)
- Constituent performance
- Market breadth (advance/decline ratios)
- VIX sentiment data

### Technical Analyzer (`technical_analyzer.py`)
Generates trading signals based on:
- Trend analysis (30% weight)
- RSI analysis (25% weight)
- MACD analysis (25% weight)
- Bollinger Bands (20% weight)

Returns weighted confidence score (0-1) and signal strength.

### Fundamental Analyzer (`fundamental_analyzer.py`)
Analyzes market sentiment and index health:
- VIX regime interpretation
- Market breadth signals
- Constituent momentum
- Overall risk level assessment

### LLM Analyzer (`llm_analyzer.py`)
Uses GPT-4 to generate:
- Market narrative analysis
- Estimated support/resistance levels
- Risk factors identification
- Trading recommendations
- Trade conviction scoring

### US Indices Agent (`us_indices_agent.py`)
Orchestrates all components:
- Data gathering
- Technical analysis
- Sentiment analysis
- AI-driven insights
- Report generation

## Output Example 📋

```
================================================================================
US INDICES TRADING AGENT
================================================================================

ANALYZING DOW Jones Industrial Average (US30) (^DJI)
================================================================================
Time: 2024-05-12 14:30:00

[1/4] Fetching market data...
✓ Data fetched

[2/4] Running technical analysis...
✓ Technical Signal: BUY

[3/4] Analyzing fundamentals and sentiment...
✓ Sentiment: BULLISH
✓ Health: GOOD

[4/4] Generating AI insights...
✓ Analysis complete

┌─ PRICE DATA ────────────────────────────────────────────────────────
│ Current Price:  $38,450.25
│ Day Change:     +1.25%
│ YTD Change:     +5.32%
│ 52W Range:      $34,200.00 - $39,100.00

┌─ TECHNICAL ANALYSIS ─────────────────────────────────────────────────
│ Signal:         BUY (Confidence: 72%)
│ Trend:          UPTREND
│ RSI:            58.3
│ MACD Histogram: +0.0245

┌─ SENTIMENT & RISK ───────────────────────────────────────────────────
│ Sentiment:      BULLISH
│ VIX Regime:     NORMAL
│ Risk Level:     LOW
│ Market Breadth: UPTREND

┌─ INDEX HEALTH ───────────────────────────────────────────────────────
│ Rating:         GOOD
│ Momentum:       POSITIVE
│ Trend:          UPTREND

┌─ AI NARRATIVE ──────���────────────────────────────────────────────────
│ The DOW is showing strong bullish momentum with the index trading above
│ key moving averages. Market breadth is healthy with 75% of constituents
│ in uptrends. VIX remains in normal regime indicating controlled volatility.

COMPARATIVE ANALYSIS & TRADING RECOMMENDATION
================================================================================

RECOMMENDATION:
Primary: BUY
Secondary: Overweight NASDAQ for growth exposure
Timeframe: medium-term (1-3 weeks)
Conviction: 78%

Reasoning:
Both indices show aligned bullish signals with healthy market breadth.
NASDAQ's tech exposure provides better upside in current environment.

Risk Management:
Position size: 2-3% of portfolio | Stop loss: 2% below current levels
```

## Configuration 🔧

### Environment Variables
```bash
OPENAI_API_KEY=sk-your-key  # Required: OpenAI API key
ALPHA_VANTAGE_API_KEY=xxx   # Optional: Alpha Vantage API key
```

### Customization

Edit `us_indices_agent.py` to:
- Change LLM model (default: gpt-4)
- Modify analysis weights in `TechnicalAnalyzer`
- Add more constituents in `DataFetcher`
- Adjust signal thresholds

## Data Sources 📡

- **Price Data**: Yahoo Finance (yfinance)
- **Technical Indicators**: Calculated from price data
- **Market Sentiment**: VIX index
- **AI Analysis**: OpenAI GPT-4 API

## Trading Signals Legend 🎯

| Signal | Meaning | Action |
|--------|---------|--------|
| STRONG_BUY | Extremely bullish | Consider entry |
| BUY | Bullish bias | Look for entry |
| HOLD | Neutral stance | Wait for clarity |
| SELL | Bearish bias | Consider exit |
| STRONG_SELL | Extremely bearish | Exit position |

## Risk Management ⚠️

- Always use stop-losses
- Position size: 2-3% per trade
- Check VIX for volatility regime
- Monitor market breadth
- Set profit targets based on support/resistance

## Disclaimer 📝

This agent is for educational and research purposes only. It is not financial advice. Always conduct your own due diligence before making trading decisions. Past performance does not guarantee future results.

## Contributing 🤝

Contributions welcome! Feel free to:
- Report bugs
- Suggest improvements
- Add new analysis layers
- Optimize performance

## License 📄

MIT License - see LICENSE file for details

## Support 💬

For issues or questions:
1. Check existing issues
2. Create a new issue with details
3. Include error logs and version info

## Roadmap 🗺️

- [ ] Add option chain analysis
- [ ] Implement portfolio hedging strategies
- [ ] Support for other major indices (S&P 500, Russell 2000)
- [ ] Real-time trading execution
- [ ] Discord/Telegram notifications
- [ ] Dashboard web interface
- [ ] Backtesting module
- [ ] Machine learning signal enhancement

---

**Made with ❤️ for traders and investors**
