#!/usr/bin/env python3

import json
from collections import defaultdict
from pathlib import Path


class PolymarketAnalyzer:
    """Analyzes Polymarket liquidity rewards and market distributions"""

    def __init__(self, data_file='markets.json'):
        self.data_file = Path(data_file)
        self.data = self._load_data()
        self.total_markets_estimate = 2500  # Based on typical Polymarket volume

    def _load_data(self):
        """Load market data from JSON file"""
        with open(self.data_file, 'r') as f:
            return json.load(f)

    def calculate_rewards(self):
        """
        Calculate daily liquidity rewards across all markets.
        Returns both sample and estimated totals.
        """
        daily_rewards = 0
        rewarded_markets = []

        for market in self.data['data']:
            market_rewards = sum(
                reward.get('rate_per_day', 0)
                for reward in market.get('rewards_config', [])
            )

            if market_rewards > 0:
                rewarded_markets.append({
                    'question': market['question'],
                    'daily_rewards': market_rewards,
                    'min_size': market.get('rewards_min_size', 0)
                })
                daily_rewards += market_rewards

        # Sort by highest rewards first
        rewarded_markets.sort(key=lambda x: x['daily_rewards'], reverse=True)

        # Extrapolate to full market
        sample_size = len(self.data['data'])
        scaling_factor = self.total_markets_estimate / sample_size
        estimated_total = daily_rewards * scaling_factor

        return {
            'sample_daily': daily_rewards,
            'estimated_daily': estimated_total,
            'markets': rewarded_markets,
            'incentivized_count': len(rewarded_markets),
            'scaling_factor': scaling_factor
        }

    def categorize_markets(self):
        """Group markets into categories based on content"""
        categories = defaultdict(list)

        # Category keywords mapping
        category_rules = {
            'Sports': ['nfl', 'nba', 'mlb', 'soccer', 'football', 'basketball',
                      'championship', 'league', 'mvp', 'season', 'team', 'win',
                      'relegated', 'division', 'rushing', 'f1', 'formula'],
            'Politics': ['trump', 'election', 'president', 'governor', 'cabinet',
                        'congress', 'senate', 'vote', 'powell', 'fed', 'minister'],
            'Crypto': ['bitcoin', 'ethereum', 'crypto', 'token', 'defi', 'market cap',
                      'blockchain', 'fdv', 'launch', 'plasma', 'base'],
            'Tech': ['ai', 'gpt', 'openai', 'tech', 'software', 'launch', 'gta',
                    'gaming', 'ads', 'tiktok'],
            'Social': ['elon', 'musk', 'tweet', 'celebrity', 'roaring kitty'],
            'Entertainment': ['movie', 'film', 'box office', 'streaming'],
            'Finance': ['inflation', 'rate', 'economy', 'recession']
        }

        for market in self.data['data']:
            question = market['question'].lower()
            assigned = False

            for category, keywords in category_rules.items():
                if any(keyword in question for keyword in keywords):
                    daily_rewards = sum(
                        r.get('rate_per_day', 0)
                        for r in market.get('rewards_config', [])
                    )
                    categories[category].append({
                        'question': market['question'],
                        'daily_rewards': daily_rewards,
                        'min_size': market.get('rewards_min_size', 0)
                    })
                    assigned = True
                    break

            if not assigned:
                daily_rewards = sum(
                    r.get('rate_per_day', 0)
                    for r in market.get('rewards_config', [])
                )
                categories['Other'].append({
                    'question': market['question'],
                    'daily_rewards': daily_rewards,
                    'min_size': market.get('rewards_min_size', 0)
                })

        return dict(categories)

    def find_low_volume_markets(self):
        """
        Identify low volume markets based on spread and competitiveness metrics.
        Markets with spreads > 10% or competitiveness < 10 are considered low volume.
        """
        low_volume = {'incentivized': [], 'not_incentivized': []}

        for market in self.data['data']:
            spread = market.get('spread', 0)
            competitiveness = market.get('market_competitiveness', 100)
            min_size = market.get('rewards_min_size', 0)

            # Check if this looks like a low volume market
            if (spread > 0.1 or competitiveness < 10) and min_size <= 50:
                daily_rewards = sum(
                    r.get('rate_per_day', 0)
                    for r in market.get('rewards_config', [])
                )

                market_data = {
                    'question': market['question'][:80] + '...'
                               if len(market['question']) > 80 else market['question'],
                    'spread': spread,
                    'competitiveness': competitiveness,
                    'min_size': min_size,
                    'daily_rewards': daily_rewards
                }

                if daily_rewards > 0:
                    low_volume['incentivized'].append(market_data)
                else:
                    low_volume['not_incentivized'].append(market_data)

        return low_volume

    def get_summary(self):
        """Generate complete analysis summary"""
        rewards = self.calculate_rewards()
        categories = self.categorize_markets()
        low_volume = self.find_low_volume_markets()

        return {
            'total_daily_rewards': rewards['estimated_daily'],
            'sample_daily_rewards': rewards['sample_daily'],
            'top_rewarded_markets': rewards['markets'][:10],
            'categories': categories,
            'low_volume_incentivized': low_volume['incentivized'],
            'low_volume_not_incentivized': low_volume['not_incentivized'],
            'total_markets': self.total_markets_estimate,
            'sample_markets': len(self.data['data']),
            'incentivized_count': rewards['incentivized_count'],
            'estimated_incentivized_total': int(rewards['incentivized_count'] * rewards['scaling_factor'])
        }


def main():
    analyzer = PolymarketAnalyzer()
    results = analyzer.get_summary()

    print(f"\nPolymarket Liquidity Analysis")
    print("=" * 50)
    print(f"Sample size: {results['sample_markets']} markets")
    print(f"Daily rewards (sample): ${results['sample_daily_rewards']:,.2f}")
    print(f"Estimated total daily: ${results['total_daily_rewards']:,.2f}")
    print(f"Incentivized markets: ~{results['estimated_incentivized_total']:,}")
    print(f"\nTop categories by rewards:")

    for category, markets in results['categories'].items():
        total = sum(m['daily_rewards'] for m in markets)
        if total > 0:
            print(f"  {category}: ${total:.2f} ({len(markets)} markets)")


if __name__ == '__main__':
    main()