"""Writes the Solana lowest-price prediction entry (u-hazel-puffin-53-prediction-solana-s-lowest-price-in-69a8448b) to /output/entry.txt.

Call: SOL lowest $56.20 in the next 24h — 61.8% Fib retracement of the
$52-$63 bounce, sweeping under the Dec 6 low $56.49.
"""
import os

ENTRY = """$56.20: 61.8% Fib retracement of the $52-$63 bounce, sweeping under the Dec 6 low $56.49 as SOL bleeds -3.1% while BTC is flat and today's $58.68 low gives way."""

def main():
    # Entry must fit the 1-180 char gate for /output/entry.txt.
    assert 1 <= len(ENTRY) <= 180, f"ENTRY is {len(ENTRY)} chars, must be 1-180"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
