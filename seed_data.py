import sqlite3
from pathlib import Path

DB = Path(__file__).with_name('campaigns.db')

with sqlite3.connect(DB) as conn:
    conn.execute('''
        CREATE TABLE IF NOT EXISTS campaigns (
            name TEXT PRIMARY KEY,
            impressions INTEGER,
            clicks INTEGER,
            conversions INTEGER,
            spend REAL,
            revenue REAL
        )
    ''')
    conn.executemany('''
        INSERT OR REPLACE INTO campaigns
        VALUES (?, ?, ?, ?, ?, ?)
    ''', [
        ('Google Ads', 20000, 1000, 40, 500, 2000),
        ('Meta Ads', 24000, 900, 30, 600, 900),
        ('Email', 10000, 800, 50, 150, 1200),
    ])

print('Database created successfully')