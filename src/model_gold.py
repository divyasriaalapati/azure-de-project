import duckdb

con = duckdb.connect("data/warehouse/crypto.duckdb")

# 1. Create Dimension Table (dim_coins)
con.execute("""
CREATE OR REPLACE TABLE dim_coins AS
SELECT DISTINCT
    id AS coin_id,
    symbol,
    name,
    max_supply
FROM silver_market_snapshots;
""")

# 2. Create Fact Table (fct_market_snapshots)
con.execute("""
CREATE OR REPLACE TABLE fct_market_snapshots AS
SELECT
    id AS coin_id,
    last_updated,
    market_cap_rank,
    current_price,
    market_cap,
    total_volume,
    high_24h,
    low_24h,
    price_change_percentage_24h,
    circulating_supply,
    roi_percentage
FROM silver_market_snapshots;
""")

dim_count = con.execute("SELECT COUNT(*) FROM dim_coins").fetchone()[0]
fct_count = con.execute("SELECT COUNT(*) FROM fct_market_snapshots").fetchone()[0]

print(f"DONE! dim_coins has {dim_count} rows, fct_market_snapshots has {fct_count} rows.")

# Sample business query joining Fact + Dimension
top_gainers = con.execute("""
SELECT d.name, d.symbol, f.current_price, f.price_change_percentage_24h
FROM fct_market_snapshots f
JOIN dim_coins d ON f.coin_id = d.coin_id
ORDER BY f.price_change_percentage_24h DESC
LIMIT 3;
""").fetchall()

print("Top 3 24h performers:", top_gainers)
con.close()
