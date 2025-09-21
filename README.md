# Polymarket Liquidity Analysis

Analysis tool for Polymarket liquidity rewards distribution and market incentives.

## Overview

This project analyzes Polymarket's liquidity rewards program, providing insights into:
- Daily USDC spending on liquidity incentives
- Market categorization and reward distribution
- Low volume market identification
- Reward concentration analysis

## Features

- **Data Processing**: Analyzes market data to calculate daily rewards
- **Market Categorization**: Automatically groups markets into categories (Sports, Politics, Crypto, etc.)
- **Volume Analysis**: Identifies low-volume markets based on spread and competitiveness metrics
- **Visual Dashboard**: Generates a clean HTML dashboard with key metrics

## Installation

```bash
git clone https://github.com/tradefortendies/polymarket-analysis.git
cd polymarket-analysis
```

## Usage

### Quick Start

```bash
# Generate the dashboard
python3 generate_dashboard.py

# Open the dashboard
open index.html
```

### Analyze Data

```python
from polymarket_analyzer import PolymarketAnalyzer

analyzer = PolymarketAnalyzer()
results = analyzer.get_summary()

print(f"Daily rewards: ${results['total_daily_rewards']:,.2f}")
```

## Data Format

The analyzer expects a `markets.json` file with the following structure:

```json
{
  "data": [
    {
      "market_id": "123",
      "question": "Market question",
      "rewards_config": [
        {
          "rate_per_day": 10,
          "asset_address": "0x..."
        }
      ],
      "rewards_min_size": 100,
      "spread": 0.02,
      "market_competitiveness": 50
    }
  ]
}
```

## Key Findings

Based on sample data analysis:
- Polymarket spends approximately **$11,175 USDC daily** on liquidity rewards
- Around **2,500 markets** are actively incentivized
- Rewards are concentrated in high-volume markets
- Low-volume markets with high spreads still receive incentives

## Project Structure

```
├── polymarket_analyzer.py   # Core analysis engine
├── generate_dashboard.py     # Dashboard generator
├── markets.json             # Sample market data
├── index.html              # Generated dashboard
└── README.md
```

## Requirements

- Python 3.6+
- No external dependencies (uses standard library only)

## Contributing

Pull requests welcome. For major changes, please open an issue first.

## License

MIT