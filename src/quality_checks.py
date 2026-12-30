import sys
import duckdb

con = duckdb.connect("data/warehouse/crypto.duckdb")

# Check 1: Minimum row count
row_count = con.execute("SELECT COUNT(*) FROM fct_market_snapshots").fetchone()[0]
if row_count == 0:
    print("FAIL: fct_market_snapshots is empty!")
    sys.exit(1)

# Check 2: No NULL coin_ids
null_ids = con.execute("SELECT COUNT(*) FROM fct_market_snapshots WHERE coin_id IS NULL").fetchone()[0]
if null_ids > 0:
    print(f"FAIL: Found {null_ids} rows with NULL coin_id!")
    sys.exit(1)

# Check 3: All prices must be strictly > 0
bad_prices = con.execute("SELECT COUNT(*) FROM fct_market_snapshots WHERE current_price <= 0 OR current_price IS NULL").fetchone()[0]
if bad_prices > 0:
    print(f"FAIL: Found {bad_prices} rows with invalid current_price!")
    sys.exit(1)

print(f"ALL QUALITY CHECKS PASSED! ({row_count} valid rows verified)")
con.close()
