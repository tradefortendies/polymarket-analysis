#!/usr/bin/env python3

from polymarket_analyzer import PolymarketAnalyzer


def generate_dashboard():
    """Generate HTML dashboard for Polymarket liquidity analysis"""

    analyzer = PolymarketAnalyzer()
    data = analyzer.get_summary()

    # Sort categories by total rewards
    sorted_categories = sorted(
        data['categories'].items(),
        key=lambda x: sum(m['daily_rewards'] for m in x[1]),
        reverse=True
    )

    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Polymarket Liquidity Dashboard</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}

        body {{
            font-family: 'Inter', -apple-system, system-ui, sans-serif;
            background: #f7f9fc;
            color: #1f2937;
        }}

        header {{
            background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
            color: white;
            padding: 3rem 0;
            box-shadow: 0 2px 10px rgba(0,0,0,0.1);
        }}

        .container {{
            max-width: 1400px;
            margin: 0 auto;
            padding: 0 20px;
        }}

        h1 {{
            font-size: 2rem;
            font-weight: 700;
            margin-bottom: 0.5rem;
        }}

        .subtitle {{
            opacity: 0.9;
        }}

        .metrics {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
            margin: -2rem 0 3rem;
        }}

        .metric {{
            background: white;
            padding: 1.5rem;
            border-radius: 12px;
            box-shadow: 0 4px 6px rgba(0,0,0,0.07);
            border: 1px solid #e5e7eb;
        }}

        .metric-label {{
            color: #6b7280;
            font-size: 0.875rem;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            margin-bottom: 0.5rem;
        }}

        .metric-value {{
            font-size: 2rem;
            font-weight: 700;
        }}

        .metric-note {{
            color: #6b7280;
            font-size: 0.875rem;
            margin-top: 0.5rem;
        }}

        .card {{
            background: white;
            border-radius: 12px;
            padding: 2rem;
            margin-bottom: 1.5rem;
            box-shadow: 0 1px 3px rgba(0,0,0,0.1);
            border: 1px solid #e5e7eb;
        }}

        h2 {{
            font-size: 1.5rem;
            margin-bottom: 1.5rem;
            font-weight: 600;
        }}

        .categories {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1rem;
        }}

        .category {{
            background: #f9fafb;
            padding: 1.25rem;
            border-radius: 8px;
            border: 1px solid #e5e7eb;
            transition: transform 0.2s;
        }}

        .category:hover {{
            transform: translateY(-2px);
            box-shadow: 0 4px 12px rgba(0,0,0,0.1);
        }}

        .category h3 {{
            font-size: 1rem;
            margin-bottom: 0.75rem;
            color: #374151;
        }}

        .category-stats {{
            display: flex;
            justify-content: space-between;
            align-items: baseline;
        }}

        .category-count {{
            font-size: 1.75rem;
            font-weight: 700;
        }}

        .category-rewards {{
            color: #059669;
            font-weight: 600;
            font-size: 0.875rem;
        }}

        table {{
            width: 100%;
            border-collapse: separate;
            border-spacing: 0;
        }}

        thead {{
            background: #f9fafb;
        }}

        th {{
            padding: 0.75rem 1rem;
            text-align: left;
            font-weight: 600;
            font-size: 0.875rem;
            color: #6b7280;
            text-transform: uppercase;
            letter-spacing: 0.5px;
            border-bottom: 2px solid #e5e7eb;
        }}

        td {{
            padding: 1rem;
            border-bottom: 1px solid #f3f4f6;
        }}

        tr:hover {{
            background: #f9fafb;
        }}

        .badge {{
            display: inline-block;
            padding: 0.25rem 0.625rem;
            border-radius: 9999px;
            font-size: 0.875rem;
            font-weight: 600;
        }}

        .badge-green {{
            background: #d1fae5;
            color: #065f46;
        }}

        .badge-yellow {{
            background: #fed7aa;
            color: #92400e;
        }}

        .badge-blue {{
            background: #dbeafe;
            color: #1e40af;
        }}

        .analysis-grid {{
            display: grid;
            grid-template-columns: 1fr 1fr;
            gap: 1.5rem;
        }}

        .analysis-card {{
            padding: 1.5rem;
            border-radius: 8px;
            border: 1px solid;
        }}

        .positive {{
            background: #f0fdf4;
            border-color: #86efac;
        }}

        .negative {{
            background: #fef2f2;
            border-color: #fca5a5;
        }}

        .summary {{
            list-style: none;
        }}

        .summary li {{
            padding: 0.75rem 0;
            border-bottom: 1px solid #e5e7eb;
            display: flex;
            justify-content: space-between;
        }}

        .summary li:last-child {{
            border-bottom: none;
        }}

        @media (max-width: 768px) {{
            .analysis-grid {{
                grid-template-columns: 1fr;
            }}
        }}
    </style>
