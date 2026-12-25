import anyio
from mcp import Client
from server import mcp


def unwrap(data):
    if isinstance(data, dict) and 'result' in data:
        return data['result']
    return data


async def main():
    async with Client(mcp) as client:
        result = await client.call_tool('get_campaign_metrics', {})
        assert not result.is_error
        campaigns = unwrap(result.structured_content)
        assert len(campaigns) == 3
        assert campaigns[0]['name'] == 'Email'
        assert campaigns[0]['roas'] == 8
        assert campaigns[-1]['name'] == 'Meta Ads'
        print('Campaign metrics: PASS')

        result = await client.call_tool('get_portfolio_summary', {})
        assert not result.is_error
        summary = unwrap(result.structured_content)
        assert summary['total_spend'] == 1250
        assert summary['total_revenue'] == 4100
        assert summary['total_conversions'] == 120
        assert summary['overall_roas'] == 3.28
        assert summary['overall_cpa'] == 10.42
        print('Portfolio summary: PASS')


if __name__ == '__main__':
    anyio.run(main)