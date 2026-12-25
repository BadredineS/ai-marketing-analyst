import sqlite3
from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer('Marketing Analyst')
DB = Path(__file__).resolve().with_name('campaigns.db')

@mcp.tool()
def get_campaign_metrics() -> list[dict]:
    """Return verified campaign metrics from the database."""
    conn = sqlite3.connect(DB.as_uri() + '?mode=ro', uri=True)
    conn.row_factory = sqlite3.Row
    try:
        rows = conn.execute('''
            SELECT name, impressions, clicks, conversions, spend, revenue,
                ROUND(100.0 * clicks / NULLIF(impressions, 0), 2) AS ctr_pct,
                ROUND(100.0 * conversions / NULLIF(clicks, 0), 2) AS conversion_pct,
                ROUND(spend / NULLIF(conversions, 0), 2) AS cpa,
                ROUND(revenue / NULLIF(spend, 0), 2) AS roas
            FROM campaigns
            ORDER BY roas DESC
        ''').fetchall()
        return [dict(row) for row in rows]
    finally:
        conn.close()

@mcp.tool()
def get_portfolio_summary() -> dict[str, int | float | None]:
    """Return aggregate performance across all campaigns."""
    conn = sqlite3.connect(DB.as_uri() + '?mode=ro', uri=True)
    conn.row_factory = sqlite3.Row
    try:
        row = conn.execute('''
            SELECT COUNT(*) AS campaign_count,
                SUM(spend) AS total_spend,
                SUM(revenue) AS total_revenue,
                SUM(conversions) AS total_conversions,
                ROUND(SUM(revenue) / NULLIF(SUM(spend), 0), 2) AS overall_roas,
                ROUND(SUM(spend) / NULLIF(SUM(conversions), 0), 2) AS overall_cpa
            FROM campaigns
        ''').fetchone()
        return dict(row)
    finally:
        conn.close()
if __name__ == '__main__':
    mcp.run()