</head>
<body>
    <header>
        <div class="container">
            <h1>Polymarket Liquidity Dashboard</h1>
            <p class="subtitle">Real-time analysis of market incentives and rewards distribution</p>
        </div>
    </header>

    <div class="container">
        <div class="metrics">
            <div class="metric">
                <div class="metric-label">Est. Daily Spending</div>
                <div class="metric-value">${data['total_daily_rewards']:,.0f}</div>
                <div class="metric-note">USDC per day</div>
            </div>
            <div class="metric">
                <div class="metric-label">Active Markets</div>
                <div class="metric-value">~{data['total_markets']:,}</div>
                <div class="metric-note">~{data['estimated_incentivized_total']:,} incentivized</div>
            </div>
            <div class="metric">
                <div class="metric-label">Sample Size</div>
                <div class="metric-value">{data['sample_markets']}</div>
                <div class="metric-note">markets analyzed</div>
            </div>
            <div class="metric">
                <div class="metric-label">Low Volume</div>
                <div class="metric-value">{len(data['low_volume_incentivized'])}</div>
                <div class="metric-note">markets incentivized</div>
            </div>
        </div>

        <div class="card">
            <h2>Market Categories</h2>
            <div class="categories">"""

    for category, markets in sorted_categories:
        total = sum(m['daily_rewards'] for m in markets)
        html += f"""
                <div class="category">
                    <h3>{category}</h3>
                    <div class="category-stats">
                        <div class="category-count">{len(markets)}</div>
                        <div class="category-rewards">${total:.0f}</div>
                    </div>
                </div>"""

    html += """
            </div>
        </div>

        <div class="card">
            <h2>Top Rewarded Markets</h2>
            <table>
                <thead>
                    <tr>
                        <th>Market</th>
                        <th>Daily Rewards</th>
                        <th>Min Size</th>
                    </tr>
                </thead>
                <tbody>"""

    for market in data['top_rewarded_markets'][:10]:
        question = market['question'][:70] + '...' if len(market['question']) > 70 else market['question']
        badge = 'badge-green' if market['daily_rewards'] >= 10 else 'badge-yellow' if market['daily_rewards'] >= 5 else 'badge-blue'

        html += f"""
                    <tr>
                        <td>{question}</td>
                        <td><span class="{badge} badge">${market['daily_rewards']:.0f}</span></td>
                        <td>${market['min_size']}</td>
                    </tr>"""

    html += """
                </tbody>
            </table>
        </div>

        <div class="card">
            <h2>Low Volume Analysis</h2>
            <p style="margin-bottom: 1.5rem; color: #6b7280;">
                Markets with high spreads (>10%) or low competitiveness (<10)
            </p>
            <div class="analysis-grid">
                <div class="analysis-card positive">
                    <h3 style="color: #166534; margin-bottom: 1rem;">
                        Incentivized ({len(data['low_volume_incentivized'])})
                    </h3>"""

    if data['low_volume_incentivized']:
        html += '<ul class="summary">'
        for m in data['low_volume_incentivized'][:5]:
            html += f"""
                        <li>
                            <span style="font-size: 0.875rem;">{m['question'][:45]}...</span>
                            <strong>${m['daily_rewards']:.0f}</strong>
                        </li>"""
        html += '</ul>'

    html += f"""
                </div>
                <div class="analysis-card negative">
                    <h3 style="color: #991b1b; margin-bottom: 1rem;">
                        Not Incentivized ({len(data['low_volume_not_incentivized'])})
                    </h3>"""

    if data['low_volume_not_incentivized']:
        html += '<ul class="summary">'
        for m in data['low_volume_not_incentivized'][:5]:
            html += f"""
                        <li>
                            <span style="font-size: 0.875rem;">{m['question'][:45]}...</span>
                            <strong>{m['spread']*100:.0f}%</strong>
                        </li>"""
        html += '</ul>'
    else:
        html += '<p style="color: #6b7280;">All identified low volume markets are incentivized</p>'

    html += """
                </div>
            </div>
        </div>

        <div class="card">
            <h2>Key Insights</h2>
            <ul class="summary">
                <li>
                    <span>Estimated Daily Spending</span>
                    <strong>${data['total_daily_rewards']:,.0f} USDC</strong>
                </li>
                <li>
                    <span>Sample Daily Spending</span>
                    <strong>${data['sample_daily_rewards']:.0f} USDC</strong>
                </li>
                <li>
                    <span>Most Rewarded Category</span>
                    <strong>{max(data['categories'].keys(), key=lambda x: sum(m['daily_rewards'] for m in data['categories'][x]))}</strong>
                </li>
                <li>
                    <span>Top 10 Markets Share</span>
                    <strong>{(sum(m['daily_rewards'] for m in data['top_rewarded_markets'][:10]) / data['sample_daily_rewards'] * 100):.1f}%</strong>
                </li>
            </ul>
        </div>
    </div>
</body>
</html>"""

    with open('index.html', 'w') as f:
        f.write(html)

    print("Dashboard generated: index.html")


if __name__ == '__main__':
    generate_dashboard()