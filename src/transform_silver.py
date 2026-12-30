import duckdb
from pathlib import Path

db_path = Path("data/warehouse/crypto.duckdb")
db_path.parent.mkdir(parents=True, exist_ok=True)

con = duckdb.connect(str(db_path))

con.execute("""
CREATE TABLE IF NOT EXISTS silver_market_snapshots (
    id VARCHAR,
    symbol VARCHAR,
    name VARCHAR,
    current_price DOUBLE,
    market_cap BIGINT,
    market_cap_rank INTEGER,
    total_volume DOUBLE,
    high_24h DOUBLE,
    low_24h DOUBLE,
    price_change_percentage_24h DOUBLE,
    circulating_supply DOUBLE,
    total_supply DOUBLE,
    max_supply DOUBLE,
    roi_times DOUBLE,
    roi_currency VARCHAR,
    roi_percentage DOUBLE,
    last_updated TIMESTAMP,
    PRIMARY KEY (id, last_updated)
);
""")

con.execute("""
INSERT OR REPLACE INTO silver_market_snapshots
SELECT
    id::VARCHAR AS id,
    LOWER(symbol)::VARCHAR AS symbol,
    name::VARCHAR AS name,
    current_price::DOUBLE AS current_price,
    market_cap::BIGINT AS market_cap,
    market_cap_rank::INTEGER AS market_cap_rank,
    total_volume::DOUBLE AS total_volume,
    high_24h::DOUBLE AS high_24h,
    low_24h::DOUBLE AS low_24h,
    price_change_percentage_24h::DOUBLE AS price_change_percentage_24h,
    circulating_supply::DOUBLE AS circulating_supply,
    total_supply::DOUBLE AS total_supply,
    max_supply::DOUBLE AS max_supply,
    roi.times::DOUBLE AS roi_times,
    roi.currency::VARCHAR AS roi_currency,
    roi.percentage::DOUBLE AS roi_percentage,
    last_updated::TIMESTAMP AS last_updated
FROM read_json_auto('data/raw/markets.json');
""")

count = con.execute("SELECT COUNT(*) FROM silver_market_snapshots").fetchone()[0]
print(f"DONE! Silver table has {count} rows.")

rows = con.execute("SELECT id, symbol, current_price, roi_currency, last_updated FROM silver_market_snapshots LIMIT 5").fetchall()
for r in rows:
    print(r)

con.close()
